"""Sonidos externos del episodio. Uso: python sfx_externos.py -> sfx-externos.wav"""
import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools"))
from mc_sfx import External

m = External(__file__, frames=779)
cue = m.cue

HIT, STAFF = "impacts/hits/", "whooshes/whoosh/swinging-staff-whoosh-low-"
PESO, HIERRO = "impacts/booms/boom-1-wav_e567288e.mp3", HIT + "metal-impact_13bad73f.mp3"

# 1 · el puñetazo entra en la primera muestra
cue(1, HIT + "punch-impact-sound-wav", -3, .1, pre=0, cut=.2, fade=.08)
cue(1, HIT + "hit-impact_7f3dc6f7.mp3", -6, .1, pre=0, cut=.25)
cue(1, PESO, -9, 0, pre=0, cut=.25)
cue(24, HIT + "hit-impact_7f3dc6f7.mp3", -18, .5, .7)

# 3-8 · la tensión crece y se corta en seco cuando Steve ya está aburrido arriba
cue(109, PESO, -15, pre=0)
cue(121, PESO, -12, pre=0)
cue(205, "whooshes/swoosh/fx-swoosh-light", -24, -.3)
cue(233, "whooshes/swoosh/fx-swoosh-light", -24, -.3, 1.1)
cue(375, "risers/tension/tension-build-aiff", -17, pre=4.4, cut=4.44, fade=.02)

# 9 · contra la tierra
cue(438, STAFF + "03-wav", -16, -.1)
cue(439, PESO, -8, 0, .9, pre=0)
cue(439, HIERRO, -13, .1, .7, pre=0)

# 16 · el Golem cae sobre su bloque
cue(697, PESO, -4, -.1, .8, pre=0)
cue(697, HIERRO, -9, -.15, .6, pre=0)

# 18 · llega con peso, sin cola; el aire del vuelo llega al corte, entre 773 y 779, y empalma con el cuadro 1
cue(761, STAFF + "05-wav", -14, -.1)
cue(762, HIT + "hit-impact_7f3dc6f7.mp3", -4, .1, .75, pre=0, cut=.3, fade=.1)
cue(762, PESO, -3, 0, .9, pre=0, cut=.32, fade=.1)
cue(762, HIERRO, -8, .1, .75, pre=0)
cue(771, "whooshes/swoosh/swoosh-11-wav", -13, .1, pre=.25)
cue(775, "risers/reversed-riser-wav", -17, .1, pre=.5)

m.render()
