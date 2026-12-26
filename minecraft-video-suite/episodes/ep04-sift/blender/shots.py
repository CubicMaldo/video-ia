"""Planos de «La primera regla de The Sift». Construir y revisar: python tools/mc_shots.py episodes/ep04-sift construir | lamina | borrador | lamina-final

Las piezas comunes están en comun.py y cada secuencia en su archivo. SOLO=6,8 en el entorno construye nada más esos planos (para probar una secuencia)."""
import importlib
import os
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import *

SECUENCIAS = {"inicio": (1, 21, 23, 3, 4), "charco": (5, 6), "refugio": (8, 9, 19), "amistad": (10, 20, 22), "cueva": (13,), "final": (16, 18)}
SIFT = dict(motas=((("sift_note",), S.NOTAS, 7, 1.2), (K.BRILLO, (255, 232, 190), 6)))
REFUGIO = dict(fuentes=((.008, .715),), aire=.06, volumen=(.012, (.45, .62, 1)), lamparas=1.1, ambiente=((.5, .45, 1), .55),
               luces=(dict(az=70, el=20, w=60, color=(.45, .66, 1), tam=.8), dict(az=-115, el=30, w=40, color=(1, .62, .3), solo=True)))
K.activa({1: "pradera", 21: "ritual", 23: "ritual", 3: "pradera", 4: "pradera", 5: "pradera", 6: "pradera", 8: "interior", 9: "interior", 19: "interior", 10: "pradera",
          20: "pradera", 22: "pradera", 13: "cueva", 16: "pradera", 18: "interior"},
         {**dict.fromkeys((1, 3, 4, 5, 6, 10, 20, 22, 16), SIFT), 8: REFUGIO, 19: REFUGIO, 18: dict(fuentes=((.42, .33),), aire=0)})
solo = {int(n) for n in os.environ.get("SOLO", "").split(",") if n} or set(PLANOS)
begin(PLANOS)
S.mareas(MAREA, SHOTS, LUZ)
for modulo, planos in SECUENCIAS.items():
    for n in planos:
        if n in solo:
            getattr(importlib.import_module(modulo), f"c{n:02d}")()
for n in (1, 3, 4, 5, 6, 10, 8, 20):
    if n in solo:
        K.ichor(n)
finish(__file__)
