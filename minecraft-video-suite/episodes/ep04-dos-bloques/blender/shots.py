"""Planos de EPISODIO. Construir y revisar: python tools/mc_shots.py episodes/EPISODIO construir | lamina | borrador"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools/blender"))
from mc_moves import *
import mc_sets

PLANOS = {1: (1, 48, 12), 2: (49, 96, 60)}


def c01():
    ch(1, "player").play(walk(1, 9, 12, (0, .62, 0), (0, .08, 0), pitch=0, head=(0, 0, 0), rz=0) + gesto("golpe_nuca", 12), [(1, 12, 2), (12, 24, 6), (24, 49, 2)])
    lanza(1, "egg", 1, 12, (1.0, 4.7, 1.0), (.02, .34, 1.7), 1.6, (31, 17, 0))
    burst(1, (.02, .34, 1.8), 12, 30, .055, .075, .1, 3)
    camera(1, [(1, (0, -4.6, 1.0), (0, 0, 1.5), 35), (48, (0, -4.2, 1.0), (0, 0, 1.5), 35)], "LINEAR")


def c02():
    ch(2, "chicken").play(gesto("gallina_apunta", 49), [(49, 97, 1)])
    dolly(2, 5.4, 1.5, (14.5, 25), (.26, .36), (.7, .84))


begin(PLANOS, exterior=(1, 96), lugares=((mc_sets.meadow, "PRADERA", (1, 96)),))
c01()
c02()
finish(__file__)
