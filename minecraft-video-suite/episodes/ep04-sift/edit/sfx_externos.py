"""Sonidos externos de ep04-sift. Uso: python sfx_externos.py -> sfx-externos.json y clips/sfx-externos/"""
import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools"))
from mc_sfx import External

m = External(__file__, frames=3135, fps=30)
cue, bed = m.cue, m.bed

HIT, SWISH, SALA = "impacts/hits/", "whooshes/swoosh/", .2
BOOM, GRAVE = "impacts/booms/boom-1-wav_e567288e.mp3", "impacts/impact_deep.wav"
GOLPE, PIEDRA = HIT + "soft-cinematic-impact", HIT + "impact-stone-wav"
BRISA, HUECO, GOTAS = "whooshes/whoosh/floating-whoosh-slow-wav", "minecraft/ambience/temple-cave-myts-storm", "minecraft/ambience/ambience-int-water-drip-dropping-cave-gr"

# fondos: se cortan a propósito en «Qué silencio» (1603) y en el trago (2591)
bed(620, 1221, BRISA, -26, .1, .8, 3, .1)
bed(1221, 1603, HUECO, -27, 0, 1, .1, .25)
bed(1691, 2171, BRISA, -26, -.1, .8, .1, .1)
bed(2171, 2591, HUECO, -21, 0, 1, .3, .02)
bed(2171, 2591, GOTAS, -24, .2, 1, .3, .02)
bed(2650, 2761, GOTAS, -27, .2, 1, .5, .05)
bed(2761, 3031, BRISA, -26, 0, .8, .1, .05)
bed(3031, 3136, HUECO, -29, 0, 1.1, .05, .01)

# 21 · Singer y los ocho rayos
cue(146, SWISH + "fx-swoosh-light", -23)
cue(219, HIT + "deep-impact", -13, .1, 1, SALA, cut=1.2, fade=.8)
cue(334, BOOM, -8, .1)
cue(334, GOLPE, -13, .1, 1, SALA, cut=1.5, fade=1)
for i, f in enumerate((358, 371, 383, 393, 402, 410, 417, 425)):
    cue(f, BOOM, -19 + i, round(-.6 + 1.2 * i / 7, 2), .8 + .06 * i)
cue(451, "risers/riser_96a9062b.mp3", -25, pre=1.7, cut=1.72, fade=.02)
cue(451, GOLPE, -8, 0, .85, SALA, cut=2.4, fade=1.6)

# 23 · del portal al Sift, corte en seco
cue(528, "whooshes/backwards-whoosh", -14, pre=.5, cut=.53, fade=.02)

# 6 · el salto sobre el charco
cue(935, SWISH + "swoosh-11-wav", -17, .1, 1, pre=.3, cut=.7, fade=.3)
cue(944, GRAVE, -13, -.1)

# 8 · la piedra que tapa la entrada
cue(1248, PIEDRA, -17, 0, .8, SALA)
cue(1271, PIEDRA, -15, 0, .7, SALA)
cue(1271, GRAVE, -14)
cue(1274, HIT + "oven-mitt-impact", -11)
cue(1284, HIT + "oven-mitt-impact", -16, 0, 1.1)

# 9 · el empujón
cue(1394, "whooshes/whoosh/big-punch-with-whoosh", -12, 0, 1.1, pre=.15, cut=.5, fade=.2)
cue(1409, BOOM, -13, -.2, 1.2)

# 19 · fuera por el hueco y la piedra otra vez
cue(1475, PIEDRA, -18, 0, .9, SALA)
cue(1509, SWISH + "swoosh-11-wav", -14, 0, 1.15, pre=.2, cut=.6, fade=.3)
cue(1521, PIEDRA, -15, 0, .7, SALA)
cue(1521, GRAVE, -14)

# 10 · la mordida y el suelo
cue(1796, HIT + "squish-impact", -10, cut=.4, fade=.2)
cue(1804, SWISH + "swoosh-15-windy", -17, .1, .9)
cue(1809, BOOM, -7, .1)
cue(1809, GRAVE, -12, .1)

# 13 · pisadas, rugido, trago y eructo
for f, d in ((2231, -14), (2247, -10), (2263, -5)):
    cue(f, BOOM, d, .4, .75, .4)
for i, f in enumerate((2281, 2299, 2317, 2335, 2353)):
    cue(f, BOOM, -13 + i, round(.5 - .06 * i, 2), .8, .3)
cue(2361, "risers/riser/textured-riser-rise-up-swirly", -21, .2, pre=2, cut=2.02, fade=.02)
cue(2363, HIT + "deep-impact", -9, .3, 1, SALA, cut=1.4, fade=.9)
cue(2368, "whooshes/deep-whoosh-3", -17, .2, 1, pre=.3, cut=1.1, fade=.5)
cue(2397, SWISH + "fx-swoosh-knife-high-pitch", -21, -.4)
cue(2558, HIT + "metal-impact_39918cd2.mp3", -14, 0, 1.2, SALA, cut=.8, fade=.5)
cue(2583, BOOM, -11, .1, .8, SALA)
cue(2590, "whooshes/deep-whoosh-1", -13, .1, 1, pre=.3, cut=.33, fade=.02)
cue(2591, GOLPE, -6, .1, .8, cut=.9, fade=.6)
cue(2591, HIT + "squish-impact", -10, .1, .7, cut=.5, fade=.25)
cue(2618, "minecraft/misc/gulp-boaay", -7, .1, .6, SALA)
cue(2718, GRAVE, -10, .1, .7)
cue(2718, "minecraft/zombie/burp-monster-zombie-groan-moan", -9, .1, .75, .25, pre=.1, cut=1, fade=.5)

# 16 · los dos cruzan
cue(2934, "whooshes/deep-whoosh-1", -18, 0, 1.1, pre=.35, cut=1, fade=.5)
cue(2998, "whooshes/deep-whoosh-1", -22, 0, 1.4, pre=.25, cut=.7, fade=.4)
m.render()
