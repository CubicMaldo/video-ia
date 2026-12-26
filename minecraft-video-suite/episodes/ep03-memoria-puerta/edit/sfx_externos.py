"""Sonidos externos del episodio. Uso: python sfx_externos.py -> sfx-externos.json"""
import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools"))
from mc_sfx import External

m = External(__file__, frames=276)
cue = m.cue

STAFF = "whooshes/whoosh/swinging-staff-whoosh-low-"

# toma 1 · peso para el portazo
cue(20, "impacts/hits/door-wood-impact-hit-kick-open-sudden-ex", -12, 0, pre=.02, cut=.35, fade=.12)

# tomas 3 y 4 · el hacha corta el aire al subir; la segunda, más floja
cue(202, STAFF + "03-wav", -12, -.1)
cue(251, STAFF + "05-wav", -15, -.1, .92)

for c in m.cues:
    c["db"] -= 6

m.render()
