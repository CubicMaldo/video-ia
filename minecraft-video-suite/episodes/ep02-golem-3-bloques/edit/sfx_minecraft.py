"""Sonidos de Minecraft del episodio. Uso: python sfx_minecraft.py -> sfx-minecraft.wav"""
import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools"))
from mc_sfx import Minecraft

m = Minecraft(__file__, frames=779)
cue, steps = m.cue, m.steps

STEP, HIT, DIRT = "block.gravel.step", "block.gravel.hit", "block.gravel.place"
PASO, HIERRO, CRUJE, TELA = "entity.iron_golem.step", "block.iron.hit", "item.armor.equip_iron", "item.armor.equip_leather"


def pisa(f, db, pan=0.0, pitch=1.0):
    """Una pisada del Golem: el paso grave del juego y el hierro que se oye en un teléfono."""
    cue(f, PASO, db, pan, pitch)
    cue(f, HIERRO, db - 5, pan, .8 * pitch, cut=.2)


# 1-2 · el puñetazo, el cuerpo y dos toques educados
cue(1, "entity.player.attack.strong", -6, .1)
cue(1, "entity.villager.hurt", -9, .3, cut=.22)
cue(24, "block.wood.fall", -11, .6, .75)
cue(51, "block.wood.hit", -9, .15, 1.15, cut=.2)
cue(59, "block.wood.hit", -10, .15, 1.2, cut=.2)
cue(73, CRUJE, -17, -.5, .6)

# 3 · el testigo
cue(93, CRUJE, -11, 0, .6)
pisa(109, -7, .05, .95)
pisa(121, -5, -.05, .9)

# 4-5 · huye, se le pasa el susto y juega con la tierra; el Golem no cambia el paso
steps(range(142, 175, 4), STEP, -15, -.1, cut=.16)
for i, f in enumerate(range(142, 263, 12)):
    pisa(f, -20 + .9 * i, .3)
steps([176, 184, 192], STEP, -20, -.1, cut=.2)
cue(188, TELA, -21, -.2)
cue(194, DIRT, -15, -.3, 1.2)
cue(223, DIRT, -12, -.3, 1.1)
cue(251, DIRT, -12, -.3, 1.15)

# 6-8 · tres bloques, tres pasos más cerca y silencio de pasos
for i, f in enumerate(range(268, 353, 12)):
    pisa(f, -14 + i, -.6 + .05 * i)
pisa(364, -13, -.2, .9)
for f, p in ((281, .95), (323, 1), (362, 1.05)):
    cue(f, DIRT, -5, .25, p)
for f in (284, 326):
    cue(f, STEP, -20, .25, cut=.15)
for f in (386, 392, 398):
    cue(f, DIRT, -15, .3, 1.35, cut=.12)

# 9 · el puño contra la tierra, un solo golpe
cue(423, CRUJE, -14, -.4, .6)
cue(437, "entity.iron_golem.attack", -14, -.1, .8)
cue(439, "block.gravel.break", -3, .1, .7, cut=.3, fade=.1)
cue(439, HIERRO, -5, .1, .65)

# 10 · la pierna, el golpe flojo y el toque
cue(484, TELA, -15, .2)
cue(488, "block.gravel.break", -11, 0, .85, cut=.25, fade=.08)
cue(488, HIERRO, -14, 0, .8)
cue(502, HIERRO, -15, 0, 1.1, cut=.1)

# 11-12 · la flor: tela, un roce de hojas y casi nada al llegar a la palma
cue(523, TELA, -19, .1)
cue(535, "block.azalea.step", -21, .15, 1.1, cut=.3, fade=.15)
cue(568, CRUJE, -17, -.3, .65)
cue(586, "block.azalea.step", -19, -.2, 1.3, cut=.25, fade=.12)

# 13-14 · la acepta y cuenta: un crujido por bloque, cada vez más grave
cue(602, CRUJE, -15, -.3, .6)
for f, p in ((638, .75), (646, .66), (654, .58)):
    cue(f, "block.iron_trapdoor.open", -14, -.15, p, cut=.12, fade=.05)

# 15-16 · saca el bloque; después, un solo golpe
cue(667, CRUJE, -12, -.3, .6, cut=.35, fade=.12)
cue(668, DIRT, -14, -.35, .85)
cue(697, PASO, -2, -.15, .85)
cue(697, "block.gravel.break", -3, -.15, .65, cut=.3, fade=.1)
cue(697, HIERRO, -5, -.15, .6)

# 17 · él también cuenta, en tela
for f in (715, 721, 727):
    cue(f, TELA, -15, 0, .9, cut=.25)

# 18 · llega
cue(751, CRUJE, -20, -.3, .6)
cue(760, "entity.iron_golem.attack", -19, -.1, .9)
cue(762, HIERRO, -4, .1, .6)
cue(762, "entity.player.attack.knockback", -9, .1, .8, cut=.15)
cue(762, "entity.player.hurt", -9, .15)

m.render()
