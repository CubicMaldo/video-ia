"""Sonidos del juego y del mod de ep05-pechera. Uso: python sfx_minecraft.py -> sfx-minecraft.json y clips/sfx-minecraft/"""
import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools"))
from mc_sfx import Minecraft

m = Minecraft(__file__, frames=3593, fps=30)
cue, steps = m.cue, m.steps

BLUB, SINGER, STALKER, SCAV, GOLEM = (f"the_sift.entity.{n}." for n in ("blub", "singer", "stalker", "scavenger", "echo_golem"))
SOUL = "the_sift.block.soulshale."
MUSGO, PASTO, MADERA, PIEDRA = "block.moss.step", "block.grass.step", "block.wood.step", SOUL + "step"
ARMOR, HIERRO, SNIFFER, DANO = "item.armor.equip_netherite", "block.netherite_block.hit", "entity.sniffer.step", "entity.player.hurt"
SALA, CUARTO, FUERA = .2, .08, .3


def pico(f, ev, db, pan=0.0, pitch=1.0, room=0.0, pre=.4, cut=None, fade=.3):
    """Sonido cuyo punto más fuerte, y no su inicio, cae en el cuadro f."""
    m.add(f=f, event=ev, db=db, pan=pan, pitch=pitch, room=room, cut=cut, fade=fade, to=None, pre=pre)


def halo(a, b, ev, db, entra, sale, pitch=1.0, pan=0.0):
    """Fondo del juego del cuadro a al b, sin b, con sus fundidos en segundos."""
    m.add(f=a, event=ev, db=db, pan=pan, pitch=pitch, room=0.0, cut=(b - a) / 30, fade=sale, entra=entra, to=None)


def zancadas(f0, f1, T=10):
    """Cuadros en que pisa `carrera(f0, f1, …, T)` de blender/comun.py."""
    n = max(2, round((f1 - f0) / (T / 4)))
    return [round(f0 + (f1 - f0) * i / n) for i in range(0, n + 1, 2)]


def saltos(frames, db=-13, pan=0.0, pan2=None, db2=None, pitch=1.0, **k):
    n = max(1, len(frames) - 1)
    for i, f in enumerate(frames):
        cue(f, BLUB + "hop", db + ((db if db2 is None else db2) - db) * i / n, pan + ((pan if pan2 is None else pan2) - pan) * i / n, pitch, **k)


def brincos(f0, paso, n):
    """Despegues de `brincos(f0, paso, …)` con n saltos."""
    return [f0 + 1 + paso * i for i in range(n)]


def armadura(*frames, db=-22, **k):
    for f in frames:
        cue(f, ARMOR, db, **k)


# 1 · el charco se come la netherite
cue(1, "entity.generic.splash", -5)
cue(4, BLUB + "splash", -9, .05, .9)
armadura(12, 53, db=-17)
for i, f in enumerate((21, 34, 48, 61)):
    cue(f, DANO, -7 + i * .7, .05, 1 - .03 * i)
    cue(f, "entity.generic.extinguish_fire", -15, .05, 1.1, cut=.35, fade=.2)
    cue(f + 1, "block.lava.pop", -13, .05, .9)
cue(72, "entity.player.death", -4, .05, .88)
cue(78, "entity.generic.splash", -9, .05, .8, cut=.9, fade=.4)
for f, p in ((96, -.4), (97, .1), (98, .4), (99, 0)):
    cue(f, ARMOR, -15, p, 1.1)
    cue(f, "block.bubble_column.bubble_pop", -14, p, .9)

# 2 · donde iba el ronquido no hay nada
cue(118, "block.wool.step", -21, -.1, 1, CUARTO)
cue(150, "entity.puffer_fish.blow_out", -16, -.4, .8, CUARTO, cut=.7, fade=.4)
cue(163, "item.armor.equip_leather", -19, .1, .9, CUARTO)
cue(179, "item.armor.equip_leather", -18, .1, 1.1, CUARTO)
steps([190, 194, 198], MADERA, -15, .1, room=CUARTO)
cue(202, "block.chest.open", -7, .1, 1, CUARTO)
cue(215, ARMOR, -5, .1, 1, CUARTO)
cue(228, ARMOR, -4, .1, 1.12, CUARTO)
cue(228, HIERRO, -13, .1, 1.3, CUARTO)
steps([236, 240, 245], MADERA, -16, .1, room=CUARTO)
cue(246, ARMOR, -14, .1, .95, CUARTO)
cue(261, ARMOR, -17, .1, .85, CUARTO)

# 3 · bosque, jacuzzi y pie quemado; al entrar, el mod toca su propio ambiente
cue(267, "the_sift.sift_intro", -16, cut=9.0, fade=4.0)
steps([f for f in zancadas(267, 367, 20) if f not in (297, 327)], MUSGO, -18, .05, db2=-15)
for f in (303, 333):
    cue(f, "block.moss.fall", -11)
    cue(f, ARMOR, -19)
saltos(brincos(267, 13, 6), -14, -.15, .3)
cue(381, BLUB + "idle_air", -9, .35)
saltos([404], -9, .35)
cue(416, "entity.generic.splash", -6, .35, 1.15)
cue(416, BLUB + "splash", -6, .35)
cue(431, BLUB + "swim", -14, .35)
cue(459, BLUB + "idle_air", -10, .4, .75)
steps([421, 439, 460], MUSGO, -18)
cue(421, ARMOR, -17)
for f, p in ((465, 1.2), (473, 1.25), (481, 1.3)):
    cue(f, HIERRO, -9, 0, p)
    cue(f, ARMOR, -15, 0, 1.1)
cue(487, BLUB + "swim", -17, .4, 1.1)
steps([499, 513], MUSGO, -15)
cue(535, "entity.generic.swim", -11, 0, 1.2, cut=.5, fade=.2)
cue(542, DANO, -5)
cue(542, "entity.generic.extinguish_fire", -8, 0, 1, cut=.9, fade=.4)
cue(546, BLUB + "splash", -12, 0, 1.3, cut=.5, fade=.2)
cue(558, "block.moss.fall", -7)
cue(558, ARMOR, -10)
for f in (572, 582):
    cue(f, "block.moss.fall", -12)
    cue(f, ARMOR, -17)
cue(585, BLUB + "swim", -17, .4)
cue(592, MUSGO, -14)
cue(640, BLUB + "swim", -15, .4, 1.1)

# 4 · barriles, Frijol sobre el cofre y el mapa al revés
steps(zancadas(670, 700, 15), MUSGO, -15, .1, .3)
saltos(brincos(670, 13, 2), -14, -.2)
cue(714, "block.barrel.open", -6, .3)
for i, f in enumerate((726, 730, 734, 738)):
    cue(f, ("block.wood.hit", "item.armor.equip_generic")[i % 2], (-12, -11)[i % 2], .3, (.9, 1.05)[i % 2], CUARTO)
cue(761, "block.barrel.close", -7, .3)
cue(760, BLUB + "idle_air", -10, -.3, .6)
steps([769, 772, 776], MUSGO, -15, .25, .15)
saltos([777], -14, -.3)
cue(781, "block.barrel.open", -5, .15, .94)
cue(793, "block.wood.fall", -6, .15, .85, CUARTO)
cue(793, ARMOR, -9, .15, .9, CUARTO)
for i, f in enumerate(range(800, 820, 5)):
    cue(f, ("block.wood.hit", "item.armor.equip_leather")[i % 2], (-13, -11)[i % 2], .15, (1.1, .9)[i % 2], CUARTO)
saltos([811], -10, -.3)
cue(822, "block.moss.fall", -14, -.35)
cue(825, "block.chest.locked", -7, -.35, .85)
cue(843, ARMOR, -12, .1)
cue(853, "block.barrel.close", -9, .15, .95)
steps(zancadas(867, 882, 12), MUSGO, -14, 0, -.2)
cue(892, BLUB + "idle_air", -7, -.3, 1.2)
cue(903, BLUB + "idle_air", -11, -.25, 1.3)
cue(914, "block.moss.fall", -13, 0)
saltos([922, 931], -11, -.2, -.5)
cue(925, "block.copper_chest_oxidized.open", -5, -.3)
cue(941, "ui.cartography_table.take_result", -7, -.2)
cue(966, "item.book.page_turn", -10, -.2)
cue(989, "item.book.page_turn", -8, -.2, .95)
cue(998, "item.book.page_turn", -7, -.2, 1.05)
cue(1008, "item.book.page_turn", -16, -.2, 1.2)

# 5 · la guarida: silencio, zarpazos, espada y alma
steps(zancadas(1031, 1127, 16), PIEDRA, -17, 0, db2=-13, room=SALA)
saltos(brincos(1031, 11, 2) + brincos(1053, 11, 7), -18, -.1, .3, -13, room=SALA)
cue(1062, "ambient.cave", -14, 0, 1, cut=3.0, fade=1.5)
for i, f in enumerate((1139, 1143, 1147)):
    cue(f, STALKER + "step", -10 + 2 * i, -.6 + .2 * i, 1, SALA)
pico(1154, STALKER + "dash", -7, -.3, 1, SALA, pre=.45, cut=1.1)
cue(1158, SOUL + "place", -8, -.2, .7, SALA)
cue(1158, STALKER + "step", -8, -.2, .8, SALA)
saltos([1156, 1176], -14, .4, room=SALA)
for f, p in ((1161, 1), (1175, 1.08)):
    pico(f - 1, STALKER + "attack", -9, -.1, p, SALA, pre=.09, cut=.7)
    cue(f, HIERRO, -5, 0, 1.25 * p, SALA)
    cue(f, "item.shield.block", -13, 0, 1.3 * p, SALA)
    cue(f + 5, PIEDRA, -13, .1, .95, SALA)
cue(1185, PIEDRA, -15, .1, 1, SALA)
armadura(1198, db=-13, room=SALA)
steps([1213, 1219, 1222, 1225, 1237, 1249], PIEDRA, -14, .05, room=SALA)
cue(1209, "entity.player.attack.strong", -4, -.1, 1, SALA)
cue(1209, STALKER + "hurt", -7, -.2, 1, SALA)
pico(1221, STALKER + "attack", -11, -.1, .95, SALA, pre=.09, cut=.6)
cue(1233, "entity.player.attack.strong", -4, -.1, .95, SALA)
cue(1233, STALKER + "hurt", -7, -.2, 1.05, SALA)
cue(1244, "entity.player.attack.crit", -3, -.1, .9, SALA)
cue(1244, STALKER + "death", -5, -.2, 1, SALA)
cue(1254, "entity.generic.big_fall", -7, -.1, .75, SALA)
cue(1254, BLUB + "idle_air", -10, .4, 1.15, SALA)
steps([1265, 1269], PIEDRA, -16, room=SALA)
armadura(1270, db=-14, room=SALA)
saltos(brincos(1281, 9, 3), -15, .3, -.3, room=SALA)
for i, f in enumerate((1284, 1301, 1318, 1335)):
    cue(f, SNIFFER, -14 + i, .5 - .08 * i, .6, .35)
pico(1262, SCAV + "movement", -17, .4, 1, .35, pre=.8, cut=2.2, fade=.8)
steps([1309, 1313, 1317], PIEDRA, -15, room=SALA)
cue(1331, ARMOR, -13, 0, .95, SALA)
cue(1341, "entity.generic.eat", -17, -.4, 1.3, SALA, cut=.2)
pico(1350, SCAV + "projectile_launch", -5, .1, 1, .3, pre=.4, cut=1.1)
pico(1358, SCAV + "projectile_explode", -6, 0, 1, SALA, pre=.03, cut=1.1)
cue(1358, DANO, -5, 0, .92, SALA)
cue(1361, ARMOR, -11, 0, .9, SALA)
steps([1367, 1373, 1381, 1385], PIEDRA, -15, room=SALA)
saltos(brincos(1388, 8, 4), -13, -.2, .6, room=SALA)
pico(1406, SCAV + "projectile_launch", -7, .1, 1.05, .3, pre=.35, cut=1.0)
steps(zancadas(1407, 1426, 10), PIEDRA, -11, .1, .5, room=SALA)

# 6 · carne, sculk y el libro
cue(1435, "block.chest.open", -6, -.3, 1, SALA)
cue(1441, "entity.item.pickup", -12, -.3, .7, SALA)
saltos([1443], -14, .4, room=SALA)
armadura(1448, 1486, db=-18, room=SALA)
cue(1475, "block.chest.open", -6, .2, 1.03, SALA)
cue(1481, "block.sculk.break", -7, .2, .9, SALA)
cue(1497, PIEDRA, -17, 0, 1, SALA)
cue(1503, "entity.player.attack.nodamage", -17, 0, .9, SALA)
cue(1508, SOUL + "hit", -5, -.05, .9, SALA)
saltos([1509, 1517], -14, .4, room=SALA)
cue(1516, SOUL + "break", -3, -.05, .85, SALA)
cue(1524, "block.chest.open", -5, -.05, .95, SALA)
cue(1535, "block.amethyst_block.chime", -7, -.05, .9, .35)
cue(1537, "item.book.page_turn", -12, 0, .9, SALA)
cue(1570, "item.book.page_turn", -10, 0, 1, SALA)
cue(1586, "item.book.page_turn", -10, 0, 1.1, SALA)
cue(1608, ARMOR, -15, 0, 1.1, SALA)
cue(1641, "item.book.put", -11, .1, 1, SALA)
steps([1647, 1664], PIEDRA, -17, room=SALA)
cue(1674, "entity.player.attack.nodamage", -17, .1, .9, SALA)
cue(1679, SOUL + "hit", -5, .1, .95, SALA)
cue(1687, SOUL + "break", -3, .1, .95, SALA)
saltos([1680, 1688], -14, .4, room=SALA)
cue(1694, "entity.item.pickup", -8, .1, .9, SALA)
cue(1703, ARMOR, -14, .1, 1, SALA)
cue(1709, BLUB + "idle_air", -9, .4, 1.15, SALA)
for f in (1718,):
    cue(f, "block.wool.step", -17, .1, 1.1, SALA)

# 7 · un yunque en una cueva de sculk
cue(1747, ARMOR, -12, 0, .9, SALA)
cue(1749, "block.anvil.step", -11, 0, .9, SALA)
cue(1775, "block.anvil.place", -6, 0, .85, .3)
cue(1775, SOUL + "place", -7, 0, .6, SALA)
saltos([1776], -12, -.4, room=SALA)
cue(1823, "item.book.page_turn", -13, 0, 1, SALA)
cue(1829, "item.book.put", -12, 0, 1, SALA)
cue(1864, ARMOR, -15, 0, 1, SALA)
cue(1877, "block.anvil.use", -2, 0, .95, .45)
cue(1878, "block.enchantment_table.use", -7, 0, 1, .3)
saltos([1878], -9, -.4, room=SALA)
for f in (1911, 1919):
    cue(f, HIERRO, -12, 0, 1.3, SALA)
for i, (f, p) in enumerate(zip(range(1903, 1930, 4), (-.6, .5, -.65, .3, -.3, .7, -.7))):
    cue(f, "block.sculk_sensor.clicking", -13 + i * .9, p, .95 + .03 * i, .3)
cue(1925, BLUB + "hop", -14, -.4, 1, SALA)
pico(1966, STALKER + "ambient", -7, -.2, 1, .45, pre=.8, cut=1.7, fade=.7)
saltos(brincos(1957, 9, 5), -12, -.3, .1, -9, room=SALA)
cue(1971, ARMOR, -11, 0, 1.1, SALA)
cue(1977, SOUL + "place", -11, 0, .9, SALA)
steps(zancadas(1978, 2012, 12), PIEDRA, -11, 0, db2=-7, room=SALA)
saltos([2005], -9, .2, room=SALA)
for i, f in enumerate(range(1984, 2012, 6)):
    cue(f, STALKER + "step", -11 + i, -.2, 1, SALA)
pico(2004, SCAV + "movement", -14, -.1, 1.1, .3, pre=.4, cut=.7, fade=.1)

# 8 · cae, se despide y se cura
steps(zancadas(2013, 2039), PIEDRA, -13, 0, db2=-7, room=SALA)
saltos(brincos(2013, 10, 3), -12, -.35, -.45, -9, room=SALA)
for i, f in enumerate(range(2015, 2066, 6)):
    cue(f, STALKER + "step", (-13, -12, -11, -10, -9, -9, -10, -11, -13)[i], -.15, 1, SALA)
pico(2040, SCAV + "projectile_launch", -8, .2, 1.05, .3, pre=.3, cut=.9)
cue(2042, SOUL + "hit", -7, 0, .8, SALA)
cue(2042, ARMOR, -10, 0, 1.1, SALA)
cue(2050, "entity.player.splash.high_speed", -3, 0, .95, SALA, cut=1.2, fade=.6)
cue(2050, "entity.generic.splash", -10, 0, .75, SALA, cut=1.0, fade=.5)
for f, d in ((2069, -13), (2080, -15), (2094, -17)):
    cue(f, "block.bubble_column.bubble_pop", d, 0, .8, SALA)
pico(2097, STALKER + "ambient", -11, -.2, 1, .4, pre=.5, cut=1.6, fade=.7)
cue(2121, "entity.generic.swim", -12, 0, .9, SALA, cut=.7, fade=.4)
for i, f in enumerate((2130, 2146, 2162, 2178, 2196, 2216)):
    cue(f, STALKER + "step", -13 - 2.2 * i, -.2, .9, .4)
cue(2182, ARMOR, -20, -.1, 1, SALA)
cue(2239, ARMOR, -17, 0, .9, SALA)
cue(2262, BLUB + "idle_air", -13, -.5, 1.25, .6)
# 8b · la cura: el charco respira en fa sostenido y cada corazón sube una nota de ese acorde
FA, LA, DO, FA2 = 1, 1.26, 1.498, 2
halo(2281, 2385, "block.beacon.ambient", -13, 1.4, .8, .9287)
halo(2368, 2481, "block.beacon.ambient", -10, .7, .12, .9287)
for a, b in ((2283, 2348), (2336, 2401), (2389, 2454), (2442, 2481), (2494, 2559)):
    halo(a, b, "block.water.ambient", -22, .5, .12 if b == 2481 else .5)
for f, p, d in ((2272, FA, -6), (2311, LA, -5), (2344, DO, -4), (2377, FA2, -4)):
    cue(f, "block.note_block.harp", d, 0, p, .4)
    cue(f, "block.note_block.bell", d - 9, .1, p, .5)
for f, p in ((2379, FA), (2381, LA), (2383, DO), (2385, FA2)):
    cue(f, "block.note_block.bell", -12, 0, p, .5)
pico(2387, "block.beacon.power_select", -11, 0, .976, .3, pre=.5, cut=2.2, fade=1.2)
for f, p, d in ((2289, -.25, -20), (2304, .3, -19), (2322, -.15, -20), (2334, .2, -21), (2366, -.3, -21)):
    cue(f, "block.bubble_column.bubble_pop", d - 3, p, .8, SALA)
pico(2298, "entity.boat.paddle_water", -15, 0, 1.15, SALA, pre=.15, cut=.6, fade=.3)
for f, p in ((2303, -.15), (2309, .15), (2318, -.2), (2329, .2)):
    cue(f, "block.pointed_dripstone.drip_water", -23, p, 1, .4)
for f in (2349, 2357):
    cue(f, HIERRO, -12, 0, 1.3, SALA)
    cue(f, "block.wet_sponge.step", -17, 0, 1.2, SALA)
pico(2385, "entity.dolphin.jump", -9, 0, 1.15, SALA, pre=.2, cut=.9, fade=.5)
pico(2408, "entity.dolphin.splash", -9, 0, .85, SALA, pre=.15, cut=1.3, fade=.8)
cue(2412, "block.bubble_column.upwards_ambient", -14, 0, .8, SALA, cut=1.4, fade=.7)
for f, p in ((2424, -.25), (2443, .25), (2464, -.2)):
    pico(f, "entity.boat.paddle_water", -17, p, .75, SALA, pre=.25, cut=.9, fade=.45)

# 8c · Frijol se aburre y se va; la magia se corta cuando Steve lo nota
cue(2427, BLUB + "idle_air", -8, -.5, 1.25, .5)
saltos([2435], -11, -.4, room=SALA)
saltos(brincos(2452, 9, 13), -8, -.4, 0, -28, room=.4)
cue(2484, "block.pointed_dripstone.drip_water", -19, .15, .9, .5)
pico(2494, "entity.dolphin.splash", -5, 0, 1.1, SALA, pre=.2, cut=1.0, fade=.5)
for f, p, k in ((2504, -.05, 1.15), (2508, .1, 1.3), (2512, 0, 1.4), (2516, .1, 1.5)):
    pico(f, "entity.boat.paddle_water", -9, p, k, SALA, pre=.08, cut=.35, fade=.2)
pico(2520, "entity.dolphin.jump", -7, .05, 1.2, SALA, pre=.1, cut=.7, fade=.4)
cue(2531, SOUL + "place", -10, .1, .85, SALA)
cue(2531, "block.wet_sponge.fall", -12, .1, .9, SALA)
cue(2534, "block.honey_block.slide", -18, .1, 1.25, SALA, cut=.22, fade=.1)
cue(2537, ARMOR, -11, .1, 1.05, SALA)
steps([2541, 2548], PIEDRA, -12, .1, room=SALA)
steps([2541, 2548], "block.wet_sponge.step", -12, .1, room=SALA)
steps(zancadas(2552, 2585), PIEDRA, -9, .1, db2=-14, room=SALA)
steps(zancadas(2552, 2585), "block.wet_sponge.step", -10, .1, db2=-17, room=SALA)
for i, f in enumerate((2528, 2538, 2545, 2554, 2560, 2566, 2572)):
    cue(f + 5, "block.pointed_dripstone.drip_water", -21 - i * .5, .1, 1.1, .3)

# 9 · Frijol se le escapa entre los troncos
steps(zancadas(2586, 2619), MUSGO, -10)
for f in (2590, 2600, 2610):
    cue(f, "block.wet_grass.step", -14, 0, 1.1)
saltos(brincos(2586, 14, 8), -11, .25, .4, -20)
armadura(2596, 2616, db=-18)
cue(2624, "block.moss.fall", -10)
cue(2629, MUSGO, -14)
steps(zancadas(2665, 2699), MUSGO, -11, 0, .1, -9)

# 10 · el otro redondo
saltos(brincos(2700, 13, 2), -10, -.8, -.4)
saltos([2701], -13, .4, pitch=1.25)
cue(2726, "block.moss.fall", -7, -.3, 1.1)
cue(2729, "block.moss.hit", -11, -.25, .9)
cue(2741, BLUB + "idle_air", -7, -.35)
cue(2761, BLUB + "idle_air", -7, .4, 1.3)
cue(2770, BLUB + "idle_air", -9, -.35, 1.1)
saltos([2778, 2790], -12, -.35)
saltos([2784, 2796], -12, .4, pitch=1.25)
cue(2799, BLUB + "idle_air", -9, .4, 1.4)
steps(zancadas(2805, 2839), MUSGO, -17, .7, .4, -10)
saltos([2812], -14, -.3)
saltos([2831], -9, .3, pitch=1.25)
cue(2841, "block.moss.fall", -10, .4)
cue(2842, "block.wool.fall", -7, -.1, 1.2)
cue(2843, BLUB + "hurt", -13, -.15, 1.2)
cue(2899, ARMOR, -15, .4)
cue(2922, ARMOR, -16, .4, 1.15)
for f in (2979, 2998):
    cue(f, ARMOR, -19, .4, 1.15)
cue(3021, BLUB + "idle_air", -8, -.2, .9)
cue(3024, BLUB + "idle_air", -8, -.1, 1.2)

# 11 · decora el patio
cue(3058, ARMOR, -17, .1)
cue(3064, SOUL + "place", -3, 0, .9)
steps([3071, 3076, 3080, 3090, 3094, 3097], PASTO, -15, -.1)
cue(3082, "block.wood.hit", -10, -.3, 1.1)
cue(3099, "block.wood.place", -4, 0, .9)
for f, p in ((3111, 1.15), (3117, 1.22)):
    cue(f, "block.wood.hit", -9, 0, p)
steps([3129] + zancadas(3133, 3173, 16), PASTO, -13, -.1, -.8, -20)
cue(3140, SOUL + "break", -5, 0, .7)
cue(3140, "block.wood.break", -7, 0, .75)
cue(3141, GOLEM + "spawn", -5, 0, .85, FUERA)
for f in (3150, 3155):
    cue(f, GOLEM + "step", -7, 0, .8, FUERA)
cue(3155, SOUL + "place", -9, 0, .6, FUERA)
cue(3172, "entity.copper_golem.spin", -13, 0, .7, FUERA, cut=.6, fade=.3)
cue(3182, GOLEM + "ambient", -8, 0, .9, FUERA)

# 12 · ronquido en estéreo, cada uno cuando suelta el aire
for f, p, t in ((3194, .7, .62), (3212, -.7, .5), (3230, .7, .62), (3248, -.7, .5), (3266, .7, .62)):
    cue(f, "entity.fox.sleep", -7, p, t + .1, CUARTO, cut=.6, fade=.25)
    cue(f + 1, BLUB + "idle_air", -10, p, t, CUARTO)
cue(3246, "item.armor.equip_leather", -17, .1, 1, CUARTO)
saltos([3302], -11, -.3, room=CUARTO)
saltos([3303], -11, .3, pitch=1.25, room=CUARTO)
cue(3310, "block.wool.fall", -11, 0, 1, CUARTO)
cue(3311, "item.armor.equip_leather", -16, .1, .9, CUARTO)
saltos([3318], -12, -.3, room=CUARTO)
saltos([3319], -12, .3, pitch=1.25, room=CUARTO)
cue(3328, "block.wood.fall", -13, 0, 1.2, CUARTO)
steps(zancadas(3332, 3344, 12), MADERA, -13, .2, 0, room=CUARTO)

# 12b · el golem canta la melodía que tocó el Singer en ep04: notas sueltas, con el cuerpo marcando el compás
for i, (f, nota, grave) in enumerate(zip(range(3352, 3420, 9), (1, 3, 7, 6, 5, 2, 4, 8), (1.26, 1.682, 2.119, 1.498, 1.587, 1.498, 1.782, 1.189))):
    ultima = i == 7
    cue(f, f"the_sift.block.sonorous_deepslate.sound_{nota}", (-13, -12, -11, -12, -12, -12, -12, -10)[i], -.35, 1, FUERA, cut=1.5 if ultima else .62, fade=1.1 if ultima else .34)
    cue(f, "block.note_block.didgeridoo", -19, -.35, grave, FUERA, cut=.3, fade=.15)
    cue(f + 1, GOLEM + "step", -21 if i % 2 else -18, -.35, .9, FUERA)
cue(3368, BLUB + "idle_air", -17, -.4, 1.1, CUARTO)
cue(3372, BLUB + "idle_air", -17, 0, 1.35, CUARTO)

# 12c · el Singer asoma, se esconde, sale a medias, mira, se agacha y salta
for f, d, p in ((3377, -15, 1.15), (3388, -14, 1)):
    cue(f, "block.rooted_dirt.place", d, .05, p, FUERA)
    cue(f + 1, "block.rooted_dirt.break", d - 1, .05, p, FUERA, cut=.3, fade=.12)
cue(3396, "block.rooted_dirt.step", -18, .05, .8, FUERA)
cue(3403, "block.rooted_dirt.break", -6, 0, .75, FUERA)
cue(3403, "block.gravel.break", -13, 0, .7, FUERA)
cue(3405, "block.bone_block.hit", -13, .1, 1.1, FUERA)
cue(3408, "block.bone_block.hit", -17, -.1, 1.2, FUERA)
for f, d in ((3410, -18), (3417, -20)):
    cue(f, "block.rooted_dirt.step", d, 0, .8, FUERA)
steps([3404, 3407], MADERA, -16, .3, room=CUARTO)
saltos([3405, 3408], -17, -.4, 0, room=CUARTO)
pico(3427, SINGER + "idle", -11, 0, 1, FUERA, pre=.3, cut=.9, fade=.3)
cue(3432, "block.rooted_dirt.step", -18, .1, .7, FUERA)
cue(3440, "block.rooted_dirt.step", -18, -.1, .65, FUERA)
cue(3443, "block.rooted_dirt.place", -15, 0, .65, FUERA)
cue(3452, "block.rooted_dirt.break", -5, 0, .65, FUERA)
cue(3452, "block.gravel.break", -11, 0, .6, FUERA)
cue(3453, "block.grass.break", -13, .1, .7, FUERA)
pico(3457, SINGER + "happy", -11, 0, 1, FUERA, pre=.15, cut=.6, fade=.35)
cue(3462, "entity.generic.big_fall", -6, -.05, .65, FUERA)
cue(3462, "block.rooted_dirt.fall", -5, -.05, .7, FUERA)
saltos([3463, 3465], -14, -.3, .2, room=CUARTO)
steps([3464, 3467], MADERA, -14, .1, room=CUARTO)
for f in (3484, 3493, 3502):
    cue(f, "block.grass.step", -7, -.05, .6, FUERA)
    cue(f, "entity.generic.big_fall", -13, -.05, .6, FUERA)
cue(3514, "particle.soul_escape", -9, -.1, .9, FUERA)
steps([3523, 3528], MADERA, -13, .1, room=CUARTO)
m.add(f=3531, event=SINGER + "sing", db=-9, pan=-.05, pitch=1.0, room=0.0, cut=1.2 + (3594 - 3531) / 30, fade=.05, to=None, pre=1.2)
m.render()
