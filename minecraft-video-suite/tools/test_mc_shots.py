import os
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

from mc_shots import PASO, aprovecha, huellas, muestras, saltos, tramos

assert tramos([1, 1, 2, 3, 3, 3], 5) == [(0, 1, False, False), (2, 2, False, False), (3, 4, False, True), (5, 5, True, False)]
assert tramos([1, 2, 3], 5) == [(0, 0, False, False), (1, 1, False, False), (2, 2, False, False)]
assert tramos([1] * 5 + [2], 5) == [(0, 4, False, False), (5, 5, False, False)]
assert PASO == 5 and muestras({2: (8, 12), 1: (1, 7)}) == [(1, 1, 5), (1, 6, 2), (2, 8, 5)]
a, b = (np.random.default_rng(s).integers(0, 255, (160, 90, 3)).astype(np.int16) for s in (1, 2))
casi = a.copy()
casi[:40] = b[:40]
tomas = {1: (1, 8), 2: (9, 16), 3: (17, 24)}
avisos = saltos([a] * 8 + [casi] * 8 + [b] * 4 + [a] * 4, tomas, {1, 2, 3})
assert len(avisos) == 2 and avisos[0].startswith("corte 8-9") and avisos[1].startswith("plano 3: la imagen salta en el cuadro 21"), avisos

with tempfile.TemporaryDirectory() as tmp:
    name = lambda f: Path(tmp, f"a{f:04d}.jpg")
    pinta = lambda f, quien: name(f).write_bytes(quien.encode() + b"\xff\xd9")
    ve = lambda: {int(p.stem[1:]): p.read_bytes()[:-2].decode() for p in Path(tmp).glob("a*.jpg")}
    anotado = []
    for f, h in enumerate("ABCDE", 1):
        pinta(f, h)
    tiene = dict(enumerate("ABCDE", 1))
    faltan = aprovecha(name, tiene, {1: "A", 2: "X", 3: "B", 4: "C", 5: "D"}, anotado.append)
    assert faltan == [2] and ve() == {1: "A", 3: "B", 4: "C", 5: "D"}, "se quedan los que valen, se mueven los desplazados y falta solo el nuevo"
    assert anotado == [{1: "A", 2: "X", 3: "B", 4: "C", 5: "D"}]
    name(3).write_bytes(b"B a medias")
    pinta(2, "X")
    assert aprovecha(name, anotado[0], anotado[0], anotado.append) == [3] and 3 not in ve(), "un cuadro a medio escribir no vale"
    pinta(9, "Z")
    assert aprovecha(name, {}, {9: "Z"}, anotado.append) == [9] and 9 not in ve(), "un cuadro sin apuntar no vale"
    assert aprovecha(name, {1: "A", 2: "X"}, {1: "X", 2: "A"}, anotado.append) == [] and (ve()[1], ve()[2]) == ("X", "A"), "dos cuadros que se intercambian"
assert huellas(Path("no-existe"), {7: [3, 5, 4, "p"]}) == {3: "p:3", 4: "p:4", 5: "p:5"}


def con_solo(orden, solo="1"):
    with tempfile.TemporaryDirectory() as tmp:
        r = subprocess.run([sys.executable, str(Path(__file__).with_name("mc_shots.py")), str(Path(tmp, "no-existe")), orden], capture_output=True, text=True, encoding="utf-8", env={**os.environ, "SOLO": solo})
    return r.returncode == 1 and "SOLO=" in r.stderr


for orden in ("boceto", "lamina", "borrador", "lamina-final", "colab", "edicion", "limpio"):
    assert con_solo(orden), f"{orden} con SOLO dejaría planos vacíos"
assert not con_solo("construir") and not con_solo("borrador", ""), "SOLO vale con construir, y vacío no estorba"
print("bien")
