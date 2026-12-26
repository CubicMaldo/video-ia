"""Planos de EPISODIO. Construir y revisar: python tools/mc_shots.py episodes/EPISODIO construir | lamina | borrador | lamina-final

comun.py tiene lo compartido y cada secuencia va en su archivo, que se anima en su propia sesión.
SOLO=1,2 en el entorno construye nada más esos planos. Úsalo solo con `construir`: los demás quedan vacíos."""
import importlib
import os
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import *

SECUENCIAS = {"inicio": (1,), "final": (2,)}
assert sorted(n for planos in SECUENCIAS.values() for n in planos) == sorted(PLANOS), "cada plano de PLANOS va en una sola secuencia de SECUENCIAS"
solo = {int(n) for n in os.environ.get("SOLO", "").split(",") if n} or set(PLANOS)

K.activa(LOOK)
begin(PLANOS, exterior=(1, 96), lugares=((mc_sets.meadow, "PRADERA", (1, 96)),))
for modulo, planos in SECUENCIAS.items():
    for n in planos:
        if n in solo:
            getattr(importlib.import_module(modulo), f"c{n:02d}")()
finish(__file__)
