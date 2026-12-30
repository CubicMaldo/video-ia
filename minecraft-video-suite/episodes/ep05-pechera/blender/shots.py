"""Planos de «La segunda regla del Sift». Construir y revisar: python tools/mc_shots.py episodes/ep05-pechera construir | boceto | lamina | borrador | lamina-final

comun.py tiene lo compartido y cada secuencia va en su archivo, que se anima en su propia sesión.
SOLO=1,2 en el entorno construye nada más esos planos. Úsalo solo con `construir`: los demás quedan vacíos."""
import importlib
import os
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import *

SECUENCIAS = {"charco": (1, 8, 9), "bosque": (3, 4, 10), "guarida": (5, 6, 7), "casa": (2, 11, 12)}
assert sorted(n for planos in SECUENCIAS.values() for n in planos) == sorted(PLANOS), "cada plano de PLANOS va en una sola secuencia de SECUENCIAS"
solo = {int(n) for n in os.environ.get("SOLO", "").split(",") if n} or set(PLANOS)

K.activa(LOOK, AJUSTES)
begin(PLANOS)
S.mareas(MAREA, SHOTS, LUZ)
for modulo, planos in SECUENCIAS.items():
    for n in planos:
        if n in solo:
            getattr(importlib.import_module(modulo), f"c{n:02d}")()
for n in (1, 3, 5, 8):
    if n in solo:
        K.ichor(n)
for o in bpy.data.objects:
    if o.name.split(".")[-1] in ("RightClaw", "LeftClaw", "tail", "tail_tip", "antennae") or ".sensor" in o.name or ".caidas_" in o.name:
        o["abierta_ok"] = "lámina plana en el modelo del juego"
if vidrio := bpy.data.materials.get("m_mundo_the_sift_block_ichor_glass"):
    vidrio.use_transparent_shadow = False
for m in bpy.data.materials:
    if m.name.startswith("m_mundo_") and "soulshale" in m.name:
        sombra_del_juego(m)
finish(__file__)
