"""Sonidos externos de ep05-pechera. Uso: python sfx_externos.py -> sfx-externos.json y clips/sfx-externos/"""
import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools"))
from mc_sfx import METAL, PESO as BOOM, SECO, STAFF, External

m = External(__file__, frames=3593, fps=30)
cue, bed = m.cue, m.bed

HIT, SWISH, SALA = "impacts/hits/", "whooshes/swoosh/", .22
GRAVE, GOLPE, PIEDRA, CAMPANA = "impacts/impact_deep.wav", HIT + "soft-cinematic-impact", HIT + "impact-stone-wav", HIT + "metal-impact_39918cd2.mp3"
BRISA, HUECO, GOTAS = "whooshes/whoosh/floating-whoosh-slow-wav", "minecraft/ambience/temple-cave-myts-storm", "minecraft/ambience/ambience-int-water-drip-dropping-cave-gr"
BRILLO = "risers/sweeps/logotone-03-sparkle-and-sweep"

# fondos: callan a propósito del yunque a la carrera (1775 a 2013), en el charco hasta la cura (2050 a 2281) y al cortarse el ronquido (3280 a 3349)
bed(267, 1031, BRISA, -26, .1, .8, 1.5, .05)
bed(1031, 1427, HUECO, -24, 0, 1, .1, .1)
bed(1031, 1427, GOTAS, -25, .2, 1, .3, .1)
bed(1427, 1775, GOTAS, -25, -.2, 1, .1, .02)
bed(2013, 2050, HUECO, -24, 0, 1, .05, .02)
bed(2281, 2586, GOTAS, -25, .2, 1, 1, .05)
bed(2586, 3050, BRISA, -26, 0, .8, .05, .05)
bed(3050, 3192, BRISA, -28, 0, .65, .1, .05)
bed(3353, 3594, BRISA, -30, 0, .65, 1, .05)
bed(3192, 3280, HUECO, -29, 0, 1.1, .05, .01)

# 1 · gancho
cue(1, HIT + "wet-impact", -9, pre=0)
cue(1, GRAVE, -10, pre=0)
for i, f in enumerate((21, 34, 48, 61)):
    cue(f, SECO, -13 + i, 0, .9, cut=.25)
cue(72, BOOM, -11, 0, .85)
cue(84, GOLPE, -9, 0, .8, cut=1.0, fade=.15)

# 2 y 3 · armadura, jacuzzi y pie
cue(228, METAL, -20, .1, 1.4)
cue(266, "whooshes/backwards-whoosh", -17, pre=.45, cut=.47, fade=.02)
cue(408, SWISH + "swoosh-15-windy", -15, .3)
cue(416, HIT + "wet-impact", -9, .35, .9)
cue(416, GRAVE, -16, .3)
cue(542, SECO, -15, 0, 1.1, cut=.25)
cue(543, SWISH + "fx-swoosh-oil-boiling", -12, 0, 1.1)
cue(550, SWISH + "swoosh-11-wav", -16, 0, 1.15, pre=.25, cut=.6, fade=.3)
cue(558, GRAVE, -13)

# 4 · campamento
cue(790, SWISH + "swoosh-3", -16, .15, .9)
cue(793, HIT + "door-wood-impact-hit-kick-open-sudden-ex", -12, .15, 1.1, cut=.6, fade=.3)
cue(825, "minecraft/chest/wooden-chest-lid-close-wav", -13, -.35, .85)
cue(895, SWISH + "fx-swoosh-light", -19, -.2)
cue(998, SWISH + "swoosh-1", -19, -.2, .9)

# 5 · guarida
cue(1031, GOLPE, -13, 0, .75, SALA, cut=2.4, fade=1.6)
cue(1153, "whooshes/deep-whoosh-3", -12, -.3, 1.2, pre=.35, cut=.6, fade=.15)
cue(1158, GRAVE, -15, -.2)
for f, p in ((1161, 1.15), (1175, 1.25)):
    cue(f, METAL, -13, 0, p, SALA)
    cue(f, SECO, -12, 0, 1, cut=.2)
cue(1198, SWISH + "fx-swoosh-knife-high-pitch", -13, .1, 1, SALA)
for f, n in ((1208, "03"), (1232, "05"), (1243, "04")):
    cue(f, STAFF + n + "-wav", -11, 0)
cue(1209, HIT + "hit-impact-sword-2", -9, -.1, 1, SALA, cut=.7, fade=.4)
cue(1233, HIT + "hit-impact-sword-3", -9, -.1, 1, SALA, cut=.7, fade=.4)
cue(1244, SECO, -5, -.1, .85, cut=.3)
cue(1244, BOOM, -12, 0, .9)
cue(1254, GRAVE, -13, -.1, .85)
cue(1267, "whooshes/whoosh_soft.wav", -13, -.1, .8, SALA)
cue(1272, SWISH + "fx-swoosh-light", -17, 0, 1.2, SALA)
for i, f in enumerate((1284, 1301, 1318, 1335)):
    cue(f, BOOM, -20 + i, .4 - .08 * i, .75, .35)
cue(1354, SWISH + "space-swoosh-brighter", -12, .1, 1.1, SALA, pre=.2, cut=.7, fade=.3)
cue(1358, HIT + "spell-impact", -10, 0, 1, SALA, cut=1.4, fade=.9)
cue(1358, GRAVE, -13)
cue(1412, SWISH + "space-swoosh-brighter", -12, -.1, 1.25, SALA, pre=.2, cut=.6, fade=.3)

# 6 · cofres
cue(1441, HIT + "squish-impact", -17, -.3, 1.2, SALA, cut=.4, fade=.2)
cue(1482, HIT + "squish-impact", -14, .2, .8, SALA, cut=.6, fade=.3)
for f, p in ((1516, 0), (1687, .1)):
    cue(f, PIEDRA, -14, p, .85, SALA)
    cue(f, GRAVE, -15, p)
cue(1535, BRILLO, -17, 0, 1, SALA, pre=.03, cut=2.0, fade=1.2)

# 7 · yunque
cue(1766, SWISH + "swoosh-7-wav", -20, 0, .8, pre=.3, cut=.6, fade=.1)
cue(1775, GRAVE, -12)
cue(1775, CAMPANA, -14, 0, .7, SALA, cut=.6, fade=.4)
cue(1874, STAFF + "06-wav", -11)
cue(1877, CAMPANA, -9, 0, 1, .5, cut=1.6, fade=1.1)
cue(1877, BOOM, -10)
cue(1877, METAL, -12, 0, .8, .4)
cue(1968, "risers/riser/textured-riser-rise-up-swirly", -19, 0, pre=2, cut=2.02, fade=.02)
cue(1972, SWISH + "swoosh-10-wav", -15, 0, 1.2)

# 8 · la caída
cue(2041, SECO, -13, 0, 1.2, SALA, cut=.2)
cue(2050, SWISH + "space-swoosh-brighter", -13, -.1, 1.2, SALA, pre=.25, cut=.45, fade=.1)
cue(2050, HIT + "wet-impact", -15, 0, .8)
cue(2050, BOOM, -13, 0, .9)
cue(2054, HIT + "underwater-deep-impact", -8, 0, .8, cut=1.5, fade=.9)
cue(2385, "whooshes/whoosh/magic-whoosh", -17, 0, 1, SALA, pre=.25)
cue(2408, HIT + "underwater-deep-impact", -14, 0, .75, cut=1.5, fade=.9)
cue(2494, HIT + "wet-impact", -16, 0, .85)
cue(2531, HIT + "wet-impact", -15, .1, 1.1, SALA)
cue(2536, SWISH + "swoosh-10-wav", -17, .1, 1.1, SALA)

# 10 · la torre
cue(2836, SWISH + "swoosh-15-windy", -16, .1, 1.1)
cue(2842, HIT + "oven-mitt-impact", -13, -.1, 1.1, cut=.5, fade=.2)
cue(2922, SWISH + "swoosh-1", -18, .4, 1.1)

# 11 · el golem
cue(3064, GRAVE, -12)
cue(3099, HIT + "wood-impact", -13, 0, 1, cut=.6, fade=.3)
cue(3139, "whooshes/backwards-whoosh", -17, 0, .8, pre=.5, cut=.52, fade=.02)
cue(3140, PIEDRA, -8, 0, .7, SALA)
cue(3140, BOOM, -9, 0, .85)
cue(3155, GRAVE, -12, 0, .8)
cue(3182, "impacts/hits/deep-impact", -15, 0, .9, SALA, cut=.8, fade=.3)

# 12 · el Singer
cue(3403, BOOM, -10, 0, .85, SALA)
cue(3403, SECO, -15, 0, .7, SALA, cut=.25)
cue(3452, GRAVE, -8, 0, .85)
cue(3452, "impacts/explosion-with-debris-wav", -18, 0, 1.1, pre=.02, cut=1.1, fade=.7)
cue(3455, "whooshes/deep-whoosh-1", -12, 0, 1, pre=.12, cut=.5, fade=.2)
cue(3462, BOOM, -8, -.05, .8)
cue(3462, "impacts/hits/deep-impact", -13, -.05, 1, SALA, cut=1.2, fade=.8)
for i, f in enumerate((3484, 3493, 3502)):
    cue(f, BOOM, -15 + i, -.05, .75, SALA)
cue(3530, SWISH + "eerie-atmosphere-swoosh", -15, -.05, 1, pre=1.2, cut=1.2 + (3594 - 3530) / 30, fade=.05)
m.render()
