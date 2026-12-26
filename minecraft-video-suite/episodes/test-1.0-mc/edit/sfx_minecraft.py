"""Sonidos de Minecraft del episodio. Uso: python sfx_minecraft.py -> sfx-minecraft.wav"""
import os, random, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools"))
from mc_sfx import Minecraft

m = Minecraft(__file__, frames=960)
cue, steps = m.cue, m.steps

GRASS, DIRT, WOOD = "block.grass.step", "block.gravel.step", "block.wood.step"
CELL = .22

# 1-2 · huevo en la nuca y mirada al pollo
steps([1, 7], GRASS, -17)
cue(2, "entity.egg.throw", -17, .25)
cue(12, "entity.turtle.egg_break", -7)
cue(12, "entity.player.hurt", -8)
cue(12, "entity.player.attack.strong", -14)
cue(17, "block.sniffer_egg.crack", -21, -.1, 1.2)
cue(26, "entity.chicken.ambient", -17, .3, 1.05)
cue(31, "item.armor.equip_leather", -22)
steps([34, 42, 46], GRASS, -18)
cue(47, "item.armor.equip_leather", -18, -.15)
cue(56, "entity.chicken.ambient", -15, .35)
cue(65, "item.armor.equip_leather", -19, -.2, .9)
steps([73, 77, 80, 84], GRASS, -18, -.1, db2=-14)

# 3 · dolly zoom hacia la gallina
cue(86, "entity.chicken.step", -20)
for f, d in ((87, -15), (98, -12), (108, -10), (117, -8)):
    cue(f, "entity.warden.heartbeat", d)
cue(92, "entity.chicken.ambient", -10, 0, .72)
cue(99, "entity.parrot.fly", -17, -.2, .8, cut=.35)
cue(105, "item.crossbow.loading_start", -15, -.25, .9)
cue(113, "item.crossbow.loading_middle", -15, -.25, .85)
cue(121, "item.crossbow.loading_end", -15, -.25, .9)
cue(126, "entity.parrot.fly", -14, -.1, 1.1, cut=.3)

# 4 · huevo en la cara y caída
cue(129, "entity.egg.throw", -10)
cue(131, GRASS, -19)
cue(137, "entity.turtle.egg_break", -5, 0, .92)
cue(137, "entity.player.hurt", -8, 0, .95)
cue(149, "entity.turtle.egg_crack", -15, .15, 1.1)
cue(154, "entity.turtle.egg_crack", -16, -.15, 1.2)
cue(160, "entity.player.big_fall", -11)
cue(160, "block.grass.fall", -10)
cue(164, "block.grass.hit", -20)

# 5 · el cerdo jinete
steps(list(range(171, 214, 6)), GRASS, -23, .8, .3, -13)
cue(180, "entity.pig.ambient", -17, .7)
cue(195, "item.armor.equip_leather", -23, -.4)
cue(208, "entity.pig.ambient", -13, .35, .95)
cue(219, GRASS, -17, .3)

# 6-7 · saludo, pasan de largo y llega la oveja
cue(233, "item.armor.equip_leather", -20, .25, .9)
cue(241, "entity.fishing_bobber.throw", -15, .1)
cue(242, "item.armor.equip_leather", -20, -.35, 1.1)
cue(244, "entity.pig.ambient", -12, .2, 1.1)
steps([248, 254, 260, 266, 272, 278], GRASS, -14, .2, -.9, -27)
steps([258, 262, 266, 270], GRASS, -20, -.3)
cue(270, "entity.pig.ambient", -24, -.9)
steps([272, 276, 280, 284], "entity.sheep.step", -18, .8, .2, -13)
cue(277, "entity.sheep.ambient", -13, .5)
cue(287, "entity.sheep.shear", -7, -.1)
cue(299, "entity.sheep.shear", -6, -.15, .94)
cue(301, "entity.item.pickup", -13, -.2, .8)
cue(306, "entity.player.hurt", -18, -.3, 1.1)
cue(318, "block.wool.place", -12, .05)

# 8 · se palpa la calva
steps([320, 326, 332, 338, 344, 350, 356], "entity.sheep.step", -17, .25, .6, -23)
cue(330, "item.armor.equip_leather", -21)
cue(338, "entity.player.attack.weak", -16, 0, 1.15)
cue(344, "entity.player.attack.nodamage", -20, .1, 1.3)
cue(347, "entity.player.attack.nodamage", -20, -.1, 1.35)
cue(352, "entity.sheep.ambient", -14, .5, 1.05)

# 9 · la aldea
cue(364, "block.bell.use", -15, 0, 1, .2)
cue(388, "block.bell.use", -19, 0, 1, .2)
steps(list(range(363, 400, 6)), DIRT, -13, db2=-19)
cue(384, "entity.villager.ambient", -20, -.3)
cue(396, "entity.villager.ambient", -21, .4, 1.05)
cue(403, "block.gravel.hit", -16)
cue(405, "entity.villager.celebrate", -19, .1)

# 10 · lo recibe la proa
for f, d in ((413, -16), (421, -10)):
    cue(f, "entity.boat.paddle_land", d, .6 - (f - 413) / 32, .95)
cue(418, "entity.villager.trade", -17, .7)
cue(425, "item.armor.equip_leather", -18, -.25, 1.2)
steps([431, 433, 435], DIRT, -13, -.25)
cue(437, "block.wood.break", -6, -.1, .8)
cue(437, "entity.player.attack.knockback", -10, -.1)
cue(438, "entity.player.hurt", -9, -.2)
cue(445, "block.wood.fall", -8, -.1, .8)
cue(449, WOOD, -16, -.1, .8)

# 11 · reman en seco
for i, f in enumerate((455, 472, 489)):
    cue(f, "entity.boat.paddle_land", -9, .15, .85 + .04 * i)
    cue(f + 1, "block.gravel.break", -13, .2, .75)
    cue(f + 5, WOOD, -20, 0, .65)
cue(466, "entity.villager.ambient", -14, .2, .95)
cue(482, "entity.villager.no", -15, .5, 1.05)

# 12 · entre cuatro paredes
cue(505, "block.wood.fall", -14, 0, .7, CELL)
cue(512, "item.armor.equip_leather", -17, 0, .9, CELL)
cue(520, "entity.player.attack.nodamage", -15, 0, .9, CELL)
cue(522, "block.wood.break", -7, room=CELL)
cue(526, "entity.item.pickup", -15, 0, 1.1, CELL)
cue(529, "block.wood.fall", -14, 0, 1, CELL)
cue(540, "block.stone.place", -8, -.4, .95, CELL)
cue(550, "block.stone.place", -7, .4, .88, CELL)
cue(557, "block.stone.place", -4, 0, .78, CELL + .15)
cue(565, "ambient.cave", -20, 0, .9, .1, cut=2.2, fade=.8)

# 13 · la oferta
cue(576, "item.armor.equip_leather", -19, -.3, 1, CELL)
cue(586, "entity.villager.ambient", -11, .35, .95, CELL)
cue(604, "entity.villager.no", -11, .35, 1, CELL)
cue(606, "item.armor.equip_leather", -21, -.3, 1.15, CELL)

# 14 · rompe y pone tres veces
for hits, place, p in (((617, 621, 625, 629), 641, 1), ((653, 657, 661), 671, 1.05), ((683, 687, 691), 699, 1.1)):
    for f in hits[:-1]:
        cue(f, "block.wood.hit", -12, .05, p, CELL)
    cue(hits[-1], "block.wood.break", -6, 0, p, CELL)
    cue(place, "block.wood.place", -7, 0, p, CELL)
cue(646, "entity.item.pickup", -17, -.3, .9, CELL)
cue(649, "entity.villager.no", -14, .35, 1.05, CELL)
cue(674, "entity.item.pickup", -17, -.3, 1, CELL)
cue(677, "entity.villager.ambient", -14, .35, .8, CELL)

# 15 · diamante
cue(710, "block.amethyst_block.chime", -6, -.25, 1.1, CELL)
cue(711, "entity.experience_orb.pickup", -13, -.25, .9, CELL)
cue(720, "entity.villager.ambient", -13, .35, 1.2, CELL)
cue(727, "entity.villager.celebrate", -8, .4, 1.1, CELL)
cue(728, "entity.player.levelup", -13, 0, 1, CELL, cut=1.3, fade=.5)
cue(734, "block.wood.fall", -13, .4, 1, CELL)
cue(742, "block.wood.fall", -15, .4, 1.1, CELL)

# 16 · esmeralda y palmadas
cue(750, "block.amethyst_block.place", -14, -.2, 1.2, CELL)
cue(756, "entity.villager.yes", -11, .35, 1, CELL)
steps([762, 768], WOOD, -18, .35, room=CELL)
cue(767, "entity.item.pickup", -12, -.25, 1, CELL)
cue(779, "entity.player.attack.weak", -11, .1, 1.1, CELL)
cue(788, "entity.player.attack.weak", -11, .1, 1.18, CELL)
cue(793, "entity.villager.trade", -13, .35, .95, CELL)

# 17 · la sala: las mesas de todas las celdas a destiempo
rnd = random.Random(17)
for i in range(6):
    for j in range(4):
        for f, ev in ((790 - 4 * i + 24 * j, "block.wood.break"), (802 - 4 * i + 24 * j, "block.wood.place")):
            if 799 <= f <= 850:
                near = min(1, (f - 797) / 32)
                cue(f, ev, -27 + 10 * near, rnd.uniform(-.85, .85), rnd.uniform(.82, 1.05), .45)
for f, p in ((812, -.7), (823, .6), (838, -.3), (846, .8)):
    cue(f, rnd.choice(("entity.villager.no", "entity.villager.ambient")), -20, p, rnd.uniform(.9, 1.1), .5)
cue(828, "ambient.cave", -9, 0, .85, .2, cut=3.2, fade=1.6)

# 18 · el vecino
cue(853, "block.chain.step", -19, .3, .8, CELL)
cue(866, WOOD, -24, -.3, .7, CELL)
cue(890, "block.wool.break", -12, 0, .7, CELL)
cue(896, "block.wool.step", -14, 0, .65, CELL)
cue(901, "entity.player.attack.nodamage", -23, 0, .6, CELL)

# 19 · un cacareo arriba, el vecino mira, cae el huevo casi en cámara lenta y corta antes del golpe
cue(910, "entity.chicken.ambient", -14, .3, .95, .4)
cue(917, "item.armor.equip_leather", -19, 0, .9, CELL)
cue(923, "item.armor.equip_leather", -19, 0, 1, CELL)
cue(932, "entity.chicken.egg", -9, 0, 1, .3)
cue(935, "entity.egg.throw", -11, 0, 1.15, .15, to=.35)
cue(944, "item.armor.equip_leather", -21, 0, .8, CELL)
cue(946, "entity.warden.heartbeat", -8, 0, .9)
cue(955, "entity.warden.heartbeat", -6, 0, .85)

m.render()
