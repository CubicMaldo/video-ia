"""Estructuras de un mod que el save registró pero no llegó a generar: junta sus piezas .nbt del .jar en un .npz como los de mc_world.

    python tools/blender/mc_estructura.py <mod.jar> <salida.npz> guardada <carpeta region> <chunk x> <chunk z> <id>     con las posiciones y giros del save
    python tools/blender/mc_estructura.py <mod.jar> <salida.npz> pieza <ruta de la pieza, sin .nbt>                     una sola pieza

En la guarida de los Sculkers, SculkersLairProcessor cambia la soulshale expuesta por manchas de sculk; aquí `manchas` las imita con la misma
separación y radio, no con la misma semilla. `red_wool` (relleno que el mod quita) se guarda como soulshale. Prueba: sin argumentos.
"""
import gzip, sys, zipfile
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mc_world import nbt, nombre, struct, zlib

LADOS = ["north", "east", "south", "west"]
VUELTAS = {"NONE": 0, "CLOCKWISE_90": 1, "CLOCKWISE_180": 2, "COUNTERCLOCKWISE_90": 3}


def gira(p, k):
    x, y, z = p
    return ((x, y, z), (-z, y, x), (-x, y, -z), (z, y, -x))[k]


def gira_estado(n, k):
    """El mismo bloque con sus propiedades de dirección giradas k cuartos de vuelta a la derecha."""
    id, _, pr = n.partition("[")
    if not pr or not k:
        return n
    vuelta = lambda s: LADOS[(LADOS.index(s) + k) % 4] if s in LADOS else s
    q = {}
    for a, b in (x.split("=") for x in pr.rstrip("]").split(",")):
        lado, _, resto = a.partition("_")
        if a == "axis" and k % 2:
            b = {"x": "z", "z": "x"}.get(b, b)
        q[vuelta(lado) + (f"_{resto}" if resto else "")] = vuelta(b)
    return id + "[" + ",".join(f"{a}={b}" for a, b in sorted(q.items())) + "]"


def pieza(z, ruta):
    ns, _, r = ruta.partition(":")
    raw = z.read(f"data/{ns}/structure/{r}.nbt")
    t = nbt(gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw)
    pal = [nombre(p) for p in (t.get("palette") or t["palettes"][0])]
    return {tuple(int(v) for v in q["pos"]): pal[int(q["state"])] for q in t["blocks"]}


def guardada(region, cx, cz, id):
    p = Path(region) / f"r.{cx >> 5}.{cz >> 5}.mca"
    b, i = p.read_bytes(), ((cx & 31) + (cz & 31) * 32) * 4
    o = int.from_bytes(b[i:i + 3], "big") * 4096
    n, c = struct.unpack_from(">IB", b, o)
    raw = b[o + 5:o + 4 + n]
    d = nbt({1: gzip.decompress, 2: zlib.decompress, 3: bytes}[c](raw))
    return [(q["pool_element"]["location"], tuple(int(q[k]) for k in ("PosX", "PosY", "PosZ")), VUELTAS[q["rotation"]]) for q in d["structures"]["starts"][id]["Children"]]


def manchas(g, semilla=5, cada=6, radio=2.9):
    """Lóbulos de sculk sobre la soulshale que da al aire, con un catalizador en el centro de algunos."""
    aire = {p for p, n in g.items() if n == "minecraft:air"}
    da = lambda p: any((p[0] + a, p[1] + b, p[2] + c) in aire for a, b, c in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)))
    piel = sorted(p for p, n in g.items() if n == "the_sift:soulshale" and da(p))
    rnd, centros = np.random.default_rng(semilla), []
    for i in rnd.permutation(len(piel)):
        if all(np.dot(np.subtract(piel[i], c), np.subtract(piel[i], c)) > cada ** 2 for c in centros):
            centros.append(piel[i])
    for p in piel:
        d = min(np.linalg.norm(np.subtract(p, c)) for c in centros)
        if d < radio * rnd.uniform(.55, 1):
            g[p] = "minecraft:sculk"
    for c in centros[::3]:
        g[c] = "minecraft:sculk_catalyst[bloom=false]"
    return g


def arma(z, piezas, sculk=True):
    g = {}
    for ruta, o, k in piezas:
        for p, n in pieza(z, ruta).items():
            if "jigsaw" in n:
                n = "minecraft:air"
            elif "red_wool" in n:
                n = "the_sift:soulshale"
            g[tuple(a + b for a, b in zip(o, gira(p, k)))] = gira_estado(n, k)
    return manchas(g) if sculk else g


def guarda(g, out):
    P = np.array(list(g))
    e, ids = P.min(0), {"minecraft:air": 0}
    A = np.zeros(P.max(0) - e + 1, np.uint16)
    A[tuple((P - e).T)] = [ids.setdefault(n, len(ids)) for n in g.values()]
    np.savez_compressed(out, bloques=A, nombres=np.array(list(ids)), esquina=e)
    print(out, A.shape, "esquina", e.tolist(), len(ids), "estados")


if __name__ == "__main__":
    if len(sys.argv) < 4:
        assert gira_estado("a:b[facing=north,half=top]", 3) == "a:b[facing=west,half=top]"
        assert gira_estado("a:v[east=true,north=false,south=false,west=false]", 1) == "a:v[east=false,north=false,south=true,west=false]"
        assert gira((2, 0, 5), 3) == (5, 0, -2) and gira(gira((2, 0, 5), 1), 3) == (2, 0, 5)
        print("bien")
    else:
        z, out, modo, *a = zipfile.ZipFile(sys.argv[1]), *sys.argv[2:]
        guarda(arma(z, guardada(a[0], int(a[1]), int(a[2]), a[3]) if modo == "guardada" else [(a[0], (0, 0, 0), 0)]), out)
