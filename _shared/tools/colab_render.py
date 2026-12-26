"""Lado de Colab de colab-render.ps1, que lo sube a /content y le da órdenes con la variable ORDEN.

instala   Deja Blender instalándose en segundo plano, mientras se sube la escena.
render    CUADROS=1-50,61-80: arranca el trabajo, que sigue aunque se corte la conexión.
recoge    Empaqueta hasta LOTE cuadros nuevos en envio.zip y dice cómo va. RECIBIDO=<número> confirma que el envío anterior llegó.
trabaja   Lo lanza `render` en un proceso aparte.
"""
import hashlib
import json
import os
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
        subprocess.Popen([sys.executable, str(ROOT / "colab_render.py")], env={**os.environ, "ORDEN": orden, **env}, stdout=log, stderr=log, start_new_session=True)


def instala():
    apt = subprocess.Popen(["apt-get", "install", "-qq", "-y", "libegl1", "libgl1", "libsm6", "libxi6", "libxxf86vm1", "libxfixes3", "libxrender1", "libxkbcommon0"], stdout=subprocess.DEVNULL)
    sh("wget", "-q", f"https://download.blender.org/release/Blender4.5/blender-{VERSION}-linux-x64.tar.xz", "-O", ROOT / "blender.tar.xz")
    sh("tar", "-xf", ROOT / "blender.tar.xz", "-C", ROOT)
    if apt.wait():
        raise SystemExit("apt-get no pudo instalar las librerías de Blender")
    # Colab trae libEGL_nvidia sin registrarla en glvnd: sin esto EEVEE renderiza por CPU con Mesa.
    Path("/usr/share/glvnd/egl_vendor.d/10_nvidia.json").write_text('{"file_format_version": "1.0.0", "ICD": {"library_path": "libEGL_nvidia.so.0"}}')
    (HOME / "listo").touch()


def cuadros(texto):
    return [f for r in texto.split(",") for a, b in [r.split("-")] for f in range(int(a), int(b) + 1)]


def hechos():
    """Cuadros terminados: Blender aparta cada uno con un archivo vacío y lo cambia por el bueno al acabar."""
    return sorted(p.name for p in OUT.glob("f_*.png") if p.stat().st_size)


def une():
    """La escena llega en trozos: los junta y comprueba que es la misma que salió."""
    huella = hashlib.sha256()
    with (ROOT / "scene.blend").open("wb") as f:
        for i in range(int(os.environ["PARTES"])):
            trozo = (ROOT / f"scene.{i:03d}").read_bytes()
            huella.update(trozo)
            f.write(trozo)
    if huella.hexdigest() != os.environ["HUELLA"]:
        raise SystemExit("La escena llegó incompleta a Colab")


def trabaja():
    une()
    began = time.monotonic()
    while not (HOME / "listo").exists():
        if time.monotonic() - began > 600:
            raise SystemExit("Blender no terminó de instalarse")
        time.sleep(1)
    engine, pide = os.environ.get("ENGINE", ""), os.environ["CUADROS"]
    # Varios Blender se reparten los cuadros solos: cada uno salta los que otro ya apartó.
    cmd = [HOME / "blender", "-b", ROOT / "scene.blend", "--python-exit-code", "1", *(["-E", engine] if engine else []), "-P", ROOT / "sombras.py", *(["--", "--cycles-device", "OPTIX"] if engine == "CYCLES" else [])]
    env = {**os.environ, "SALIDA": f"{OUT}/f_%04d.png"}
    # Un episodio entero (ep04-sift) pidió 6,2 GB de RAM por Blender: en una T4 solo cabe uno.
    caben = os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") // (7 * 2**30)
    n = 1 if engine == "CYCLES" else max(1, min(int(os.environ.get("BLENDERS") or 1), caben))
    began, pico, total = time.monotonic(), 0, len(cuadros(pide))
    for _ in range(3):
        for p in OUT.glob("f_*.png"):
            if p.name not in hechos():
                p.unlink()
        ps = []
        while len(ps) < n or any(p.poll() is None for p in ps):
            # El primero compila los shaders y los demás aprovechan su caché.
            if len(ps) < n and (not ps or hechos() or ps[0].poll() is not None):
                ps.append(subprocess.Popen([str(c) for c in cmd], env=env, stdout=sys.stdout, stderr=sys.stderr))
                continue
            time.sleep(1)
            pico = max(pico, int(subprocess.run(["nvidia-smi", "--query-gpu=memory.used", "--format=csv,noheader,nounits"], capture_output=True, text=True, check=True).stdout))
            if pico < 200 and (hechos() or time.monotonic() - began > 300):
                [p.kill() for p in ps]
                raise SystemExit("La GPU no se usó: Blender está renderizando por CPU.")
        if len(hechos()) >= total:
            break
    seg = time.monotonic() - began
    print(f"RENDER {seg:.0f}s, {len(hechos())} de {total} cuadros con {n} Blender, pico de memoria GPU {pico} MiB", flush=True)
    if len(hechos()) < total:
        raise SystemExit("Blender no entregó todos los cuadros")


def recoge():
    e = json.loads(ENVIO.read_text()) if ENVIO.exists() else {"n": 0, "enviados": [], "lote": []}
    if e["lote"] and os.environ.get("RECIBIDO") == str(e["n"]):
        e["enviados"], e["lote"] = e["enviados"] + e["lote"], []
    if not e["lote"]:
        e["lote"] = [p for p in hechos() if p not in set(e["enviados"])][:int(os.environ["LOTE"])]
        e["n"] += bool(e["lote"])
        with zipfile.ZipFile(ROOT / "envio.zip", "w", zipfile.ZIP_STORED) as z:
            for p in e["lote"]:
                z.write(OUT / p, p)
    ENVIO.write_text(json.dumps(e))
    fin = FIN.read_text() if FIN.exists() else ""
    print(f"ESTADO|{e['n'] if e['lote'] else 0}|{len(e['lote'])}|{len(e['enviados'])}|{fin}", flush=True)
    if fin and fin != "bien":
        print(LOG.read_text()[-1500:], flush=True)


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
