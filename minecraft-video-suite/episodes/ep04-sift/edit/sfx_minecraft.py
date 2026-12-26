"""Sonidos del juego y del mod de ep04-sift. Uso: python sfx_minecraft.py -> sfx-minecraft.json y clips/sfx-minecraft/"""
import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools"))
from mc_sfx import Minecraft

m = Minecraft(__file__, frames=3135, fps=30)
cue, steps = m.cue, m.steps

BLUB, SINGER = "the_sift.entity.blub.", "the_sift.entity.singer."
MUSGO, PIZARRA, LADRILLO, LANA = "block.moss.step", "block.deepslate.step", "block.deepslate_bricks.step", "block.wool.step"
ARMOR, SNIFFER = "item.armor.equip_diamond", "entity.sniffer.step"
SALA = .16


def saltos(frames, db=-13, pan=0.0, pitch=1.0, **k):
    for f in frames:
        cue(f, BLUB + "hop", db, pan, pitch, **k)


def armadura(*frames, db=-23, **k):
    for f in frames:
        cue(f, ARMOR, db, **k)


# 1 · la manzana se quema en el charco
cue(1, "block.lava.pop", -8, -.1, .9)
cue(11, BLUB + "splash", -12, -.1, 1.2, cut=.5, fade=.2)
cue(11, "entity.generic.extinguish_fire", -9, -.1, .9, cut=1.1, fade=.5)
for f, d in ((17, -15), (30, -16), (52, -17), (74, -18), (92, -18)):
    cue(f, "block.lava.pop", d, -.1, 1.1)
armadura(15, 54, 89)

# 21 · cuerno, Singer, ocho notas
armadura(118, 141, room=SALA)
cue(156, "item.goat_horn.sound.0", -6, 0, 1, SALA, cut=1.9, fade=.7)
cue(180, SINGER + "emerge", -9, .1, 1, SALA, cut=5.2, fade=1.2)
cue(180, "the_sift.the_sift_portal_open", -17, .1, 1, SALA, cut=2.5, fade=1)
cue(219, "block.deepslate.break", -9, .1, .6, SALA)
steps([255, 259], LADRILLO, -16, -.1, room=SALA)
cue(305, "block.deepslate.hit", -13, .1, .7, SALA)
cue(334, "entity.generic.big_fall", -8, .1, .7, SALA)
cue(334, "block.deepslate.fall", -7, .1, .6, SALA)
cue(339, LADRILLO, -15, -.1, 1, SALA)
armadura(337, room=SALA)
steps([347, 352], LADRILLO, -17, room=SALA)
cue(344, SINGER + "sing", -9, .1, 1, SALA, cut=2.6, fade=.9)
for i, (f, nota) in enumerate(zip((358, 371, 383, 393, 402, 410, 417, 425), (1, 3, 7, 6, 5, 2, 4, 8))):
    cue(f, f"the_sift.block.sonorous_deepslate.sound_{nota}", (-11, -11, -10, -10, -9, -9, -8, -6)[i], round((nota - 4.5) / 6, 2), cut=3.2 if i == 7 else 1.6, fade=1.4 if i == 7 else .8)
cue(405, SINGER + "dig", -15, .1, 1.2, SALA, cut=1.4, fade=.5)
steps([437, 442], LADRILLO, -18, room=SALA)
cue(383, "the_sift.block.sift_portal.trigger", -9, 0, 1.6, cut=2.27, fade=.05)

# 23 · se abre el portal y entra
cue(451, "the_sift.the_sift_portal_open", -6, 0, 1, cut=3.2, fade=1.2)
steps([454, 457], LADRILLO, -13)
cue(472, LADRILLO, -17)
cue(480, ARMOR, -20)
cue(489, LADRILLO, -14)
armadura(494)
steps([512, 517], LADRILLO, -15)
cue(523, "block.portal.travel", -13, 0, 1.3, cut=.75, fade=.4)

# 3 · primera entrada: el mod toca su propio ambiente
cue(529, "the_sift.sift_intro", -15, cut=9.0, fade=4.0)
steps([536, 550, 564, 605, 612], MUSGO, -21, .05)
cue(620, "block.nether_sprouts.step", -13, 0, .9)
cue(631, ARMOR, -18)
cue(643, "block.moss.fall", -11)
cue(659, ARMOR, -21)

# 4 · algo se mueve en la hierba
for f, d, p in ((674, -12, .3), (689, -12, .15), (699, -13, .05), (710, -14, 0), (721, -15, 0)):
    cue(f, "block.grass.hit", d, p, 1.1)
saltos([678], -13, .3)
saltos([700], -12, .1)
saltos([718], -11)
cue(735, BLUB + "idle_air", -8)
saltos([758], -11)
cue(778, BLUB + "idle_air", -10, 0, 1.1)

# 5 · se miran y Steve huye
cue(800, BLUB + "idle_air", -10, .25)
cue(823, BLUB + "idle_air", -12, .25, 1.1)
cue(855, BLUB + "idle_air", -11, .25, .95)
cue(861, ARMOR, -15, -.2)
saltos([862], -10, .2)
steps([865, 868], MUSGO, -15, -.2)
steps([889, 892, 895, 899, 903], MUSGO, -11, -.2, -.8, -16)
armadura(890, pan=-.3)
saltos([895], -11, .1)
saltos([908], -13, -.4)

# 6 · salta el charco; el Blub lo cruza nadando
steps([917, 920, 923, 926], MUSGO, -17, .3, .2, -12)
cue(927, ARMOR, -17, .2)
cue(944, "block.moss.fall", -7, -.1)
cue(944, ARMOR, -14, -.1)
for f, d in ((966, -17), (980, -18), (994, -19)):
    cue(f, "entity.player.breath", d, -.1, 1.05)
for f, d in ((964, -18), (978, -16), (992, -15)):
    saltos([f], d, .5)
saltos([1038], -12, .5)
cue(1044, BLUB + "splash", -6, .45)
for f, d, p in ((1056, -14, .45), (1072, -13, .35), (1088, -12, .25), (1104, -11, .15)):
    cue(f, BLUB + "swim", d, p)
cue(1121, BLUB + "splash", -12, .1, 1.3, cut=.5, fade=.2)
saltos([1123], -11, .1)
cue(1139, "entity.wolf.shake", -7, .1, 1.15, cut=.85, fade=.2)
cue(1142, "entity.player.hurt", -8, -.1)
cue(1153, "entity.player.hurt", -8, -.1, 1.05)
cue(1187, ARMOR, -17, -.1)
steps([1192, 1196, 1201, 1205, 1210], MUSGO, -11, -.2, -.8, -17)
saltos([1201], -13)
saltos([1212], -14, -.4)

# 8 · se encierra
for f, d in ((1223, -20), (1232, -18), (1241, -16), (1250, -14)):
    saltos([f], d, .05)
saltos([1260], -11, .05)
steps([1232, 1235, 1242, 1245, 1266, 1269], PIZARRA, -14, -.15, room=SALA)
cue(1248, "block.deepslate.place", -5, 0, 1, SALA)
cue(1271, "block.deepslate.place", -4, 0, .95, SALA)
cue(1274, "block.deepslate.hit", -9, 0, .6)
cue(1275, BLUB + "hurt", -14, 0, .95)
cue(1284, "block.deepslate.hit", -15, 0, .6)
steps([1300, 1302, 1304, 1307], PIZARRA, -16, -.1, room=SALA)
for f in (1309, 1312, 1315, 1318):
    cue(f, "entity.player.attack.nodamage", -21, -.1, 1.3)

# 9 · despierta con él encima
cue(1346, BLUB + "idle_air", -17, 0, .7, SALA)
cue(1381, ARMOR, -17, 0, 1, SALA)
cue(1387, "entity.player.hurt", -11, 0, 1.15, SALA)
cue(1394, "entity.player.attack.knockback", -9, 0, 1, SALA)
cue(1395, BLUB + "hurt", -9, -.1, 1, SALA)
steps([1399, 1402, 1405, 1408], LANA, -15, .1, room=SALA)
cue(1409, "block.deepslate.fall", -10, -.2, 1.1, SALA)
cue(1411, "block.wood.hit", -9, .1, .9, SALA)
cue(1430, BLUB + "idle_air", -9, -.2, 1, SALA)
saltos([1439], -10, -.1, room=SALA)
cue(1447, "block.wool.fall", -11, 0, 1, SALA)

# 19 · lo saca, tapa y ya está adentro
cue(1475, "block.deepslate.break", -5, 0, 1, SALA)
steps([1481, 1484], PIZARRA, -15, room=SALA)
cue(1488, BLUB + "idle_air", -11, .1, 1, SALA)
steps([1496, 1499, 1502, 1505], PIZARRA, -14, room=SALA)
cue(1507, "entity.snowball.throw", -11, 0, .8, SALA)
cue(1510, BLUB + "hurt", -11)
steps([1512, 1515], PIZARRA, -15, room=SALA)
saltos([1517], -15)
cue(1521, "block.deepslate.place", -4, 0, .95, SALA)
steps([1530, 1533, 1536, 1539], PIZARRA, -16, room=SALA)
for f in (1539, 1542, 1545):
    cue(f, "entity.player.attack.nodamage", -21, 0, 1.3)
steps([1560, 1572, 1584, 1596, 1603], PIZARRA, -17, 0, db2=-13, room=SALA)
cue(1630, BLUB + "idle_air", -8, -.4, 1, SALA)
cue(1645, ARMOR, -19, 0, 1, SALA)
cue(1649, ARMOR, -13, 0, 1.1, SALA)
cue(1657, "block.deepslate.fall", -8, 0, 1, SALA)
steps([1665, 1669, 1675, 1678], PIZARRA, -15, .1, room=SALA)
cue(1687, BLUB + "idle_air", -13, -.4, 1.1, SALA)

# 10 · la mordida que lo salva, la baya y el nombre
steps([1698, 1712, 1726], MUSGO, -18, .1)
saltos([1697], -14, -.3)
saltos([1747], -14, -.2)
steps([1779, 1787], MUSGO, -14, .1)
saltos([1785], -12, -.1)
cue(1790, "block.lava.pop", -12, .3, 1.2)
cue(1796, BLUB + "attack", -3)
cue(1796, "item.armor.equip_leather", -10)
cue(1801, "item.armor.equip_leather", -12, 0, .9)
cue(1809, "entity.player.small_fall", -5, .1)
cue(1809, "block.moss.fall", -5, .1, .8)
cue(1809, ARMOR, -10, .1)
saltos([1811], -15, -.2)
cue(1829, BLUB + "idle_air", -9, -.2)
cue(1887, "block.sweet_berry_bush.pick_berries", -10, .1)
saltos([1912], -14, -.1)
for f, d in ((1922, -6), (1929, -8), (1936, -9)):
    cue(f, "entity.generic.eat", d, -.1, 1.25)
cue(1946, BLUB + "idle_air", -9, -.1, 1.15)
saltos([1949], -15, -.1)
for f, p in ((1968, 1.1), (1990, 1.2)):
    cue(f, BLUB + "idle_air", -12, -.1, p)

# 20 · contentos
steps([2003, 2012, 2023, 2034, 2045], MUSGO, -14)
saltos([2005, 2027, 2049], -11, .15)
cue(2047, ARMOR, -17)
cue(2061, "block.moss.fall", -10)
cue(2064, BLUB + "idle_air", -11, .15, 1.15)

# 22 · la montaña, a lo lejos
steps([2078, 2085, 2092], MUSGO, -20)
saltos([2073, 2085], -18, .1)
cue(2112, "ambient.cave", -14, cut=3.0, fade=1.5)
steps([2140, 2147, 2153, 2160, 2166], MUSGO, -22)
saltos([2136, 2145, 2154, 2163], -20, .1)

# 13 · pasos, Sniffer, trago y eructo
steps([2182, 2193, 2204, 2215, 2226], PIZARRA, -16, db2=-13, room=SALA)
saltos([2174, 2188, 2202, 2216], -14, .2, room=SALA)
for f, d in ((2173, -13), (2199, -13), (2212, -14)):
    cue(f, "entity.generic.eat", d, 0, 1.1, SALA, cut=.25)
for f, d in ((2231, -11), (2247, -8), (2263, -4)):
    cue(f, SNIFFER, d, .5, .5, .35)
    cue(f, "block.deepslate.fall", d - 3, .5, .5, .35)
armadura(2266, 2285, db=-15, room=SALA)
for i, f in enumerate((2281, 2299, 2317, 2335, 2353)):
    cue(f, SNIFFER, -8 + i, .6 - .08 * i, .6, .3)
    cue(f, "block.deepslate.fall", -12 + i, .6 - .08 * i, .5, .3)
cue(2300, "the_sift.entity.dark_sniffer.sniff", -12, .5, .78, .3, cut=1.2, fade=.4)
cue(2363, "entity.warden.roar", -5, .4, 1.15, .3, cut=.95, fade=.3)
cue(2363, "entity.sniffer.hurt", -5, .4, .55, .3)
cue(2395, "item.armor.equip_generic", -9, -.4, 1.1, SALA)
steps([2406, 2412, 2418], PIZARRA, -15, -.4, room=SALA)
cue(2476, "the_sift.entity.dark_sniffer.sniff", -16, .4, .78, .3, cut=.9, fade=.3)
saltos([2510, 2528], -12, -.1, room=SALA)
cue(2528, ARMOR, -17, -.5, 1, SALA)
cue(2540, "the_sift.entity.dark_sniffer.sniff", -8, .4, .78, .3, cut=.9, fade=.2)
cue(2558, "block.wood.fall", -8, 0, 1.3, SALA)
cue(2558, "block.chain.place", -13, 0, .9, SALA)
for f, p, d in ((2569, 1.1, -9), (2576, .85, -7), (2583, .6, -3)):
    cue(f, "entity.puffer_fish.blow_up", d, .15, p, SALA)
cue(2588, BLUB + "attack", -2, .2, .5, SALA)
cue(2591, "entity.generic.big_fall", -4, .2, .5, SALA)
cue(2598, "entity.generic.eat", -5, .15, .5, SALA)
cue(2617, "entity.generic.drink", -5, .1, .5, SALA, cut=.35)
cue(2628, "entity.puffer_fish.blow_out", -8, .1, .85, SALA)
cue(2634, "entity.puffer_fish.blow_out", -11, .1, 1.3, SALA)
saltos([2640, 2654], -12, .1, room=SALA)
armadura(2668, room=SALA, pan=-.3)
cue(2716, "entity.player.burp", -2, .1, .62, .25)
cue(2718, BLUB + "splash", -15, .1, 1.3, cut=.4, fade=.2)
cue(2720, PIZARRA, -15, -.3, 1, SALA)
cue(2736, "block.moss.step", -16, 0, 1.3, SALA)

# 16 · la despedida
cue(2761, "the_sift.block.sift_portal.ambient", -18, 0, 1, cut=4.0, fade=1.5)
saltos([2763], -13, -.2)
armadura(2790, 2839, 2872)
cue(2856, BLUB + "idle_air", -10, -.2)
steps([2882, 2886], MUSGO, -14)
cue(2893, PIZARRA, -11)
cue(2913, ARMOR, -20)
cue(2932, "block.portal.travel", -10, 0, 1.3, cut=1.0, fade=.6)
cue(2984, BLUB + "idle_air", -7, 0, .8)
saltos([2991], -9)
cue(2997, "block.portal.travel", -13, 0, 1.6, cut=.8, fade=.5)

# 18 · la cama es suya
cue(3039, BLUB + "idle_air", -15, -.2, .5, .1)
for f in (3053, 3076, 3098):
    cue(f, LANA, -14, .1, 1, .1)
    cue(f, ARMOR, -18, .1, 1, .1)
cue(3100, BLUB + "idle_air", -11, -.2, .5, .1)
cue(3127, BLUB + "idle_air", -12, -.2, .5, cut=.29)
m.render()
