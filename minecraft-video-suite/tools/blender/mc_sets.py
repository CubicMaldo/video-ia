"""Lugares aprobados en test-1.0-mc: pradera, aldea, sala de comercio y sus piezas (árbol, casa, farol, terreno, flora)."""
from mc_lib import *


def tree(b, x, y, z, h=5):
    b.fill(x - 2, x + 2, y - 2, y + 2, z + h - 2, z + h - 1, "leaves")
    b.fill(x - 1, x + 1, y - 1, y + 1, z + h, z + h + 1, "leaves")
    b.fill(x, x, y, y, z, z + h - 1, "log")


def ground(b, hill, x0, x1, y0, y1, skip=lambda x, y: None):
    for x in range(x0, x1):
        for y in range(y0, y1):
            h = hill(x, y)
            for z in range(max(-2, h - 3), h):
                b.cube(x, y, z, "dirt" if z < h - 1 else skip(x, y) or "grass")


def flora(b, hill, x0, x1, y0, y1, rnd, n, free):
    for _ in range(n):
        x, y = rnd.randrange(x0, x1), rnd.randrange(y0, y1)
        if free(x, y):
            b.cross(x + .5, y + .5, hill(x, y), rnd.choice(["short_grass"] * 5 + ["poppy", "dandelion"]))


def meadow(col):
    rnd = random.Random(4)
    b = Build("set_pradera")

    def hill(x, y):
        k = max(0, y - 14) / 13 + max(0, abs(x) - 14) / 13
        return max(0, int(k * (1 + .4 * math.sin(x * .15 + 1) * math.cos(y * .1))))
    ground(b, hill, -36, 36, -10, 58)
    for x, y in [(-7, 13), (6, 17), (-13, 22), (13, 12), (2, 31), (-4, 40), (17, 26), (-20, 12), (9, 38)]:
        tree(b, x, y, hill(x, y), rnd.choice((5, 6)))
    flora(b, hill, -14, 14, -3, 30, rnd, 130, lambda x, y: abs(x) > 1 or y > 3)
    return b.done(col)


def house(b, x, y, w, d, h=4, wall="oak_planks", roof="spruce_planks"):
    X, Y = x + w - 1, y + d - 1
    b.fill(x, X, y, Y, 0, 0, "cobblestone")
    b.fill(x, X, y, Y, 1, h - 1, wall)
    for cx in (x, X):
        for cy in (y, Y):
            b.fill(cx, cx, cy, cy, 0, h - 1, "log")
    m = x + w // 2
    for z, t in ((0, "spruce_door_bottom"), (1, "spruce_door_top")):
        b.quad([(m, y - .02, z), (m + 1, y - .02, z), (m + 1, y - .02, z + 1), (m, y - .02, z + 1)], t)
    for wx in {x + 1, X - 1} - {m}:
        b.quad([(wx, y - .02, 1.5), (wx + 1, y - .02, 1.5), (wx + 1, y - .02, 2.5), (wx, y - .02, 2.5)], "glass_lit")
    for side, sx in ((x - .02, x), (X + 1.02, X)):
        q = [(side, y + d / 2 - .5, 1.5), (side, y + d / 2 + .5, 1.5), (side, y + d / 2 + .5, 2.5), (side, y + d / 2 - .5, 2.5)]
        b.quad(q, "glass_lit")
    n = (w + 2) / 2
    k = 0
    while k * .5 < n:
        a = k * .5
        b.box((x - 1 + a, y - .6, h - .5 + k * .5), (X + 2 - a, Y + 1.6, h + k * .5), roof)
        if k * .5 < n - 1:
            b.box((x + a, y, h - .5 + k * .5), (X + 1 - a, Y + 1, h + k * .5 + .01), wall)
        k += 1


def lantern(b, x, y, z):
    b.box((x - .19, y - .19, z), (x + .19, y + .19, z + .44), "#FFC65C")
    b.box((x - .12, y - .12, z + .44), (x + .12, y + .12, z + .56), "#3A3F4A")


def farol(b, x, y, z=0):
    """Farol de aldea con piezas del juego: dos vallas y una lámpara de redstone encendida."""
    b.box((x + .375, y + .375, z), (x + .625, y + .625, z + 2), "dark_oak_planks")
    b.cube(x, y, z + 2, "redstone_lamp_on")
    nt = block_mat("redstone_lamp_on").node_tree
    p, t = (next(n for n in nt.nodes if n.type == k) for k in ("BSDF_PRINCIPLED", "TEX_IMAGE"))
    nt.links.new(t.outputs["Color"], p.inputs["Emission Color"])
    p.inputs["Emission Strength"].default_value = .8


def village(col):
    rnd = random.Random(8)
    b = Build("set_aldea")
    hill = lambda x, y: max(0, int((y - 34) / 5 + max(0, abs(x) - 20) / 5)) if y > 34 or abs(x) > 20 else 0
    path = lambda x, y: "path" if (abs(x) <= 1 and -14 < y < 30) or (3 <= y <= 5 and abs(x) < 28) else None
    ground(b, hill, -34, 34, -16, 56, path)
    for a in [(-10, 8, 7, 6), (5, 8, 6, 6), (-9, 18, 6, 6, 5), (5, 18, 7, 6, 4, "cobblestone"), (-19, 9, 6, 5), (14, 9, 7, 6, 5), (4, -6, 5, 5, 4)]:
        house(b, *a)
    for x in range(-9, -3):
        for y in range(-7, -1):
            if x == -6:
                b.cube(x, y, -1, "water")
            else:
                b.cube(x, y, -1, "farmland")
                b.cross(x + .5, y + .5, 0, "wheat_stage7", 1)
    for x, y in [(3, 7), (-3, 7), (2, 16), (-3, 16)]:
        b.box((x + .38, y + .38, 0), (x + .62, y + .62, 2), "spruce_log")
        lantern(b, x + .5, y + .5, 2)
    for x, y, z in [(-3, -2, 0), (-3, -3, 0), (-3, -2, 1), (12, 7, 0), (12, 8, 0), (11, 8, 0)]:
        b.cube(x, y, z, "hay")
    b.fill(-1, 1, 30, 32, 0, 0, "cobblestone")
    b.fill(-1, 1, 30, 32, 4, 4, "spruce_planks")
    for x in (-1, 1):
        b.fill(x, x, 31, 31, 1, 3, "slog")
    b.box((.2, 31.2, 2.6), (.8, 31.8, 3.4), "#F2B93B")
    b.box((.1, 31.1, 2.45), (.9, 31.9, 2.6), "#DB9A25")
    b.box((.42, 31.42, 3.4), (.58, 31.58, 4), "spruce_log")
    for x, y in [(-16, 24), (12, 27), (-5, 36), (6, 40), (21, 20), (-24, 16), (17, 38), (-14, 44)]:
        tree(b, x, y, hill(x, y), 6)
    busy = lambda x, y: path(x, y) or (-10 < x < -2 and -8 < y < 0)
    flora(b, hill, -20, 20, -10, 34, rnd, 130, lambda x, y: not busy(x, y) and (x, y, 0) not in b.c)
    return b.done(col)


CELLS = [(x, z) for z in (-4, 0, 4, 8) for x in range(-8, 9, 2)]


def hall(col):
    b = Build("set_sala")
    b.fill(-12, 12, 0, 0, -5, 12, "stone_bricks")
    b.fill(-12, 12, 1, 1, -5, 12, "deepslate_bricks")
    for x, z in CELLS:
        for k in range(3):
            b.c.pop((x, 0, z + k), None)
        b.cube(x, 0, z - 1, "polished_andesite")
        if (x, z) == (-2, 0):
            b.cube(x, -1, z, "table")
    for z in (-4, 0, 4, 8):
        b.fill(-12, 12, -3, -1, z - 1, z - 1, "spruce_planks")
        for x in range(-9, 10, 2):
            b.fill(x, x, 0, 0, z, z + 2, "slog")
            if x % 4 == 1 and x != 1:
                b.box((x + .44, -.4, z + 2.55), (x + .56, 0, z + 2.67), "spruce_log")
                lantern(b, x + .5, -.3, z + 2)
    for z in (1, 2):
        b.c.pop((-1, 0, z), None)
        b.box((-1, 0, z), (0, .1, z + 1), "slog")
        for y in (.2, .76):
            b.box((-.53, y, z), (-.47, y + .06, z + 1), "#7E8590")
    b.fill(-13, 13, -30, 1, -6, -6, "polished_andesite")
    b.fill(-13, -13, -30, 1, -5, 13, "stone_bricks")
    b.fill(13, 13, -30, 1, -5, 13, "stone_bricks")
    b.fill(-13, 13, -30, 1, 13, 13, "deepslate_bricks")
    return b.done(col, loc=(-.5, -.5, 0))
