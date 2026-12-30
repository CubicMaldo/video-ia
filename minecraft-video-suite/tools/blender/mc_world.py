"""Terreno real de un save de Minecraft (Anvil 1.18 a 26.x), con bloques de mods, en una malla de Blender.

1. Fuera de Blender, recorta una caja del save a un archivo pequeño (coordenadas del juego; trabajar sobre una copia del save):
       python tools/blender/mc_world.py extraer <carpeta region> x0 x1 y0 y1 z0 z1 <salida.npz>
2. En shots.py:  ob = terreno(col, AQUI / "terreno/pradera.npz", origen=(x, y, z))
   El bloque `origen` del juego queda en (0, 0, 0); este = +X, norte = +Y, arriba = +Z.
Modelos y texturas salen de PACKS, en orden: el primero que tenga el archivo gana. Fluidos y portales no tienen modelo: van en mc_sift.py.
Prueba: python tools/blender/mc_world.py
"""
import functools, gzip, json, math, os, struct, sys, zipfile, zlib
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[2]
CLIENTE = Path(os.environ.get("APPDATA", "")) / "PrismLauncher/libraries/com/mojang/minecraft/26.3/minecraft-26.3-client.jar"
PACKS = [RAIZ / "assets/texturepacks/BareSift", RAIZ / "assets/texturepacks/BareBones/overlay_1_21_11", RAIZ / "assets/texturepacks/BareBones", RAIZ / "assets/mods/the_sift", CLIENTE]
AIRE = {"minecraft:air", "minecraft:cave_air", "minecraft:void_air"}


def nbt(b):
    p, U = 0, struct.unpack_from
    fijo = {1: (">b", 1), 2: (">h", 2), 3: (">i", 4), 4: (">q", 8), 5: (">f", 4), 6: (">d", 8)}

    def texto():
        nonlocal p
        n = U(">H", b, p)[0]
        p += 2 + n
        return b[p - n:p].decode("utf-8", "replace")

    def valor(t):
        nonlocal p
        if t in fijo:
            f, n = fijo[t]
            p += n
            return U(f, b, p - n)[0]
        if t == 8:
            return texto()
        if t == 9:
            et, n = U(">bi", b, p)
            p += 5
            return [valor(et) for _ in range(n)]
        if t == 10:
            d = {}
            while True:
                et = b[p]
                p += 1
                if not et:
                    return d
                k = texto()
                d[k] = valor(et)
        n, w, dt = U(">i", b, p)[0], {7: 1, 11: 4, 12: 8}[t], {7: ">i1", 11: ">i4", 12: ">i8"}[t]
        p += 4 + n * w
        return np.frombuffer(b, dt, n, p - n * w)
    t, p = b[0], 1
    texto()
    return valor(t)


def nombre(q):
    if isinstance(q, dict) and len(q) == 1 and "" in q:
        q = q[""]
    if isinstance(q, str):
        return q
    pr = q.get("properties") or q.get("Properties") or {}
    return (q.get("id") or q.get("Name")) + ("[" + ",".join(f"{a}={b}" for a, b in sorted(pr.items())) + "]" if pr else "")


def secciones(region, cx, cz):
    p = Path(region) / f"r.{cx >> 5}.{cz >> 5}.mca"
    if not p.exists():
        return []
    with open(p, "rb") as f:
        f.seek(((cx & 31) + (cz & 31) * 32) * 4)
        o = int.from_bytes(f.read(3), "big") * 4096
        if not o:
            return []
        f.seek(o)
        n, c = struct.unpack(">IB", f.read(5))
        raw = f.read(n - 1)
    return nbt({1: gzip.decompress, 2: zlib.decompress, 3: bytes}[c](raw)).get("sections", [])


def extraer(region, x0, x1, y0, y1, z0, z1, out):
    A, names = np.zeros((x1 - x0, y1 - y0, z1 - z0), np.uint16), {"minecraft:air": 0}
    for cx in range(x0 >> 4, ((x1 - 1) >> 4) + 1):
        for cz in range(z0 >> 4, ((z1 - 1) >> 4) + 1):
            for s in secciones(region, cx, cz):
                Y, bs = s["Y"] * 16, s.get("block_states")
                if not bs or Y + 16 <= y0 or Y >= y1:
                    continue
                ids = np.array([names.setdefault(nombre(q), len(names)) for q in bs["palette"]], np.uint16)
                if len(ids) == 1:
                    v = np.full(4096, ids[0])
                else:
                    b = max(4, (len(ids) - 1).bit_length())
                    L = np.asarray(bs["data"]).astype("<i8").view("<u8")
                    v = ids[((L[:, None] >> (np.arange(64 // b, dtype=np.uint64) * np.uint64(b))) & np.uint64((1 << b) - 1)).astype(np.int64).ravel()[:4096]]
                v = v.reshape(16, 16, 16).transpose(2, 0, 1)
                lim = [(max(a, c), min(a + 16, d), c, a) for a, c, d in ((cx * 16, x0, x1), (Y, y0, y1), (cz * 16, z0, z1))]
                A[tuple(slice(a - c, b - c) for a, b, c, _ in lim)] = v[tuple(slice(a - o, b - o) for a, b, _, o in lim)]
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(out, bloques=A, nombres=np.array(list(names)), esquina=(x0, y0, z0))
    return A, list(names)


@functools.lru_cache(None)
def _zip(p):
    return zipfile.ZipFile(p)


@functools.lru_cache(None)
def _archivos(p):
    """Rutas dentro de assets/ de un paquete en carpeta, en minúsculas como las compara Windows; None si no es una carpeta. Preguntar archivo por archivo tarda segundos."""
    return {os.path.relpath(os.path.join(d, f), p / "assets").replace("\\", "/").lower() for d, _, fs in os.walk(p / "assets") for f in fs} if p.is_dir() else None


@functools.lru_cache(None)
def lee(rel):
    """Bytes de assets/<rel> en el primer paquete que lo tenga."""
    for p in PACKS:
        if (hay := _archivos(p)) is not None:
            if rel.lower() in hay:
                return (p / "assets" / rel).read_bytes()
        elif p.exists():
            try:
                return _zip(p).read("assets/" + rel)
            except KeyError:
                pass


def ruta(id, tipo, ext):
    ns, _, n = id.rpartition(":")
    return f"{ns or 'minecraft'}/{tipo}/{n}.{ext}"


@functools.lru_cache(None)
def modelo(id):
    """(elementos, texturas) con la herencia resuelta."""
    d = json.loads(lee(ruta(id, "models", "json")) or "{}")
    el, tx = modelo(d["parent"]) if "parent" in d and "builtin" not in d["parent"] else ([], {})
    return d.get("elements", el), {**tx, **{k: v["sprite"] if isinstance(v, dict) else v for k, v in d.get("textures", {}).items()}}


EJES = {"x": 0, "y": 1, "z": 2}
CARAS = {"down": (0, -1, 0), "up": (0, 1, 0), "north": (0, 0, -1), "south": (0, 0, 1), "west": (-1, 0, 0), "east": (1, 0, 0)}
ESQ = {  # esquinas vistas de frente: arriba-izquierda, abajo-izquierda, abajo-derecha, arriba-derecha
    "down": "xYZ xyz Xyz XyZ".replace("xYZ", "xyZ"), "up": "xYz xYZ XYZ XYz", "north": "XYz Xyz xyz xYz",
    "south": "xYZ xyZ XyZ XYZ", "west": "xYz xyz xyZ xYZ", "east": "XYZ XyZ Xyz XYz"}


def gira(p, eje, grados, c=.5):
    a, i = math.radians(grados), EJES[eje]
    j, k = (i + 1) % 3, (i + 2) % 3
    q = p.copy()
    q[..., j] = (p[..., j] - c) * math.cos(a) - (p[..., k] - c) * math.sin(a) + c
    q[..., k] = (p[..., j] - c) * math.sin(a) + (p[..., k] - c) * math.cos(a) + c
    return q


PLANA = {(0, -1, 0): lambda x, y, z: (x, 1 - z), (0, 1, 0): lambda x, y, z: (x, z), (0, 0, -1): lambda x, y, z: (1 - x, 1 - y),
         (0, 0, 1): lambda x, y, z: (x, 1 - y), (-1, 0, 0): lambda x, y, z: (z, 1 - y), (1, 0, 0): lambda x, y, z: (1 - z, 1 - y)}


def caras(ref):
    """Caras de un modelo aplicado: [(4 puntos, 4 uv, textura, dirección que la tapa o None, tinte)]."""
    out, (el, tx) = [], modelo(ref["model"])
    for e in el:
        a, b = np.array(e["from"]) / 16, np.array(e["to"]) / 16
        for lado, f in e["faces"].items():
            P = np.array([[(b if ch.isupper() else a)["xyz".index(ch.lower())] for ch in v] for v in ESQ[lado].split()])
            r = e.get("rotation")
            if r:
                o = np.array(r["origin"]) / 16
                giros = [(r["axis"], r["angle"])] if "axis" in r else [(k, r[k]) for k in "xyz" if r.get(k)]
                for eje, g in giros:
                    P = gira(P - o + .5, eje, g) - .5 + o
                    if r.get("rescale"):
                        for m in range(3):
                            if m != EJES[eje]:
                                P[:, m] = (P[:, m] - o[m]) / max(math.cos(math.radians(g)), .7) + o[m]
            x, y, z, X, Y, Z = *(a * 16), *(b * 16)
            u = f.get("uv") or {"down": (x, 16 - Z, X, 16 - z), "up": (x, z, X, Z), "north": (16 - X, 16 - Y, 16 - x, 16 - y), "south": (x, 16 - Y, X, 16 - y), "west": (z, 16 - Y, Z, 16 - y), "east": (16 - Z, 16 - Y, 16 - z, 16 - y)}[lado]
            uv = [(u[0], u[1]), (u[0], u[3]), (u[2], u[3]), (u[2], u[1])]
            k = f.get("rotation", 0) // 90
            uv = uv[k:] + uv[:k]
            d, mira, P0 = np.array(CARAS[f["cullface"]] if f.get("cullface") in CARAS else (0, 0, 0), float), np.array(CARAS[lado], float), P
            for eje, g in (("x", -ref.get("x", 0)), ("y", -ref.get("y", 0))):
                if g:
                    P, d, mira = gira(P, eje, g), gira(d, eje, g, 0), gira(mira, eje, g, 0)
            if ref.get("uvlock") and not r and np.allclose(uv, [[16 * v for v in PLANA[CARAS[lado]](*q)] for q in P0]):
                uv = [tuple(16 * v for v in PLANA[tuple(int(round(v)) for v in mira)](*q)) for q in P]
            t = f["texture"]
            while t.startswith("#"):
                t = tx.get(t[1:], "minecraft:block/stone")
            out.append((P, [(s / 16, 1 - v / 16) for s, v in uv], t, tuple(int(round(v)) for v in d) if d.any() else None, "tintindex" in f))
    return out


DEFECTO = dict(axis="y", facing="north", half="bottom lower", shape="straight", type="bottom", up="true", flower_amount="1", candles="1", layers="1",
               north="false none", south="false none", east="false none", west="false none")


def cumple(cond, pr):
    if "OR" in cond:
        return any(cumple(c, pr) for c in cond["OR"])
    if "AND" in cond:
        return all(cumple(c, pr) for c in cond["AND"])
    return all(set(pr.get(k, DEFECTO.get(k, "false")).split()) & set(str(v).lower().split("|")) for k, v in cond.items())


@functools.lru_cache(None)
def estado(nombre):
    """Grupos de alternativas de un estado de bloque: [[(peso, caras), ...], ...]; cada grupo pone una. El juego guarda sin propiedades el estado por defecto."""
    id, _, pr = nombre.partition("[")
    pr = dict(x.split("=") for x in pr.rstrip("]").split(",")) if pr else {}
    d = json.loads(lee(ruta(id, "blockstates", "json")) or "{}")
    lista = lambda v: [(r.get("weight", 1), caras(r)) for r in (v if isinstance(v, list) else [v])]
    if "multipart" in d:
        return [lista(p["apply"]) for p in d["multipart"] if "when" not in p or cumple(p["when"], pr)]
    for k, v in d.get("variants", {}).items():
        if all(b in pr.get(a, DEFECTO.get(a, "false")).split() for a, b in (x.split("=") for x in k.split(",") if "=" in x)):
            return [lista(v)]
    return []


@functools.lru_cache(None)
def opaca(t):
    import io
    from PIL import Image
    return np.asarray(Image.open(io.BytesIO(lee(ruta(t, "textures", "png")))).convert("RGBA"))[..., 3].min() > 250


def azar(x, y, z, k=0):
    h = (x.astype(np.int64) * 3129871) ^ (z.astype(np.int64) * 116129781) ^ (y.astype(np.int64) + k * 7919)
    h = h * h * 42317861 + h * 11
    return ((h >> 16) & 0xFFFF) / 65536


def malla(npz, origen, caja=None, sin=(), solo=(), quita=None, desplaza=("bush", "short_grass", "fern", "sprouts", "roots"), alfa=None):
    """Arreglos (vértices, uv, índice de textura, texturas) de los bloques de `caja` (x0, x1, y0, y1, z0, z1 del juego)."""
    A, names, (ex, ey, ez) = npz["bloques"], [str(n) for n in npz["nombres"]], npz["esquina"]
    if caja:
        x0, x1, y0, y1, z0, z1 = caja
        A = A[x0 - ex:x1 - ex, y0 - ey:y1 - ey, z0 - ez:z1 - ez]
        ex, ey, ez = x0, y0, z0
    alfa = alfa or opaca
    lleno = np.zeros(len(names), bool)
    cuenta = np.bincount(A.ravel(), minlength=len(names))
    usados = np.flatnonzero(cuenta)
    for i in usados:
        if names[i].split("[")[0] not in AIRE:
            g = estado(names[i])
            lleno[i] = bool(g) and any(len({c[3] for c in cs if c[3] and np.ptp(c[0], axis=0).sum() > 1.99 and alfa(c[2])}) == 6 for cs in [g[0][0][1]])
    S = np.pad(lleno[A], 1, constant_values=False)
    S[:, 0] = True
    rodeado = S[:-2, 1:-1, 1:-1] & S[2:, 1:-1, 1:-1] & S[1:-1, :-2, 1:-1] & S[1:-1, 2:, 1:-1] & S[1:-1, 1:-1, :-2] & S[1:-1, 1:-1, 2:]
    ancho, S = np.array([S.shape[1] * S.shape[2], S.shape[2], 1]), S.ravel()
    sale = np.array([k > 0 and n.split("[")[0] not in AIRE and not any(s in n for s in sin) and (not solo or any(s in n for s in solo)) for n, k in zip(names, cuenta)])
    tapable = np.array([bool(v) and all(c[3] is not None for g in estado(n) for _, cs in g for c in cs) for n, v in zip(names, sale)])
    donde = np.flatnonzero(sale[A] & ~(tapable[A] & rodeado))
    orden = A.ravel()[donde]
    donde = donde[np.argsort(orden, kind="stable")]
    fin = np.concatenate([[0], np.cumsum(np.bincount(orden, minlength=len(names)))])
    V, U, T, texs = [], [], [], {}
    for i in usados:
        n = names[i]
        if not sale[i]:
            continue
        pos = np.stack(np.unravel_index(donde[fin[i]:fin[i + 1]], A.shape), 1)
        if quita:
            pos = pos[~quita(pos + (ex, ey, ez))]
        for k, grupo in enumerate(estado(n)):
            pesos = np.cumsum([w for w, _ in grupo], dtype=float)
            sorteo = np.searchsorted(pesos / pesos[-1], azar(*(pos + (ex, ey, ez)).T, k), side="right")
            for v, (_, cs) in enumerate(grupo):
                q = pos[sorteo == v]
                if not len(q):
                    continue
                en_S, vistas = (q + 1) @ ancho, {None: q}
                for P, uv, t, d, tinte in cs:
                    if d not in vistas:
                        libre = ~S[en_S + np.dot(d, ancho)]
                        vistas[d] = q[libre if lleno[i] else libre & (A[tuple(np.clip(q + d, 0, np.array(A.shape) - 1).T)] != i)]
                    m = vistas[d]
                    if not len(m):
                        continue
                    w = m[:, None, :] + P[None] + (ex, ey, ez) - np.array(origen)
                    if any(s in n for s in desplaza):
                        g = m + (ex, 0, ez)
                        w = w + np.stack([azar(g[:, 0], g[:, 1] * 0, g[:, 2], 5) * .4 - .2, np.zeros(len(m)), azar(g[:, 0], g[:, 1] * 0, g[:, 2], 9) * .4 - .2], 1)[:, None]
                    V.append(np.stack([w[..., 0], -w[..., 2], w[..., 1]], -1))
                    U.append(np.broadcast_to(np.array(uv), (len(m), 4, 2)))
                    T.append(np.full(len(m), texs.setdefault((t, tinte), len(texs))))
    if not V:
        return np.zeros((0, 4, 3)), np.zeros((0, 4, 2)), np.zeros(0, int), []
    return np.concatenate(V), np.concatenate(U), np.concatenate(T), list(texs)


def textura(t, tinte=None):
    """Imagen de Blender con el primer cuadro de la textura; tinte en RGB 0-255."""
    import bpy, tempfile
    import mc_lib as L
    n = "mundo_" + t.replace(":", "_").replace("/", "_") + ("_%02x%02x%02x" % tinte if tinte else "")
    if n in bpy.data.images:
        return bpy.data.images[n]
    f = Path(tempfile.gettempdir()) / (n + ".png")
    f.write_bytes(lee(ruta(t, "textures", "png")))
    a = L.pixels(str(f))
    bpy.data.images.remove(bpy.data.images.load(str(f), check_existing=True))
    a = a[:a.shape[1]]
    return L.save_img(n, L.tint(a, tinte) if tinte else a)


def terreno(col, npz, origen, caja=None, sin=(), solo=(), quita=None, nombre="terreno", tintes={}, material=None):
    """Malla con todos los bloques; los que contengan un texto de `sin` no salen y, con `solo`, salen nada más esos. tintes: {textura: (r, g, b)}.
    quita(posiciones del juego, N x 3) devuelve cuáles bloques se omiten.
    material(textura, imagen, tiene_huecos) devuelve el material; por defecto, el mate de la librería."""
    import bpy
    import mc_lib as L
    d = npz if isinstance(npz, dict) else np.load(npz)

    def sin_huecos(t):
        im = textura(t)
        a = np.empty(len(im.pixels), np.float32)
        im.pixels.foreach_get(a)
        return a[3::4].min() > .98
    V, U, T, texs = malla(d, origen, caja, sin, solo, quita, alfa=functools.lru_cache(None)(sin_huecos))
    n = len(V)
    me = bpy.data.meshes.new(nombre)
    me.vertices.add(n * 4)
    me.vertices.foreach_set("co", V.astype(np.float32).ravel())
    me.loops.add(n * 4)
    me.loops.foreach_set("vertex_index", np.arange(n * 4, dtype=np.int32))
    me.polygons.add(n)
    me.polygons.foreach_set("loop_start", np.arange(0, n * 4, 4, dtype=np.int32))
    me.polygons.foreach_set("material_index", T.astype(np.int32))
    me.uv_layers.new(name="UVMap").data.foreach_set("uv", U.astype(np.float32).ravel())
    for t, tinte in texs:
        im = textura(t, tintes.get(t) if tinte or t in tintes else None)
        hueco = not sin_huecos(t)
        me.materials.append(material(t, im, hueco) if material else L.material("m_" + im.name, im, alpha=hueco))
    me.update(calc_edges=True)
    ob = bpy.data.objects.new(nombre, me)
    col.objects.link(ob)
    print("I|", nombre, n, "caras,", len(texs), "texturas")
    return ob


def _celdas(celdas):
    """Los datos que pide `malla`, con aire alrededor: en el borde de la caja, un bloque se tomaría a sí mismo por vecino y perdería esa cara."""
    P = np.array(list(celdas))
    e = P.min(0) - 1
    A = np.zeros(P.max(0) - e + 2, np.uint16)
    A[tuple((P - e).T)] = range(1, len(P) + 1)
    return dict(bloques=A, nombres=np.array(["minecraft:air", *celdas.values()]), esquina=e)


def bloques(col, celdas, nombre):
    """Utilería (cama, cofre, mesa…) con el modelo del juego y todas sus caras: celdas = {(este, arriba, sur): "minecraft:yellow_bed[facing=north,part=foot]"}.
    No copiar la malla de otro escenario: allí faltan las caras que tapaba el bloque vecino. Contra una pared, separar el objeto .005 para que no compartan plano."""
    return terreno(col, _celdas(celdas), (0, 0, 0), nombre=nombre)


if __name__ == "__main__":
    if sys.argv[1:2] == ["extraer"]:
        A, n = extraer(sys.argv[2], *map(int, sys.argv[3:9]), sys.argv[9])
        print(A.shape, len(n), "estados,", round(Path(sys.argv[9]).stat().st_size / 1e6, 1), "MB")
    else:
        A = np.zeros((3, 3, 3), np.uint16)
        A[1, 1, 1] = 1
        A[2, 1, 1] = 1
        V, U, T, t = malla(dict(bloques=A, nombres=np.array(["minecraft:air", "minecraft:stone"]), esquina=(0, 0, 0)), (0, 0, 0))
        N = np.cross(V[:, 1] - V[:, 0], V[:, 2] - V[:, 1])
        fuera = (N * (V.mean(1) - np.array([2, -1.5, 1.5]))).sum(1)
        assert len(V) == 10, f"dos bloques juntos tienen 10 caras a la vista, no {len(V)}"
        assert (fuera > 0).all(), "hay caras hacia dentro"
        cama = {(0, 0, -1): "minecraft:yellow_bed[facing=north,part=head]", (0, 0, 0): "minecraft:yellow_bed[facing=north,part=foot]"}
        V = malla(_celdas(cama), (0, 0, 0))[0]
        assert len(V) == 30, f"la cama completa tiene 30 caras, no {len(V)}"
        for giro in ({}, dict(y=90), dict(y=180), dict(x=180, y=270)):
            for P, uv, *_ in caras(dict(model="minecraft:block/oak_stairs", uvlock=True, **giro)):
                if np.ptp(P[:, 1]) < .01:
                    assert np.allclose([u for u, _ in uv], P[:, 0]), f"escalera girada {giro}: la textura de arriba debe seguir al mundo, no al bloque"
        print("bien")
