"""Lado de Colab de colab-render.ps1, que lo sube a /content y le da órdenes con la variable ORDEN.

instala   Deja Blender instalándose en segundo plano, mientras se sube la escena.
render    CUADROS=1-50,61-80: arranca el trabajo, que sigue aunque se corte la conexión.
recoge    Empaqueta hasta LOTE cuadros nuevos en envio.zip y dice cómo va. RECIBIDO=<número> confirma que el envío anterior llegó.
trabaja   Lo lanza `render` en un proceso aparte.
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
import zipfile
from pathlib import Path

VERSION = "4.5.18"
ROOT = Path(os.environ.get("RAIZ", "/content"))
HOME = ROOT / f"blender-{VERSION}-linux-x64"
OUT, LOG, FIN, ENVIO = ROOT / "out", ROOT / "trabajo.log", ROOT / "fin.txt", ROOT / "envio.json"


def sh(*cmd):
    subprocess.run([str(c) for c in cmd], check=True)


def aparte(orden, **env):
    with LOG.open("a") as log:
        subprocess.Popen(
            [sys.executable, str(ROOT / "colab_render.py")],
            env={**os.environ, "ORDEN": orden, **env},
            stdout=log,
            stderr=log,
            start_new_session=True,
        )


def instala():
    apt = subprocess.Popen(
        [
            "apt-get", "install", "-qq", "-y", "--no-install-recommends",
            "libegl1", "libgl1", "libsm6", "libxi6", "libxxf86vm1",
            "libxfixes3", "libxrender1", "libxkbcommon0",
        ],
        stdout=subprocess.DEVNULL,
    )
    url = f"https://download.blender.org/release/Blender4.5/blender-{VERSION}-linux-x64.tar.xz"
    # Descarga y descomprime al vuelo para ahorrar disco y tiempo; si falla, cae a wget + tar.
    pipe = subprocess.run(
        ["bash", "-o", "pipefail", "-c", f"curl -fsSL --retry 3 --retry-delay 2 '{url}' | tar -xJ -C '{ROOT}'"]
    )
    if pipe.returncode:
        shutil.rmtree(HOME, ignore_errors=True)
        tar = ROOT / "blender.tar.xz"
        sh("wget", "-q", url, "-O", tar)
        sh("tar", "-xf", tar, "-C", ROOT)
        tar.unlink(missing_ok=True)
    if apt.wait():
        raise SystemExit("apt-get no pudo instalar las librerías de Blender")
    # Colab trae libEGL_nvidia sin registrarla en glvnd: sin esto EEVEE renderiza por CPU con Mesa.
    Path("/usr/share/glvnd/egl_vendor.d/10_nvidia.json").write_text(
        '{"file_format_version": "1.0.0", "ICD": {"library_path": "libEGL_nvidia.so.0"}}'
    )
    (HOME / "listo").touch()


def cuadros(texto):
    return [f for r in texto.split(",") if r for a, _, b in [r.partition("-")] for f in range(int(a), int(b or a) + 1)]


def hechos():
    """Cuadros terminados: Blender aparta cada uno con un archivo vacío y lo cambia por el bueno al acabar."""
    return sorted(p.name for p in OUT.glob("f_*.png") if p.stat().st_size)


def _sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(4 * 1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def une():
    """La escena llega en trozos: los junta, comprueba su huella y borra los trozos para liberar disco."""
    destino, esperada = ROOT / "scene.blend", os.environ["HUELLA"]
    if destino.exists() and _sha256(destino) == esperada:
        return
    huella = hashlib.sha256()
    partes = [ROOT / f"scene.{i:03d}" for i in range(int(os.environ["PARTES"]))]
    with destino.open("wb") as f:
        for p in partes:
            trozo = p.read_bytes()
            huella.update(trozo)
            f.write(trozo)
    if huella.hexdigest() != esperada:
        destino.unlink(missing_ok=True)
        raise SystemExit("La escena llegó incompleta a Colab")
    for p in partes:
        p.unlink(missing_ok=True)


def gpu_stats():
    out = subprocess.run(
        ["nvidia-smi", "--query-gpu=name,memory.used,memory.total,utilization.gpu", "--format=csv,noheader,nounits"],
        capture_output=True,
        text=True,
        check=True,
    ).stdout.splitlines()[0]
    nombre, usada, total, util = [x.strip() for x in out.split(",")]
    return nombre, int(usada), int(total), int(util)


def mem_mb():
    datos = {}
    for linea in Path("/proc/meminfo").read_text().splitlines():
        k, _, resto = linea.partition(":")
        if k in ("MemTotal", "MemAvailable"):
            datos[k] = int(resto.split()[0]) // 1024
    return datos.get("MemTotal", 0), datos.get("MemAvailable", 0)


def proc_rss_mb(pid):
    try:
        datos = {}
        for linea in Path(f"/proc/{pid}/status").read_text().splitlines():
            k, _, resto = linea.partition(":")
            if k in ("VmHWM", "VmRSS"):
                datos[k] = int(resto.split()[0]) // 1024
        return datos.get("VmHWM") or datos.get("VmRSS", 0)
    except OSError:
        return 0


def puede_otro(n_actual, n_max, faltan, cpus, rss_mb, mem_avail_mb, vram_used_mb, vram_total_mb, gpu_util):
    """Decide con mediciones reales si añadir otro proceso Blender acelera sin arriesgar OOM de RAM o VRAM."""
    if n_actual >= n_max or faltan < 10:
        return False, "cuadros"
    need_ram = max(int(rss_mb * 1.25), 2048)
    if mem_avail_mb < need_ram + 1536:
        return False, f"RAM ({mem_avail_mb} MiB libre, hacen falta {need_ram + 1536})"
    vram_por = max(vram_used_mb / max(n_actual, 1), 600)
    if vram_used_mb + vram_por * 1.2 > vram_total_mb * 0.85:
        return False, f"VRAM ({vram_used_mb}/{vram_total_mb} MiB)"
    if cpus <= 2 and gpu_util >= 90:
        return False, f"GPU al {gpu_util}% con {cpus} vCPU"
    if n_actual >= 2 and gpu_util >= 88:
        return False, f"GPU ya al {gpu_util}%"
    return True, "ok"


def orden_worker(indice, total_max):
    if indice == 0:
        return "fwd"
    if indice == 1:
        return "rev"
    return f"rot:{indice}/{total_max}"


def trabaja():
    une()
    began = time.monotonic()
    while not (HOME / "listo").exists():
        if time.monotonic() - began > 600:
            raise SystemExit("Blender no terminó de instalarse")
        time.sleep(1)

    engine = os.environ.get("ENGINE", "")
    scene_engine = os.environ.get("SCENE_ENGINE", "")
    is_cycles = (engine == "CYCLES") or (not engine and scene_engine == "CYCLES")
    pide = os.environ["CUADROS"]
    cpus = os.cpu_count() or 2
    ram_tot, _ = mem_mb()
    gpu_name, _, vram_tot, _ = gpu_stats()
    n_max = 1 if is_cycles else max(1, int(os.environ.get("BLENDERS") or 2))

    gl_cache = ROOT / ".glcache"
    gl_cache.mkdir(exist_ok=True)
    base_env = {
        **os.environ,
        "SALIDA": f"{OUT}/f_%04d.png",
        "__GL_SHADER_DISK_CACHE": "1",
        "__GL_SHADER_DISK_CACHE_SKIP_CLEANUP": "1",
        "__GL_SHADER_DISK_CACHE_PATH": str(gl_cache),
    }
    base_cmd = [HOME / "blender", "-b", "--factory-startup", ROOT / "scene.blend", "--python-exit-code", "1"]
    if engine:
        base_cmd += ["-E", engine]
    if not is_cycles:
        base_cmd += ["--gpu-compilation-subprocesses", str(min(cpus, 8))]
    if n_max > 1 and cpus >= 4:
        base_cmd += ["-t", str(max(2, cpus // n_max))]
    base_cmd += ["-P", ROOT / "sombras.py"]
    if is_cycles:
        base_cmd += ["--", "--cycles-device", "OPTIX"]

    print(
        f"MAQUINA {gpu_name} ({vram_tot} MiB VRAM), {ram_tot // 1024} GiB RAM, {cpus} vCPU; max {n_max} Blender",
        flush=True,
    )

    began, pico, total, usados = time.monotonic(), 0, len(cuadros(pide)), 1
    for _ in range(3):
        hechos_set = set(hechos())
        for p in OUT.glob("f_*.png"):
            if p.name not in hechos_set:
                p.unlink(missing_ok=True)
        ps, tope, ultimo_arranque = [], n_max, 0.0
        while not ps or any(p.poll() is None for p in ps):
            # Arranca el primero para compilar shaders y medir RAM/VRAM reales antes de decidir si caben más.
            if not ps:
                env_w = {**base_env, "ORDEN_CUADROS": orden_worker(0, n_max)}
                ps.append(subprocess.Popen([str(c) for c in base_cmd], env=env_w, stdout=sys.stdout, stderr=sys.stderr))
                ultimo_arranque = time.monotonic()
                continue
            time.sleep(1)
            _, usada, _, util = gpu_stats()
            pico = max(pico, usada)
            n_hechos = len(hechos())
            if pico < 200 and (n_hechos or time.monotonic() - began > 300):
                for p in ps:
                    p.kill()
                raise SystemExit("La GPU no se usó: Blender está renderizando por CPU.")
            if len(ps) < tope and n_hechos > 0 and (len(ps) == 1 or time.monotonic() - ultimo_arranque >= 15):
                # Promedia 3 lecturas cortas de GPU para no decidir por un pico momentáneo.
                muestras = [gpu_stats() for _ in range(3) if not time.sleep(0.4)]
                v_usada = max(m[1] for m in muestras)
                u_media = sum(m[3] for m in muestras) // len(muestras)
                pico = max(pico, v_usada)
                rss = max((proc_rss_mb(p.pid) for p in ps if p.poll() is None), default=0)
                _, avail = mem_mb()
                ok, motivo = puede_otro(len(ps), tope, total - n_hechos, cpus, rss, avail, v_usada, vram_tot, u_media)
                if ok:
                    env_w = {**base_env, "ORDEN_CUADROS": orden_worker(len(ps), n_max)}
                    ps.append(subprocess.Popen([str(c) for c in base_cmd], env=env_w, stdout=sys.stdout, stderr=sys.stderr))
                    ultimo_arranque = time.monotonic()
                    usados = max(usados, len(ps))
                    print(
                        f"ESCALA +{len(ps)} Blender (RSS {rss} MiB, RAM libre {avail} MiB, VRAM {v_usada}/{vram_tot} MiB, GPU {u_media}%)",
                        flush=True,
                    )
                else:
                    tope = len(ps)
                    print(
                        f"ESCALA queda en {tope} Blender: {motivo} (RSS {rss} MiB, VRAM {v_usada}/{vram_tot} MiB, GPU {u_media}%)",
                        flush=True,
                    )
        if len(hechos()) >= total:
            break
    seg = time.monotonic() - began
    print(f"RENDER {seg:.0f}s, {len(hechos())} de {total} cuadros con {usados} Blender en {gpu_name}, pico GPU {pico} MiB", flush=True)
    if len(hechos()) < total:
        raise SystemExit("Blender no entregó todos los cuadros")


def recoge():
    e = json.loads(ENVIO.read_text()) if ENVIO.exists() else {"n": 0, "enviados": [], "lote": []}
    if e["lote"] and os.environ.get("RECIBIDO") == str(e["n"]):
        e["enviados"], e["lote"] = e["enviados"] + e["lote"], []
    if not e["lote"]:
        enviados_set = set(e["enviados"])
        e["lote"] = [p for p in hechos() if p not in enviados_set][:int(os.environ["LOTE"])]
        e["n"] += bool(e["lote"])
        with zipfile.ZipFile(ROOT / "envio.zip", "w", zipfile.ZIP_STORED) as z:
            for p in e["lote"]:
                z.write(OUT / p, p)
    ENVIO.write_text(json.dumps(e))
    fin = FIN.read_text() if FIN.exists() else ""
    print(f"ESTADO|{e['n'] if e['lote'] else 0}|{len(e['lote'])}|{len(e['enviados'])}|{fin}", flush=True)
    if fin and fin != "bien":
        print(LOG.read_text()[-1500:], flush=True)


if __name__ == "__main__":
    orden = os.environ["ORDEN"]
    # Una orden repetida, porque se cortó la respuesta de la primera, no hace nada.
    if orden == "instala":
        if not (ROOT / "instala").exists():
            (ROOT / "instala").touch()
            aparte("instalando")
    elif orden == "instalando":
        instala()
    elif orden == "render":
        if not OUT.exists():
            OUT.mkdir()
            aparte("trabaja")
    elif orden == "trabaja":
        try:
            trabaja()
            FIN.write_text("bien")
        except BaseException as x:
            FIN.write_text(f"{x}".replace("\n", " ")[:300] or "fallo")
            raise
    elif orden == "recoge":
        recoge()
