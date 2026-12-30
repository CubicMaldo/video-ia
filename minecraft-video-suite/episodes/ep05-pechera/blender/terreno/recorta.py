"""Recorta la guarida real de una copia del save (-563 39 1539, dimensión the_sift) y le hace los cambios de la historia.

    python episodes/ep05-pechera/blender/terreno/recorta.py <carpeta region de la copia>"""
import sys
from pathlib import Path

import numpy as np

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[3] / "tools/blender"))
from mc_world import extraer

SALIDA = AQUI / "guarida.npz"
AIRE, ROCA, PULIDA, ICHOR, SCULK = "minecraft:air", "the_sift:soulshale", "the_sift:polished_soulshale", "the_sift:ichor", "minecraft:sculk"
extraer(sys.argv[1], -606, -541, 34, 56, 1531, 1577, SALIDA)
d = np.load(SALIDA)
A, ids, e = d["bloques"].copy(), [str(n) for n in d["nombres"]], d["esquina"]
A[A == ids.index("minecraft:red_wool")] = ids.index(ROCA)


def pon(xs, ys, zs, n):
    A[np.ix_(np.subtract(xs, e[0]), np.subtract(ys, e[1]), np.subtract(zs, e[2]))] = ids.index(n)


def seca(xs, y, zs):
    for x in xs:
        for z in zs:
            if "ichor" in ids[A[x - e[0], y - e[1], z - e[2]]]:
                pon([x], [y], [z], ROCA)


def charco():
    """El de la entrada, de 5 x 5 para que Steve quepa entero."""
    for z in range(1539, 1544):
        pon(range(-565 if z in (1539, 1543) else -566, -561), [38], [z], ICHOR)
        pon(range(-566, -562), [39], [z], AIRE)
    pon(range(-566, -561), range(42, 45), (1536, 1537), AIRE)


def bajada():
    """Escalera de entrada al sur: tres escalones, un descanso y más escalones hasta perderse."""
    for z in range(1560, 1576):
        alto = min(z - 1559, 3) + max(0, z - 1565)
        pon(range(-567, -561), range(39, 39 + alto), [z], PULIDA)
        pon(range(-567, -561), range(39 + alto, min(45 + alto, 56)), [z], AIRE)


def sculk(*centros):
    for x, y, z, r in centros:
        for p in np.ndindex(9, 3, 9):
            q = np.add(p, (x - 4, y - 1, z - 4))
            i = tuple(q - e)
            if np.linalg.norm(q - (x, y, z)) < r and "soulshale" in ids[A[i]] and not any(k in ids[A[i]] for k in ("stairs", "slab", "wall", "growth")):
                A[i] = ids.index(SCULK)


charco()
bajada()
seca(range(-558, -548), 38, range(1540, 1547))
seca(range(-565, -561), 38, range(1552, 1557))
sculk((-565, 38, 1549, 2.6), (-566, 38, 1556, 2.3), (-563, 38, 1545, 1.5), (-567, 41, 1551, 2.2), (-562, 41, 1553, 2.4))
for p in ((-549, 39, 1544), (-551, 39, 1545), (-551, 40, 1546)):
    pon(*([v] for v in p), AIRE)
np.savez_compressed(SALIDA, bloques=A, nombres=np.array(ids), esquina=e)
print(A.shape, e)
