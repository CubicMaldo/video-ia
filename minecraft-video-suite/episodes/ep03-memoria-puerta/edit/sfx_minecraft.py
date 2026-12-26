"""Sonidos de Minecraft del episodio. Uso: python sfx_minecraft.py -> sfx-minecraft.json"""
import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools"))
from mc_sfx import Minecraft

m = Minecraft(__file__, frames=276)
cue = m.cue

TELA, HIERRO, AIRE = "item.armor.equip_leather", "item.armor.equip_iron", "entity.player.attack.sweep"


def roce(f, event, db, pan=0.0, pitch=1.0, pre=.06, cut=.22):
    """Sonido que crece: su punto más fuerte cae en el cuadro y se apaga antes de la toma siguiente."""
    m.add(f=f, event=event, db=db, pan=pan, pitch=pitch, room=0, cut=cut, fade=.07, to=None, pre=pre)


def madera(f, db, pan=0.0, pitch=1.0):
    roce(f, "block.wood.step", db, pan, pitch, pre=.02, cut=.3)


def pasto(f, db, pan=0.0, pitch=1.0):
    """El camino de tierra usa en el juego los mismos pasos que el pasto."""
    roce(f, "block.grass.step", db, pan, pitch)


# toma 1 · corre, abre la puerta de golpe y sigue como si nada
cue(1, "block.wood.step", -8, .3, cut=.3)
madera(7, -9, .2, 1.05)
madera(13, -9, .1, .95)
cue(20, "block.fence_gate.open", -7.5)
cue(20, "block.wood.hit", -17, 0, .75, cut=.2)
pasto(25, -9)
pasto(31, -9, 0, 1.05)

# toma 2 · tres pasos y se clava; en el silencio solo tela, el hacha y las manos en la cabeza
pasto(41, -9)
pasto(47, -8, .05, 1.05)
pasto(53, -6, .1, .92)
roce(87, TELA, -21, .2, 1.1, cut=.25)
cue(111, HIERRO, -22, -.2, 1.15, cut=.25)
cue(129, "entity.player.attack.nodamage", -15, .05, .9)
roce(156, TELA, -19, .05, .8, cut=.3)
pasto(165, -18, .05, .85)

# toma 3 · arrastra los pies, se acuerda, levanta el hacha y sale corriendo
madera(175, -14, 0, .85)
madera(181, -14, 0, .9)
madera(187, -12, 0, .82)
cue(202, AIRE, -11, -.1, 1.1)
madera(215, -14, 0, 1.1)
madera(219, -9)
pasto(225, -9)

# toma 4 · sale igual de decidido, levanta el hacha y se le caen los brazos
pasto(235, -9)
pasto(241, -8, .05, 1.05)
pasto(247, -6, .1, .92)
cue(251, AIRE, -13, -.1, .95)
roce(267, TELA, -14, .05, .8, cut=.3)

# nivelación pedida por el usuario: 6 dB menos donde suena la música; los gestos del silencio (cuadros 87 a 165) quedan igual
for c in m.cues:
    if not 87 <= c["f"] <= 165:
        c["db"] -= 6

m.render()
