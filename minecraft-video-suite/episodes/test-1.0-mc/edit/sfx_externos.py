"""Sonidos externos del episodio. Uso: python sfx_externos.py -> sfx-externos.wav"""
import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools"))
from mc_sfx import External

m = External(__file__, frames=960)
cue = m.cue

HIT, SWISH, CELL = "impacts/hits/", "whooshes/swoosh/", .25

# 1-2 · el primer huevo pesa, pero poco: todavía parece un accidente
cue(10, SWISH + "swoosh-1", -20, .2)
cue(12, HIT + "fruit-impact-3", -11)
cue(12, HIT + "hit-impact", -16)
cue(40, SWISH + "fx-swoosh-light", -27, 0, .8)

# 3 · la tensión crece con el dolly zoom y se corta en seco
cue(86, HIT + "soft-cinematic-impact", -15, 0, .9, cut=1.8, fade=.8)
cue(127, "risers/tension/rise5-wav", -11, pre=1.7, cut=1.74, fade=.03)

# 4 · impacto y cámara lenta con el tono abajo
cue(135, SWISH + "swoosh-15-windy", -15)
cue(137, HIT + "wet-impact", -9)
cue(137, "impacts/booms/boom-1-wav_e567288e.mp3", -9)
cue(145, "whooshes/deep-whoosh-1", -19, 0, .55, pre=.33, cut=1.0, fade=.4)
cue(149, HIT + "fruit-impact-3", -19, .15, 1.25)
cue(154, HIT + "fruit-impact-3", -20, -.15, 1.35)
cue(160, HIT + "hit-impact", -11, 0, .6)
cue(160, "impacts/impact_deep.wav", -14)

# 6-7 · caña y tijeras
cue(233, "whooshes/swipe-whoosh", -25, .25)
cue(288, SWISH + "fx-swoosh-knife-high-pitch", -20, -.1)
cue(300, SWISH + "fx-swoosh-knife-high-pitch", -17, -.15, .9)
cue(304, SWISH + "swoosh-3", -21, -.1, 1.2)

# 9 · se le caen los brazos
cue(406, SWISH + "swoosh-2-wav_9d20afa8.mp3", -25, 0, .8, pre=.2, cut=.6)

# 10 · la proa
cue(434, SWISH + "swoosh-11-wav", -15, .3, .8, pre=.5, cut=.8)
cue(437, HIT + "door-wood-impact-hit-kick-open-sudden-ex", -7, -.1)
cue(437, "impacts/impact_deep.wav", -10)
cue(445, "minecraft/chest/wooden-chest-lid-close-wav", -13, -.1, .8)

# 11 · remos sobre tierra
for i, f in enumerate((457, 474, 491)):
    cue(f, "risers/sweeps/straw-broom-sweeping-hard-wav", -15 - i, .2, .72 + .05 * i, pre=.12, cut=.5, fade=.25)

# 12 · se cierra la celda
cue(522, HIT + "door-wood-hits-impacts-small-break-throu", -12, 0, 1, CELL, cut=.8, fade=.3)
cue(540, HIT + "impact-stone-wav", -6, -.4, .8, CELL)
cue(550, HIT + "impact-stone-wav", -5, .4, .74, CELL)
cue(557, HIT + "impact-stone-wav", -4, 0, .6, CELL + .15)
cue(557, "impacts/cinematic/low-metal-hit-3-wav", -11, 0, 1, CELL, cut=2.2, fade=1.2)

# 14 · solo el golpe que rompe la mesa
for f, p in ((629, 1), (661, 1.05), (691, 1.1)):
    cue(f, HIT + "wood-impact", -13, .05, p, CELL)

# 15 · diamante
cue(709, "whooshes/backwards-whoosh", -18, -.2, pre=.4, cut=.44, fade=.03)
cue(711, "risers/sweeps/logotone-03-sparkle-and-sweep", -18, -.25, 1.1, .15, pre=.03, cut=1.2, fade=.8)
cue(727, SWISH + "swoosh-10-wav", -21, .35, 1.2)
cue(734, HIT + "hit-impact", -19, .35, .9, CELL)
cue(742, HIT + "hit-impact", -21, .35, .95, CELL)

# 16 · palmadas
for f, p in ((779, 1.15), (788, 1.22)):
    cue(f, HIT + "fruit-impact-3", -21, .1, p, CELL)

# 17 · la cámara se aleja y aparece la sala
cue(830, "whooshes/deep-whoosh-3", -13, 0, .9, .2, pre=1.35, cut=2.2, fade=.8)
cue(842, HIT + "deep-impact", -12, 0, 1, .3, cut=1.5, fade=.9)

# 18 · el vecino gira la cabeza
cue(897, "minecraft/doors/creaky-wood-door-close", -17, 0, .7, CELL, pre=.35, cut=.6, fade=.2)
cue(901, HIT + "piano-shock-impact", -12, 0, .85, .2, cut=1.6, fade=1.1)

# 19 · la cámara se cierra y la subida corta justo antes del golpe, que cae al reiniciar
cue(930, "whooshes/deep-whoosh-1", -22, 0, .8, pre=.3, cut=.9, fade=.4)
cue(960, "risers/reversed-riser-wav", -13, pre=1.0, cut=1.05, fade=.01)
cue(960, "risers/riser_96a9062b.mp3", -12, 0, .9, pre=1.15, cut=1.2, fade=.01)

m.render()
