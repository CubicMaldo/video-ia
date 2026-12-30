"""Construye, revisa y renderiza las escenas de un episodio en un solo paso, repitiendo solo los planos que cambiaron.

    python tools/mc_shots.py episodes/<ep> construir   escena + check_scene.py
    python tools/mc_shots.py episodes/<ep> boceto      exports/boceto-vN.mp4: el video entero a saltos (uno de cada 5 cuadros), con plano y segundo escritos, para aprobar historia y ritmo
    python tools/mc_shots.py episodes/<ep> lamina      boards/lamina-1.jpg, -2…: una franja por toma con cómo empieza, qué pasa y cómo termina, el recorrido visto desde arriba
                                                       y el enlace con la toma anterior; avisa de los saltos sin explicar. Textos en boards/lamina.json (formato en tools/mc_lamina.py)
    python tools/mc_shots.py episodes/<ep> borrador    exports/borrador-animacion-vN.mp4 con la voz de edit/montaje.json, y qa/tira.jpg
    python tools/mc_shots.py episodes/<ep> edicion     exports/<ep>-limpio.mp4 provisional con el borrador aprobado, para montar mientras no hay render
    python tools/mc_shots.py episodes/<ep> lamina-final  boards/lamina-final-N.jpg: los mismos cuadros con el look y la calidad finales, al aprobarse el borrador
    python tools/mc_shots.py episodes/<ep> colab       render final en Colab, en segundo plano mientras se edita; acepta los parámetros de colab-render.ps1 (-Start 1 -End 24, -Gpu T4)
    python tools/mc_shots.py episodes/<ep> limpio      revisa blender/render_colab contra el borrador y pone el render final en exports/<ep>-limpio.mp4

Con edit/rotulos.json, la lámina y el borrador llevan encima un rótulo plano que no está en el render.
La lámina y el borrador son sencillos y rápidos, para decidir. Con mc_look, `lamina-final` y `colab` construyen aparte la escena
con todo el look, en blender/render_final/; el render final sale siempre de Colab a calidad completa.
La lámina y el borrador revisan además los planos que cambiaron (AVISO|): piernas dentro de bloques, pies que resbalan, piezas que parpadean, partículas cortadas,
arranques en falso, cortes con el mismo encuadre y saltos. Un AVISO se corrige o se marca con su motivo antes de enseñar el video; nunca se pasa por alto.
Un cuadro se repite si cambió algo que se ve en él (huellas de mc_cuadros.py); si solo cambió de sitio, se copia. La escena se vuelve a construir
si cambió algún archivo que pudo leer. `--todo` obliga a construir y a repetirlo todo. Lo que se guarda para ahorrar tiempo está en .cache/ y se puede borrar.
"""
import ctypes, functools, hashlib, json, os, re, shutil, subprocess, sys, tempfile, textwrap, threading, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SHARED = ROOT.parent / "_shared/tools"
if str(SHARED) not in sys.path:
    sys.path.insert(0, str(SHARED))
from paths import resolve_blender

BLENDER = resolve_blender()
FPS_DEFAULT = 30
SILUETA = .3
MISMO = 18, .45
PROCESOS = 3
POR_PROCESO = 40
PASO = 5
BLENDER_PY = ROOT / "tools/blender"
FUERA = [Path(os.environ.get("APPDATA", "")) / p for p in ("Blender Foundation/Blender/4.5/scripts/addons/MCprep_addon/MCprep_resources", "PrismLauncher/libraries/com/mojang/minecraft/26.3")]


def ep_fps(ep):
    p = ep / "edit/montaje.json"
    return int(json.loads(p.read_text(encoding="utf-8")).get("fps", FPS_DEFAULT)) if p.exists() else FPS_DEFAULT


def blender(*args, **env):
    r = subprocess.run([BLENDER, "-b", *map(str, args)], capture_output=True, text=True, encoding="utf-8", errors="replace", env={**os.environ, **env})
    keep = [l for l in (r.stdout + r.stderr).splitlines() if l.startswith(("I|", "FALLO|", "AVISO|", "D|", "Traceback", "  File")) or ("Error" in l and "Not freed" not in l)]
    if r.returncode:
        sys.exit("\n".join(keep) or r.stdout[-1500:])
    return keep


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-y", "-v", "error", *map(str, args)], check=True)


def scene(ep, final=False):
    return ep / "blender" / ("render_final" if final else "") / f"{ep.name}.blend"


def firma(p):
    try:
        e = os.stat(p)
        return [e.st_size, e.st_mtime_ns]
    except OSError:
        return None


def guardado(ep, final, nombre):
    return ROOT / ".cache" / f"{ep.name}-{'final' if final else 'sencilla'}" / nombre


def entradas():
    """Resumen de tamaño y fecha de todo lo que puede leer una construcción: recursos, rigs, librería y las carpetas blender/ de los episodios, sin lo que ellas producen."""
    h = hashlib.md5()

    def mira(d):
        for e in sorted(os.scandir(d), key=lambda e: e.name):
            if e.is_dir():
                if e.name not in ("__pycache__", "_backups") and not (e.name.startswith("render") and Path(d).name == "blender"):
                    mira(e.path)
            elif not e.name.endswith((".blend1", ".blend2")) and e.name != "planos.json" and e.name != f"{Path(d).parent.name}.blend":
                h.update(repr((e.path, e.stat().st_size, e.stat().st_mtime_ns)).encode())
    for d in (ROOT / "assets", BLENDER_PY, *sorted(ROOT.glob("episodes/*/blender")), *FUERA):
        if d.is_dir():
            mira(d)
    return h


def build(ep, final=False):
    blend = scene(ep, final)
    mark = blend.with_name("planos.json")
    if blend.exists() and (not mark.exists() or blend.stat().st_mtime > mark.stat().st_mtime + 120):
        sys.exit(f"{blend} se guardó a mano después de construirlo y shots.py lo reemplazaría: pasar esos cambios a shots.py y mover el archivo.")
    blend.parent.mkdir(exist_ok=True)
    nota, cuadro = guardado(ep, final, "entradas.json"), guardado(ep, final, "cuadros.json")
    h = entradas()
    h.update(repr((str(ep), firma(BLENDER), firma(SHARED / "check_scene.py"), os.environ.get("SOLO"))).encode())
    antes = json.loads(nota.read_text(encoding="utf-8")) if nota.exists() and "--todo" not in sys.argv else {}
    salidas = lambda: [firma(p) for p in (blend, mark, cuadro)]
    if antes.get("entradas") == h.hexdigest() and antes["salidas"] == salidas() and all(firma(p) == v for p, v in antes["otras"].items()):
        lineas = antes["lineas"] + ["I| nada cambió: vale la última construcción"]
    else:
        nota.parent.mkdir(parents=True, exist_ok=True)
        nota.unlink(missing_ok=True)
        cuadro.unlink(missing_ok=True)
        todas = blender("--factory-startup", "--python-exit-code", 1, "--python-expr", f"import sys; sys.path.insert(0, {str(BLENDER_PY)!r}); import mc_rapido", "-P", ep / "blender/shots.py",
                        "-P", BLENDER_PY / "mc_cuadros.py", "-P", SHARED / "check_scene.py", "--python-expr", "import mc_rapido; mc_rapido.anota()", "--", blend,
                        CALIDAD="final" if final else "sencilla", REVISA="0", CUADROS=str(cuadro))
        lineas, sabidas = [l for l in todas if not l.startswith("D|")], [os.path.normcase(p) for p in (ROOT / "assets", BLENDER_PY, ROOT / ".cache", blend.parent, tempfile.gettempdir(), FUERA[0].parents[3] / "extensions/.cache", *FUERA)]
        otras = [l[2:] for l in todas if l.startswith("D|") and not os.path.normcase(l[2:]).startswith(tuple(sabidas))]
        nota.write_text(json.dumps({"entradas": h.hexdigest(), "salidas": salidas(), "otras": {p: firma(p) for p in otras}, "lineas": lineas}), encoding="utf-8")
    print("\n".join(lineas))
    return {int(n): v for n, v in json.loads(mark.read_text(encoding="utf-8")).items()}


def huellas(ep, shots, final=False):
    """{cuadro: huella}. Si no hay huellas por cuadro de esta misma construcción, sale de la del plano: cambia todo el plano a la vez."""
    p = guardado(ep, final, "cuadros.json")
    finas = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
    out = {}
    for n, (a, b, _, plano, *_) in shots.items():
        suya, lista = finas.get(str(n), (None, []))
        out.update(zip(range(a, b + 1), lista) if suya == plano and len(lista) == b - a + 1 else ((f, f"{plano}:{f}") for f in range(a, b + 1)))
    return out


def entero(p):
    """Si la imagen se escribió hasta el final."""
    try:
        with open(p, "rb") as f:
            f.seek(-2, 2)
            return f.read() in (b"\xff\xd9", b"\x60\x82")
    except OSError:
        return False


def aprovecha(name, tiene, quiere, anota):
    """Prepara en disco los cuadros de `quiere` {cuadro: huella}: deja los que valen, copia los que solo cambiaron de sitio y borra los viejos.
    Llama a `anota` con lo que hay en la carpeta antes de tocar nada más, para que un corte a medias no deje cuadros mal apuntados. Devuelve los que faltan."""
    valen = {f for f, h in tiene.items() if entero(name(f))}
    donde = {tiene[f]: f for f in sorted(valen)}
    copia = {f: donde[h] for f, h in quiere.items() if h in donde and not (f in valen and tiene[f] == h)}
    faltan = [f for f, h in quiere.items() if h not in donde]
    with tempfile.TemporaryDirectory(dir=name(0).parent) as tmp:
        for f, g in copia.items():
            shutil.copyfile(name(g), f"{tmp}/{f}")
        for f in (*copia, *faltan):
            name(f).unlink(missing_ok=True)
        anota({**{f: h for f, h in tiene.items() if f in valen}, **quiere})
        for f in copia:
            os.replace(f"{tmp}/{f}", name(f))
    return sorted(faltan)


def ram_libre():
    """GB de memoria sin usar."""
    class Estado(ctypes.Structure):
        _fields_ = [("largo", ctypes.c_ulong), ("carga", ctypes.c_ulong), *((n, ctypes.c_ulonglong) for n in ("total", "libre", "a", "b", "c", "d", "e"))]
    e = Estado(largo=ctypes.sizeof(Estado))
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(e))
    return e.libre / 2 ** 30


def spans(frames):
    """[1, 2, 3, 7, 8] -> "1-3,7-8"."""
    cuts = [0] + [i for i in range(1, len(frames)) if frames[i] != frames[i - 1] + 1] + [len(frames)]
    return ",".join(f"{frames[a]}-{frames[b - 1]}" for a, b in zip(cuts, cuts[1:]))


def revisa(ep, planos):
    """Las comprobaciones de cámara de check_scene.py en los planos que cambiaron, en varios Blender a la vez."""
    def parte(v):
        return blender(scene(ep), "--python-exit-code", 1, "-P", SHARED / "check_scene.py", REVISA=",".join(f"{n:02d}" for n in v))
    with ThreadPoolExecutor(2) as pool:
        lineas = [l for r in pool.map(parte, [v for v in (planos[::2], planos[1::2]) if v]) for l in r]
    return "\n".join(dict.fromkeys(l for l in lineas if l.startswith("AVISO|"))) or f"I| planos {planos}: nada que corregir a la vista de la cámara"


def cortes(name, shots, done):
    """Avisa de los cortes entre dos tomas con casi el mismo encuadre, que parecen un fallo, y de los saltos de un solo cuadro dentro de una toma."""
    end, nada = max(v[1] for v in shots.values()), np.zeros((160, 90, 3), np.int16)
    mira = {f for n in done for f in range(shots[n][0] - 1, shots[n][1] + 2)}
    with ThreadPoolExecutor(os.cpu_count()) as pool:
        x = list(pool.map(lambda f: np.asarray(Image.open(name(f)).convert("RGB").resize((90, 160), Image.BOX)).astype(np.int16) if f in mira else nada, range(1, end + 1)))
    return saltos(x, {n: v[:2] for n, v in shots.items()}, done)


def saltos(x, shots, done):
    dif = [np.abs(p - q) for p, q in zip(x, x[1:])]
    d, igual = [float(q.mean()) for q in dif], [float((q.max(-1) < 8).mean()) for q in dif]
    fin, out = {b: n for n, (_, b) in shots.items()}, []
    for f in range(1, len(x)):
        n = next(n for n, (a, b) in shots.items() if a <= f <= b)
        if f in fin:
            sigue = next(m for m, (a, _) in shots.items() if a == f + 1)
            if {n, sigue} & set(done) and (d[f - 1] < MISMO[0] or igual[f - 1] > MISMO[1]):
                out.append(f"corte {f}-{f + 1}, planos {n} y {sigue}: casi el mismo encuadre, parece un salto; hacer una sola toma o cambiar de tamaño de plano")
        elif n in done:
            cerca = [d[g - 1] for g in range(f - 3, f + 4) if g != f and shots[n][0] <= g < shots[n][1]]
            if d[f - 1] > 6 and d[f - 1] > 5 * np.median(cerca):
                out.append(f"plano {n}: la imagen salta en el cuadro {f + 1}; mirar si es a propósito (una luz, un golpe)")
    return out


def cabe_otro():
    """Si los Blender en marcha dejan sitio a uno más: ni la tarjeta ni la memoria están al límite. Sin nvidia-smi no se sabe, y no cabe."""
    if not shutil.which("nvidia-smi"):
        return False
    mide = lambda: [int(x) for x in subprocess.run(["nvidia-smi", "--query-gpu=utilization.gpu,memory.used,memory.total", "--format=csv,noheader,nounits"], capture_output=True, text=True, check=True).stdout.splitlines()[0].split(",")]
    uso, usada, total = np.mean([(time.sleep(.5), mide())[1] for _ in range(6)], 0)
    return uso < 85 and usada * 1.5 < total * .9 and ram_libre() > 2.5


def reparte(ep, mode, out, name, faltan):
    """Renderiza los cuadros que faltan con dos Blender a la vez, y un tercero si cabe; con el look final, uno solo.
    Si alguno se cae, los demás siguen y se repite lo que quede mientras avance."""
    fallos = 0
    while faltan and fallos < 2:
        n = 1 if mode == "final" else min(PROCESOS, -(-len(faltan) // POR_PROCESO))
        with tempfile.TemporaryDirectory() as tmp:
            turnos, acaba = Path(tmp, "turnos"), threading.Event()
            turnos.mkdir()

            def uno(k):
                if k > 1 and (acaba.wait(15) or not cabe_otro()):
                    return
                suyo = Path(tmp, f"temp{k}")
                suyo.mkdir()
                subprocess.run([BLENDER, "-b", str(scene(ep, mode == "final")), "--python-exit-code", "1", "-P", str(BLENDER_PY / "mc_render.py"), "--", mode, str(out), spans(faltan), str(turnos), f"{k}/{n}"],
                               capture_output=True, env={**os.environ, "TEMP": str(suyo), "TMP": str(suyo)})
                acaba.set()
            with ThreadPoolExecutor(n) as pool:
                list(pool.map(uno, range(n)))
        quedan = [f for f in faltan if not entero(name(f))]
        fallos = fallos + 1 if len(quedan) == len(faltan) else 0
        faltan = quedan
    if faltan:
        sys.exit(f"Blender no entregó los cuadros {faltan[:10]}")


def render(ep, mode, shots, frames_of, force):
    """Deja en blender/render_<modo>/ los cuadros de los planos que cambiaron o que falten, repitiendo solo los que no estén ya.
    Devuelve esos planos, cómo se llama cada cuadro y `cierra`, que imprime las comprobaciones de cámara, hechas mientras tanto, y da el render por terminado."""
    out = ep / f"blender/render_{mode}"
    out.mkdir(exist_ok=True)
    log, registro = out / "huellas.json", out / "cuadros.json"
    name = lambda f: out / f"a{f:04d}.jpg"
    son = huellas(ep, shots, mode == "final")
    pide = {str(n): [[f, son[f]] for f in frames_of(n, v)] for n, v in shots.items()}
    if force:
        hecho = {"planos": {}, "cuadros": {}}
    elif registro.exists():
        hecho = json.loads(registro.read_text())
    else:
        old = json.loads(log.read_text()) if log.exists() else {}
        iguales = {n: fr for n, fr in pide.items() if old.get(n) == shots[int(n)][3]}
        hecho = {"planos": iguales, "cuadros": {str(f): h for fr in iguales.values() for f, h in fr}}
    hay = {e.name for e in os.scandir(out)}
    vale = lambda f, h: hecho["cuadros"].get(str(f)) == h and name(f).name in hay
    todo = [int(n) for n, fr in pide.items() if fr and not (hecho["planos"].get(n) == fr and all(vale(*x) for x in fr))]
    cuadros, nuevos, quiere = hecho["cuadros"], [], {f: h for n in todo for f, h in pide[str(n)]}

    def anota(hay, planos={}):
        cuadros.clear()
        cuadros.update({str(f): h for f, h in hay.items()})
        registro.write_text(json.dumps({"planos": planos, "cuadros": cuadros}))

    if todo:
        nuevos = aprovecha(name, {int(f): h for f, h in cuadros.items()}, quiere, anota)
        primero = {son[f]: f for f in reversed(nuevos)}
        reparte(ep, mode, out, name, sorted(primero.values()))
        for f in set(nuevos) - set(primero.values()):
            shutil.copyfile(name(primero[son[f]]), name(f))
    print(f"{mode}: {len(todo)} de {len(shots)} planos renderizados {sorted(todo)}" + f", {len(nuevos)} cuadros nuevos de {len(quiere)}" * bool(todo), flush=True)
    revision = ThreadPoolExecutor(1).submit(revisa, ep, sorted(todo)) if todo and mode not in ("final", "boceto") else None

    def cierra():
        if revision:
            print(revision.result(), flush=True)
        anota(dict(cuadros), pide)
        log.write_text(json.dumps({n: v[3] for n, v in shots.items()}))
    return sorted(todo), name, cierra


def cuadros_de(video):
    """Los cuadros de un rótulo animado, extraídos una sola vez en .cache/rotulos."""
    out = ROOT / ".cache/rotulos" / hashlib.md5(f"{video}{firma(video)}".encode()).hexdigest()[:16]
    if not (out / "listo").exists():
        out.mkdir(parents=True, exist_ok=True)
        ffmpeg("-i", video, "-vf", "scale=540:-2", "-pix_fmt", "rgba", out / "%04d.png")
        (out / "listo").touch()
    return sorted(out.glob("*.png"))


def labels(ep, name):
    """Lee un cuadro con su rótulo plano encima, según edit/rotulos.json: [[primer cuadro, último, "rotulo.png"], ...]. Sin ese archivo, el cuadro tal cual.
    El rótulo no entra en el render de Blender: en FilmCraft es un clip suelto."""
    p = ep / "edit/rotulos.json"
    table = json.loads(p.read_text(encoding="utf-8")) if p.exists() else []
    fijo = functools.lru_cache(None)(lambda png, size: Image.open(ep / "edit" / png).resize(size, Image.LANCZOS))
    sueltos = {t: cuadros_de(ep / "edit" / t) for *_, t in table if t.endswith(".mov")}

    def rotulo(png, size, k):
        if png not in sueltos:
            return fijo(png, size)
        return Image.open(sueltos[png][min(k, len(sueltos[png]) - 1)]).convert("RGBA").resize(size, Image.LANCZOS)

    def frame(f, other=None):
        im = Image.open(name(f)).convert("RGB")
        for png, k in [(other, 0)] if other else [(t, f - a) for a, b, t in table if a <= f <= b]:
            top = rotulo(png, im.size, k)
            im.paste(top, (0, 0), top)
        return im
    return frame, table


def rotula(ep, name, frame, table, end):
    """Pone los rótulos en con_rotulo/, varios cuadros a la vez y solo donde cambió el cuadro o su rótulo. Devuelve la carpeta."""
    src = name(1).parent / "con_rotulo"
    src.mkdir(exist_ok=True)
    nota, sale = src / "hechos.json", lambda f: src / f"a{f:04d}.jpg"
    hechos = json.loads(nota.read_text(encoding="utf-8")) if nota.exists() else {}
    marcas = {str(f): [firma(name(f)), [[t, firma(ep / "edit" / t)] for a, b, t in table if a <= f <= b]] for f in range(1, end + 1)}
    with ThreadPoolExecutor(os.cpu_count()) as pool:
        list(pool.map(lambda f: frame(f).save(sale(f), quality=95), [f for f in range(1, end + 1) if hechos.get(str(f)) != marcas[str(f)] or not entero(sale(f))]))
    nota.write_text(json.dumps(marcas), encoding="utf-8")
    return src


def tramos(tomas, cols):
    """Tramos de barra de la lámina: (primera celda, última, viene de la fila anterior, sigue en la siguiente). Cada tramo es una sola toma en una sola fila."""
    n, out = len(tomas), []
    for i in range(n):
        antes = i > 0 and tomas[i] == tomas[i - 1]
        if antes and i % cols:
            out[-1][1] = i
        else:
            out.append([i, i, antes, False])
        out[-1][3] = i + 1 < n and tomas[i + 1] == tomas[i] and (i + 1) % cols == 0
    return [tuple(x) for x in out]


def lamina_por_tomas(ep, shots, force, mode, ficha):
    """boards/lamina-1.jpg, -2…: una franja por toma con principio, claves y final, recorrido visto desde arriba y enlace con la toma anterior."""
    import mc_lamina as T
    quiere = {f for t in ficha["tomas"] for f, _ in T.cuadros(t, shots)}
    _, name, cierra = render(ep, mode, shots, lambda n, v: sorted(f for f in quiere if v[0] <= f <= v[1]), force)
    blend, planta, dibujo = scene(ep, mode == "final"), ep / f"blender/render_{mode}/planta.json", BLENDER_PY / "mc_planta.py"
    if force or not planta.exists() or planta.stat().st_mtime <= max(blend.stat().st_mtime, dibujo.stat().st_mtime):
        blender(blend, "--python-exit-code", 1, "-P", dibujo, "--", blend.with_name("planos.json"), planta)
    hechos, avisos = T.dibuja(ficha, shots, json.loads(planta.read_text(encoding="utf-8")), labels(ep, name)[0], ep_fps(ep), ep / f"boards/lamina{'-final' * (mode == 'final')}")
    cierra()
    print("\n".join([*map(str, hechos), *(f"AVISO| {a}" for a in avisos)]))


def lamina(ep, shots, force, mode="lamina"):
    fps = ep_fps(ep)
    table = json.loads((ep / "boards/lamina.json").read_text(encoding="utf-8"))
    if isinstance(table, dict):
        return lamina_por_tomas(ep, shots, force, mode, table)
    _, name, cierra = render(ep, mode, shots, lambda n, v: [f for _, f, *_ in table if v[0] <= f <= v[1]], force)
    frame, _ = labels(ep, name)
    (W, H), G, T, cols = (540, 960) if mode == "final" else (400, 711), 28, 206, 5
    B, L = 44, 60
    out = ep / f"boards/lamina{'-final' * (mode == 'final')}.jpg"
    font = lambda s, b=False: ImageFont.truetype("C:/Windows/Fonts/" + ("bahnschrift.ttf" if b else "segoeui.ttf"), s)
    im = Image.new("RGB", (cols * (W + G) + G, -(-len(table) // cols) * (H + T) + G + L), "#F1EEE6")
    d = ImageDraw.Draw(im)
    bold = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 22)
    cell = lambda i: (G + i % cols * (W + G), G + L + i // cols * (H + T))
    seg = lambda f: f"{f / fps:.1f}".replace(".", ",")
    tomas = [next(n for n, v in shots.items() if v[0] <= f <= v[1]) for _, f, *_ in table]
    d.rectangle((G, G, G + 40, G + 30), fill="#C8501E")
    d.text((G + 52, G + 15), "Barra unida y flecha: la misma toma, sin corte", font=bold, fill="#1E1C18", anchor="lm")
    d.rectangle((G + 640, G, G + 680, G + 30), fill="#6E685C")
    d.text((G + 692, G + 15), "Barra suelta: toma de un solo cuadro. Donde termina una barra, hay corte", font=bold, fill="#1E1C18", anchor="lm")
    for i, j, viene, sigue in tramos(tomas, cols):
        (x, y), x2 = cell(i), cell(j)[0] + W
        a, b = shots[tomas[i]][:2]
        juntas = [str(table[k][0]) for k in range(len(table)) if tomas[k] == tomas[i]]
        varias = len(juntas) > 1
        d.rectangle((x - G * viene, y, x2 + G * sigue, y + B - 8), fill="#C8501E" if varias else "#6E685C")
        quien = " → ".join(dict.fromkeys(juntas)) + " · " if varias else ""
        d.text((x + 12, y + (B - 8) / 2), f"{'sigue ' if viene else ''}{quien}{seg(a - 1)} a {seg(b)} s", font=bold, fill="white", anchor="lm")
        if sigue:
            d.text((x2 - 12, y + (B - 8) / 2), "sigue abajo", font=bold, fill="white", anchor="rm")
        for k in range(i, j):
            cx, cy = cell(k)[0] + W + G / 2, y + B + H / 2
            d.polygon([(cx - 11, cy - 24), (cx + 11, cy), (cx - 11, cy + 24)], fill="#C8501E")
    for i, (n, f, voz, act, *other) in enumerate(table):
        x, y = cell(i)
        y += B
        im.paste(frame(f, *other).resize((W, H), Image.LANCZOS), (x, y))
        d.text((x, y + H + 8), str(n), font=font(30, True), fill="#1E1C18")
        d.text((x + W, y + H + 14), f"{(f - 1) / fps:.1f} s".replace(".", ","), font=font(22, True), fill="#5C574C", anchor="ra")
        lines = textwrap.wrap(voz, 34)
        for k, l in enumerate(lines):
            d.text((x, y + H + 44 + k * 26), l, font=font(21), fill="#1E1C18")
        d.text((x, y + H + 46 + len(lines) * 26), act, font=font(18), fill="#5C574C")
    im.save(out, quality=90)
    cierra()
    print(out)


def voice(ep, frames):
    """Argumentos de ffmpeg con la voz en los tiempos de montaje.json; sin voz todavía, vídeo mudo."""
    fps = ep_fps(ep)
    p = ep / "edit/montaje.json"
    cfg = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
    if not cfg.get("frases") or not (wav := ep / "edit" / cfg["voz"]).exists():
        return []
    sys.path.insert(0, str(SHARED))
    from montaje import cut_voice, voice_level
    clips = cut_voice(cfg["frases"], voice_level(wav), fps, frames)
    parts = "".join(f"[1:a]atrim={s}:{s + n / fps},asetpts=PTS-STARTPTS,adelay={round(f / fps * 1000)}:all=1[v{i}];" for i, (f, s, n) in enumerate(clips))
    mix = "".join(f"[v{i}]" for i in range(len(clips))) + f"amix={len(clips)}:normalize=0,apad,asetpts=N/SR/TB[v]"
    return ["-i", wav, "-filter_complex", parts + mix, "-map", "0:v", "-map", "[v]", "-c:a", "aac", "-b:a", "192k"]


def version(ep, nombre):
    k = max([int(m[1]) for p in (ep / "exports").glob(f"{nombre}-v*.mp4") if (m := re.search(r"-v(\d+)$", p.stem))], default=0) + 1
    return ep / f"exports/{nombre}-v{k}.mp4"


def muestras(shots):
    """[(plano, cuadro, cuántos cuadros dura)]: cada toma empieza en su primer cuadro, así que los cortes caen donde deben."""
    return [(n, f, min(PASO, v[1] - f + 1)) for n, v in sorted(shots.items(), key=lambda x: x[1][0]) for f in range(v[0], v[1] + 1, PASO)]


def boceto(ep, shots, force):
    fps, lista = ep_fps(ep), muestras(shots)
    _, name, cierra = render(ep, "boceto", shots, lambda n, v: [f for m, f, _ in lista if m == n], force)
    out, end, frame = version(ep, "boceto"), max(v[1] for v in shots.values()), labels(ep, name)[0]
    with tempfile.TemporaryDirectory() as tmp:
        def pinta(x):
            n, f, dura = x
            im = frame(f)
            ImageDraw.Draw(im).text((10, 8), f"plano {n} · {(f - 1) / fps:.1f} s".replace(".", ","), font=ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 20), fill="white", stroke_width=3, stroke_fill="black")
            im.save(Path(tmp, f"a{f:04d}.jpg"), quality=92)
            for k in range(1, dura):
                os.link(Path(tmp, f"a{f:04d}.jpg"), Path(tmp, f"a{f + k:04d}.jpg"))
        with ThreadPoolExecutor(os.cpu_count()) as pool:
            list(pool.map(pinta, lista))
        ffmpeg("-framerate", fps, "-i", Path(tmp, "a%04d.jpg"), *voice(ep, end), "-vf", "scale=720:1280:flags=lanczos", "-c:v", "libx264", "-crf", 20, "-pix_fmt", "yuv420p", "-t", end / fps, out)
    cierra()
    print(f"{out}\nSiguiente: cuando el usuario apruebe historia y ritmo, `lamina`.")


def draft(ep, shots, force):
    fps = ep_fps(ep)
    done, name, cierra = render(ep, "borrador", shots, lambda n, v: range(v[0], v[1] + 1), force)
    if not done:
        cierra()
        return print("Nada cambió: sigue valiendo el último borrador.")
    end = max(v[1] for v in shots.values())
    out = version(ep, "borrador-animacion")
    frame, table = labels(ep, name)
    src, nuevo = rotula(ep, name, frame, table, end) if table else name(1).parent, out.with_suffix(".nuevo.mp4")
    saltan = ThreadPoolExecutor(1).submit(cortes, name, shots, done)
    ffmpeg("-framerate", fps, "-i", src / "a%04d.jpg", *(voz := voice(ep, end)), "-vf", "scale=720:1280:flags=lanczos", "-c:v", "libx264", "-crf", 18, "-pix_fmt", "yuv420p", "-t", end / fps, nuevo)
    if voz:
        r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=duration", "-of", "csv=p=0", str(nuevo)], capture_output=True, text=True, check=True)
        if abs(float(r.stdout) - end / fps) > .1:
            sys.exit(f"{nuevo}: la voz dura {r.stdout.strip()} s y el video {end / fps} s")
    per, w, h = 12 if len(done) <= 4 else 6, 150, 267
    cols = 12 // per
    im = Image.new("RGB", (12 * w + 8 * (cols - 1), -(-len(done) // cols) * (h + 24)), "#1E1C18")
    d = ImageDraw.Draw(im)
    for i, n in enumerate(done):
        a, b = shots[n][:2]
        x, y = i % cols * (per * w + 8), i // cols * (h + 24)
        d.text((x + 4, y + 2), f"plano {n} · {a}-{b}", font=ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 15), fill="white")
        for j in range(per):
            im.paste(frame(a + round(j * (b - a) / (per - 1))).resize((w - 4, h), Image.LANCZOS), (x + j * w + 2, y + 24))
    im.save(ep / "qa/tira.jpg", quality=88)
    cierra()
    nuevo.replace(out)
    print("\n".join(f"AVISO| {a}" for a in saltan.result()))
    print(f"{out}\n{ep / 'qa/tira.jpg'}\nSiguiente: cuando el usuario lo apruebe, proponerle `lamina-final`.")


def provisional(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format_tags=comment", "-of", "csv=p=0", str(path)], capture_output=True, text=True, check=True)
    return r.stdout.strip() == "borrador"


def deliver(ep, src, crf, *tag):
    """Escribe exports/<ep>-limpio.mp4. El nombre no cambia entre el borrador y el render: el timeline conserva cortes y sonidos."""
    fps = ep_fps(ep)
    out = ep / f"exports/{ep.name}-limpio.mp4"
    new = out.with_suffix(".nuevo.mp4")
    ffmpeg("-framerate", fps, "-i", src, "-vf", "scale=1080:1920:flags=lanczos:out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-crf", crf, "-preset", "slow",
           "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", *tag, new)
    try:
        new.replace(out)
    except PermissionError:
        new.unlink()
        sys.exit(f"{out} está abierto: guardar y cerrar el proyecto en FilmCraft, y repetir")
    print(out)


def free(ep):
    out = ep / f"exports/{ep.name}-limpio.mp4"
    if out.exists() and not provisional(out):
        sys.exit(f"ya existe el render final {out}: moverlo antes de rehacerlo")


def same_scene(ep, shots):
    log = ep / "blender/render_borrador/huellas.json"
    if not log.exists() or json.loads(log.read_text()) != {str(n): v[3] for n, v in shots.items()}:
        sys.exit("el borrador no corresponde a la escena actual: hacer `borrador` antes")


def colab(ep, shots, args):
    """Lanza el render final en Colab. Si la animación o el look cambiaron desde la última vez, quita los cuadros que ya no valen y solo repite esos."""
    same_scene(ep, shots)
    final, out = build(ep, True), ep / "blender/render_colab"
    log, registro, frames = out / "huellas.json", out / "cuadros.json", {int(p.stem[2:]): p for p in out.glob("f_*.png")}
    if frames and not log.exists():
        sys.exit(f"{out} tiene cuadros de otro render: moverlos antes de empezar")
    old, son = json.loads(log.read_text()) if log.exists() else {}, huellas(ep, final, True)
    new = {str(n): [v[3], final[n][3]] for n, v in shots.items()}
    tiene = {int(f): h for f, h in json.loads(registro.read_text()).items()} if registro.exists() else {
        f: son[f] for n, v in shots.items() if old.get(str(n), [0, 0])[1] == new[str(n)][1] for f in range(v[0], v[1] + 1)}
    out.mkdir(exist_ok=True)
    faltan = aprovecha(lambda f: out / f"f_{f:04d}.png", tiene, son, lambda hay: registro.write_text(json.dumps(hay)))
    for f in set(frames) - set(son):
        frames[f].unlink()
    log.write_text(json.dumps(new))
    print(f"colab: {len(son) - len(faltan)} cuadros ya hechos, {len(set(frames) & set(faltan) | set(frames) - set(son))} retirados porque cambiaron", flush=True)
    gpu = [] if "-Gpu" in args else ["-Gpu", "L4"]
    sys.exit(subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(ROOT / "tools/colab-render.ps1"), "-Blend", str(scene(ep, True)), "-OutDir", str(out), *gpu, *args], env={**os.environ, "REVISA": "0"}).returncode)


def strange(final, low, shots):
    """Cuadros que no cuadran con el borrador sencillo, que tiene otra luz: los que saltan respecto a sus vecinos y los planos con otra silueta."""
    diff = np.abs(final - low).mean((1, 2, 3))
    edges = lambda x: np.hypot(*np.gradient(x.mean(3), axis=(1, 2)))
    bad = []
    for a, b, *_ in shots.values():
        d, (p, q) = diff[a - 1:b], (edges(x[a - 1:b]).reshape(b - a + 1, -1) for x in (final, low))
        p, q = p - p.mean(1, keepdims=True), q - q.mean(1, keepdims=True)
        same = (p * q).sum(1) / np.maximum(np.sqrt((p ** 2).sum(1) * (q ** 2).sum(1)), 1e-6)
        near = np.array([np.median(d[max(0, i - 4):i + 5]) for i in range(len(d))])
        bad += [a + int(i) for i in np.flatnonzero((np.abs(d - near) > 8) | (same < SILUETA))]
    return bad


def edit_video(ep, shots):
    free(ep)
    same_scene(ep, shots)
    deliver(ep, ep / "blender/render_borrador/a%04d.jpg", 18, "-metadata", "comment=borrador")


def clean(ep, shots):
    free(ep)
    end, src, low = max(v[1] for v in shots.values()), ep / "blender/render_colab", ep / "blender/render_borrador"
    frames = [src / f"f_{f:04d}.png" for f in range(1, end + 1)]
    lost = [p.name for p in frames if not p.exists()]
    if lost:
        sys.exit(f"faltan {len(lost)} cuadros de Colab: {lost[:8]}")
    same_scene(ep, shots)
    looks, log = "activa(" in (ep / "blender/shots.py").read_text(encoding="utf-8"), src / "huellas.json"
    if looks and (not log.exists() or {n: v[0] for n, v in json.loads(log.read_text()).items()} != {str(n): v[3] for n, v in shots.items()}):
        sys.exit("los cuadros de Colab no son de esta animación con el look final: hacer `colab`, que solo repite lo que cambió")
    small = lambda p: np.asarray(Image.open(p).convert("RGB").resize((90, 160), Image.BOX), float)
    sizes = {Image.open(p).size for p in frames}
    with ThreadPoolExecutor(os.cpu_count()) as pool:
        a, b = np.array(list(pool.map(small, frames))), np.array(list(pool.map(small, [low / f"a{f:04d}.jpg" for f in range(1, end + 1)])))
    diff = np.abs(a - b).mean((1, 2, 3))
    odd = strange(a, b, shots) if looks else [int(i) + 1 for i in np.flatnonzero(diff > max(8, 4 * np.median(diff)))]
    print(f"{end} cuadros de {sizes}; diferencia con el borrador: mediana {np.median(diff):.2f}, máxima {diff.max():.2f} en el {diff.argmax() + 1}")
    if len(sizes) != 1 or odd and "--visto" not in sys.argv:
        sys.exit(f"mirar antes de seguir, no coinciden con el borrador: {odd[:12]}. Si están bien, repetir con --visto")
    deliver(ep, src / "f_%04d.png", 14)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    if len(sys.argv) < 3 or sys.argv[2] not in ("construir", "boceto", "lamina", "borrador", "lamina-final", "colab", "edicion", "limpio"):
        sys.exit(__doc__)
    if os.environ.get("SOLO") and sys.argv[2] != "construir":
        sys.exit(f"SOLO={os.environ['SOLO']} deja vacíos los demás planos y solo vale con `construir`: quitarlo (Remove-Item Env:SOLO) y repetir `{sys.argv[2]}`.")
    # Windows suspende el PC a los 10 minutos sin teclado ni ratón, también a mitad de un render.
    ctypes.windll.kernel32.SetThreadExecutionState(0x80000001)
    ep, what = Path(sys.argv[1]).resolve(), sys.argv[2]
    shots, force = build(ep), "--todo" in sys.argv
    if what == "boceto":
        boceto(ep, shots, force)
    elif what == "lamina":
        lamina(ep, shots, force)
    elif what == "borrador":
        draft(ep, shots, force)
    elif what == "lamina-final":
        same_scene(ep, shots)
        lamina(ep, build(ep, True), force, "final")
        print("Siguiente: si el usuario la aprueba, `colab` en segundo plano y, a la vez, `edicion` para montar y poner sonidos.")
    elif what == "edicion":
        edit_video(ep, shots)
    elif what == "colab":
        colab(ep, shots, sys.argv[3:])
    elif what == "limpio":
        clean(ep, shots)
