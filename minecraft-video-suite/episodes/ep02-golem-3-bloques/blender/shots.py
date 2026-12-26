"""Planos de «La regla de los 3 bloques». Construir y revisar: python tools/mc_shots.py episodes/ep02-golem-3-bloques construir | lamina | borrador"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools/blender"))
from mc_moves import *
from mc_faces import face
import mc_sets

PLANOS = {1: (1, 88, 1), 3: (89, 141, 128), 4: (142, 267, 178), 6: (268, 404, 390), 9: (405, 467, 446), 10: (468, 512, 505),
          11: (513, 555, 542), 12: (556, 593, 580), 13: (594, 662, 646), 15: (663, 705, 681), 17: (706, 745, 739), 18: (746, 779, 763)}

GX, GY = 1.0, 2.28
CERCA, RITMO, LLEGA, ARRIBO = 2.0, .1, 2.28, 364
GIRO, GOLPE = 12, 16
CAMINA = dict(ll=(0, 0, 0), lr=(0, 0, 0), al=(0, 0, 0), ar=(0, 0, 0))
ATRAS = dict(al=(42, 0, 30), ar=(42, 0, -30))
SUELTOS = dict(al=(0, -4, 0), ar=(0, 4, 0))
LADO = (math.pi / 2, 0, -math.pi / 2)
TUMBADO = dict(loc=(1.88, 25.985, .24), rz=-90, pitch=-90, head=(0, 0, 0))
GOLEMS = {}


def casa(b, x, y, w, d, h, wall, roof, post, puerta=None):
    """Casa con la puerta y las ventanas hacia la calle del oeste; puerta es la fila y de la entrada abierta."""
    X, Y = x + w - 1, y + d - 1
    b.fill(x, X, y, Y, 0, 0, "cobblestone")
    b.fill(x, X, y, Y, 1, h - 1, wall)
    for cx in (x, X):
        for cy in (y, Y):
            b.fill(cx, cx, cy, cy, 0, h - 1, post)
    if puerta is None:
        m = y + d // 2
        for z, t in ((0, "spruce_door_bottom"), (1, "spruce_door_top")):
            b.quad([(x - .02, m + 1, z), (x - .02, m, z), (x - .02, m, z + 1), (x - .02, m + 1, z + 1)], t)
    else:
        for cx in range(x, x + 4):
            for z in (0, 1):
                b.c.pop((cx, puerta, z), None)
        for z, t in ((0, "spruce_door_bottom"), (1, "spruce_door_top")):
            b.box((x - 1, puerta + .96, z), (x, puerta + 1.14, z + 1), t)
    for wy in {y + 1, Y - 1} - {puerta}:
        b.quad([(x - .02, wy + 1, 1.5), (x - .02, wy, 1.5), (x - .02, wy, 2.5), (x - .02, wy + 1, 2.5)], "glass_lit")
    for side in (y - .02, Y + 1.02):
        b.quad([(x + w / 2 - .5, side, 1.5), (x + w / 2 + .5, side, 1.5), (x + w / 2 + .5, side, 2.5), (x + w / 2 - .5, side, 2.5)], "glass_lit")
    k, n = 0, (w + 2) / 2
    while k * .5 < n:
        a = k * .5
        b.box((x - 1 + a, y - .6, h - .5 + a), (X + 2 - a, Y + 1.6, h + a), roof)
        if a < n - 1:
            b.box((x + a, y, h - .5 + a), (X + 1 - a, Y + 1, h + a + .01), wall)
        k += 1


def aldea(col):
    rnd = random.Random(21)
    b = Build("set_cruce")
    hill = lambda x, y: max(0, int(max(max(0, y - 46), max(0, abs(x) - 26), max(0, -18 - y)) / 4))
    path = lambda x, y: "path" if (abs(x) <= 1 and -18 < y < 44) or (abs(y) <= 1 and abs(x) < 27) else None
    mc_sets.ground(b, hill, -36, 40, -26, 60, path)
    T, S = ("white_terracotta", "dark_oak_planks", "stripped_oak_log"), ("stone_bricks", "spruce_planks", "slog")
    for x, y, w, d, h, m, p in [(3, 4, 7, 6, 4, T, None), (3, 14, 6, 6, 5, S, None), (3, 24, 7, 7, 5, T, 26), (3, 36, 7, 6, 4, S, None),
                                (13, 4, 6, 6, 5, S, None), (14, -9, 7, 6, 4, T, None), (4, -9, 7, 6, 4, S, None), (22, 5, 6, 6, 4, T, None),
                                (-10, 33, 6, 6, 5, T, None), (-14, 22, 6, 6, 4, S, None), (-17, 8, 6, 6, 4, T, None)]:
        casa(b, x, y, w, d, h, *m, p)
    for x in range(-13, -8):
        for y in range(9, 19):
            b.cube(x, y, -1, "water" if x == -11 else "farmland")
            if x != -11:
                b.cross(x + .5, y + .5, 0, "wheat_stage7", 1)
    for x, y in [(-4, 11), (-6, 20), (-4, 31)]:
        mc_sets.farol(b, x, y)
    for x, y, z in [(-4, 27, 0), (-4, 28, 0), (-4, 27, 1), (11, 5, 0), (11, 6, 0)]:
        b.cube(x, y, z, "hay")
    for x, y in [(-7, 24), (-6, 43), (5, 47), (-18, 30), (-22, 18), (13, 24), (31, 2), (30, -6), (24, 14), (-20, 42), (15, 40), (33, 12)]:
        mc_sets.tree(b, x, y, hill(x, y), rnd.choice((5, 6)))
    ocupado = lambda x, y: path(x, y) or (x, y, 0) in b.c or (x, y, -1) in b.c and b.c[x, y, -1] != "grass" or (-9 < x < 2 and -4 < y < 6) or (x == 2 and 19 < y < 27) or -9 < x < -3
    for _ in range(170):
        x, y = rnd.randrange(-20, 24), rnd.randrange(-8, 42)
        if not ocupado(x, y):
            b.cross(x + .5, y + .5, hill(x, y), rnd.choice(["short_grass"] * 5 + ["dandelion"]))
    return b.done(col, loc=(-.5, -.5, 0))


def tierra_marcada():
    """Tierra del pack con el borde de cada cara más oscuro, para que los bloques apilados se cuenten a simple vista."""
    a = pixels(TX + "block/dirt.png")
    borde = np.ones(a.shape[:2], bool)
    borde[1:-1, 1:-1] = False
    a[borde, :3] *= .5
    material("b_tierra_marcada", save_img("tierra_marcada", a))


def tierra(n, size):
    h = size / 2
    return cube(n, (-h, -h, -h), (h, h, h), "tierra_marcada", "tierra")


def relleno(o, a, b, fuerza):
    """Luz propia del bloque mientras está a la sombra (cuadros a a b), para que conserve el color de la torre."""
    m = o.data.materials[0].copy()
    o.data.materials[0] = m
    p, t = (next(n for n in m.node_tree.nodes if n.type == k) for k in ("BSDF_PRINCIPLED", "TEX_IMAGE"))
    m.node_tree.links.new(t.outputs["Color"], p.inputs["Emission Color"])
    for f, v in ((a, fuerza), (b, 0)):
        p.inputs["Emission Strength"].default_value = v
        p.inputs["Emission Strength"].keyframe_insert("default_value", frame=f)


def torre(n, k=3, desde=None):
    """k bloques de tierra apilados en el cruce; desde: cuadro en que aparece cada uno, siempre a tamaño completo."""
    for z in range(k):
        o = cube(n, (-.5, -.5, z), (.5, .5, z + 1), "tierra_marcada", f"torre{z}")
        if desde:
            vis(o, (desde[z], SHOTS[n][1]))


def amapola(n, size=.5):
    """Amapola en cruz, como el bloque del juego: se ve desde cualquier lado."""
    o = it(n, "poppy", size=size, rel="block/poppy")
    p = it(n, "poppy", size=1, rel="block/poppy")
    p.rotation_euler.z = math.pi / 2
    p.parent = o
    return o, p


def en_mano(c, o, hueso, delante, arriba=.1):
    """Sujeta el tallo a la cara delantera de la mano: con el brazo al frente, la flor queda de pie."""
    c.hold(o, hueso, (0, -delante, arriba), (90, 0, 0))


def punta(c, hueso, f, off=(0, 0, 0)):
    """Posición en el mundo del extremo de un hueso en el cuadro f."""
    bpy.context.scene.frame_set(f)
    a = c.arm.evaluated_get(bpy.context.evaluated_depsgraph_get())
    return a.matrix_world @ a.pose.bones[hueso].tail + Vector(off)


def rojo(c, a, b):
    """Tinte de daño del juego entre los cuadros a y b, solo en este personaje."""
    base = c.meshes[0].material_slots[0].material
    m = base.copy()
    m.name = f"{base.name}@{c.name}"
    nt = m.node_tree
    p, t = (next(n for n in nt.nodes if n.type == k) for k in ("BSDF_PRINCIPLED", "TEX_IMAGE"))
    mix = nt.nodes.new("ShaderNodeMixRGB")
    mix.inputs[2].default_value = (.9, .02, .02, 1)
    nt.links.new(t.outputs["Color"], mix.inputs[1])
    nt.links.new(mix.outputs[0], p.inputs["Base Color"])
    for f, v in ((a - 1, 0), (a, .5), (b + 1, 0)):
        mix.inputs[0].default_value = v
        mix.inputs[0].keyframe_insert("default_value", frame=f)
    for fc in nt.animation_data.action.fcurves:
        for k in fc.keyframe_points:
            k.interpolation = "CONSTANT"
    for o in c.meshes:
        for s in o.material_slots:
            if s.material == base:
                s.material = m


def avanza(n, a, b, x=GX, x0=GX):
    """Golem furioso hacia el jugador, siempre al mismo paso (RITMO bloques por cuadro) desde x0 hasta x. Devuelve los cuadros de las pisadas."""
    y = LLEGA + RITMO * (ARRIBO - a)
    ks = walk(a, a + 12 * math.ceil((b - a) / 12), 24, (x0, y, 0), (x, y - RITMO * 12 * math.ceil((b - a) / 12), 0), amp=38, bob=.07, pitch=8, head=(6, 0, 0))
    for i, (f, k) in enumerate(ks):
        k["rz"] = (6, 0, -6, 0)[i % 4]
    GOLEMS[ch(n, "golem").play(ks, [(a, b, 4)])] = ks
    return [f for f, k in ks[::2]]


def sube(f, z, **k):
    """Salto corto con un bloque debajo; el bloque aparece en f + 7 y pisa en f + 10."""
    return [(f, dict(k, loc=(0, 0, z), pitch=0)), (f + 2, dict(pitch=5, al=(24, -6, 0), ar=(24, 6, 0))), (f + 4, dict(loc=(0, 0, z + .55), pitch=0, al=(-20, -14, 0), ar=(-20, 14, 0), ll=(-8, 0, 0), lr=(6, 0, 0))),
            (f + 6, dict(loc=(0, 0, z + 1.14), al=(-34, -20, 0), ar=(-12, 8, 0))), (f + 8, dict(loc=(0, 0, z + 1.2))), (f + 10, dict(loc=(0, 0, z + 1), pitch=5, al=(8, -10, 0), ar=(8, 10, 0), ll=(0, 0, 0), lr=(0, 0, 0))), (f + 14, dict(pitch=0, **SUELTOS))]


def lateral(n):
    """Encuadre que comparten los cuadros 9, 15 y 16."""
    return (-9, 1.5, 2.62), (0, 1.5, 3.24)


def malentendido():
    # 1 y 2, una sola toma: golpe, caída como tabla y dos toques a la puerta
    v = ch(1, "villager")
    v.cross_arms()
    rojo(v, 1, 10)
    v.play([(1, dict(loc=(2.02, 25.985, 0), rz=-90, pitch=-3, head=(-10, 0, 0))), (7, dict(pitch=-6)), (12, dict(pitch=-13)), (17, dict(pitch=-34, head=(-4, 0, 0))), (21, dict(pitch=-64, loc=(1.94, 25.985, .06))), (24, TUMBADO),
            (26, dict(pitch=-87)), (28, dict(pitch=-90))], [(1, 13, 2)])
    PUNO = dict(loc=(1.055, 26.32, 0), rz=90, pitch=4, al=(16, -6, 0), ar=(-110, 0, -4), ll=(16, 0, 0), lr=(-16, 0, 0), head=(-2, 0, 0))
    p = ch(1, "player")
    p.play([(1, PUNO), (7, dict(pitch=6)), (13, dict(pitch=4)), (27, {}), (31, dict(pitch=0, head=(8, 0, -16))), (35, {}), (39, dict(head=(-2, 0, 14))), (43, dict(loc=(1.055, 26.37, 0), ar=(-104, 0, 14), ll=(4, 0, 0), lr=(-4, 0, 0))), (47, dict(ar=(-98, 0, 18))),
            (51, dict(ar=(-98, 0, 33), pitch=2, head=(4, 0, 12))), (55, dict(ar=(-98, 0, 18), pitch=0)), (59, dict(ar=(-98, 0, 33), pitch=2)), (69, {}), (73, dict(pitch=-3, head=(24, 0, -8))), (88, {})], [(1, 13, 6), (13, 89, 2)])
    ch(1, "golem").play([(1, dict(loc=(-.05, 28.7, 0), rz=180)), (49, {}), (57, dict(head=(0, 0, -24))), (65, {}), (73, dict(head=(0, 0, -52)))], [(1, 89, 4)])
    camera(1, [(1, (1.12, 20.9, 1.0), (1.14, 26, 1.55), 35), (88, (1.24, 21.05, 1.0), (1.26, 26, 1.55), 35)], "LINEAR")

    # 3: clava la mirada, gira el cuerpo y pisa fuerte
    ch(3, "golem").play([(89, dict(loc=(-.05, 28.7, 0), rz=180, head=(0, 0, -52))), (93, dict(head=(4, 0, -88))), (97, dict(rz=150, head=(2, 0, -78), al=(-14, -10, 0), ar=(0, 8, 0), lr=(-20, 0, 0))), (101, dict(rz=112, pitch=-3, head=(-4, 0, -58), al=(-26, -14, 0), ar=(4, 10, 0), lr=(-34, 0, 0))),
                         (105, dict(rz=68, pitch=2, head=(-4, 0, -34), lr=(-22, 0, 0), ll=(8, 0, 0))), (109, dict(rz=30, pitch=11, head=(-4, 0, -14), al=(12, -24, 0), ar=(12, 24, 0), lr=(-12, 0, 0), ll=(14, 0, 0))), (113, dict(pitch=8, head=(2, 0, -18))), (117, dict(pitch=0, al=(-66, -18, 0), ar=(-66, 18, 0), ll=(-36, 0, 0), lr=(4, 0, 0), head=(4, 0, -20))),
                         (121, dict(pitch=15, al=(16, -28, 0), ar=(16, 28, 0), ll=(-12, 0, 0), lr=(14, 0, 0), head=(-6, 0, -20))), (129, dict(pitch=12, head=(4, 0, -20))), (141, {})], [(89, 142, 4)])
    camera(3, tiembla([(f, (-.6 + .002 * (f - 89), 24.4 + .006 * (f - 89), 2.05), (.2, 28.5, 1.98), 46) for f in range(89, 142)], [109, 121], .008, .011), "LINEAR")


def persecucion():
    # 4 y 5, una sola toma: corre, se endereza, saca la tierra de detrás de la espalda y la lanza como moneda
    v = ch(4, "villager")
    v.cross_arms()
    v.play([(142, TUMBADO)])
    run = walk(142, 174, 8, (0, 7.2, 0), (0, 1.3, 0), amp=44, bob=.08, arms=False, rz=0, pitch=17, head=(-13, 0, 0))
    for i, (f, k) in enumerate(run):
        k.update(al=(-58 if i % 4 == 2 else 40 if i % 4 == 0 else -9, -6, 0), ar=(-58 if i % 4 == 0 else 40 if i % 4 == 2 else -9, 6, 0))
        if 154 <= f <= 162:
            k["head"] = (-8, 0, 74)
    paso = walk(176, 192, 16, (0, 1.15, 0), (0, 0, 0), amp=17, bob=.02, arms=False, rz=0, pitch=-3, head=(2, 0, 0), **SUELTOS)
    paso[2][1].update(ar=(30, 0, -14))
    paso[3][1].update(ar=(52, 0, -40))
    paso[4][1].update(ar=(52, 0, -40))
    MANO = dict(ar=(-70, 0, -3))
    tiro = lambda f: [(f - 4, dict(ar=(-58, 0, -3))), (f, dict(ar=(-88, 0, -3))), (f + 4, MANO), (f + 18, dict(ar=(-60, 0, -3))), (f + 22, MANO)]
    p = ch(4, "player")
    p.play(run + paso + [(194, dict(ar=(14, 0, 12), ll=(0, 0, 0), lr=(0, 0, 0), pitch=0, head=(10, 0, 18))), (196, dict(ar=(-34, 0, -10))), (198, MANO)] + tiro(205)[:1] + [(205, dict(ar=(-88, 0, -3), head=(0, 0, 0)))] + tiro(205)[2:] + tiro(233) + [(267, {})], [(176, 268, 2)])
    for f, e in ((142, "asombro"), (174, "parpadeo"), (177, "neutral"), (200, "aburrido"), (205, "mirar_izq"), (224, "aburrido"), (233, "mirar_izq"), (252, "aburrido")):
        face(p, f, e)
    d = tierra(4, .32)
    vis(d, (188, 267))

    def palma(f):
        a = punta(p, "Arm:Right:Lower", f)
        b = p.arm.evaluated_get(bpy.context.evaluated_depsgraph_get())
        e = (a - b.matrix_world @ b.pose.bones["Arm:Right:Lower"].head).normalized()
        return a - e * .1 + Vector((0, e.z, -e.y)) * .3
    keys = []
    for f in range(188, 268):
        t = next((t for t in (205, 233) if t < f < t + 18), None)
        q = palma(t).lerp(palma(t + 18), (f - t) / 18) + Vector((0, 0, 4 * .62 * (f - t) / 18 * (1 - (f - t) / 18))) if t else palma(f)
        keys.append((f, dict(loc=q, rot=(20 * (f - t) if t else 120 * (1 - smooth(f, 192, 198)), 0, 0))))
    move(d, keys)
    pasos = avanza(4, 142, 268, x0=.25)
    y = lambda f: 7.2 - 5.9 * (f - 142) / 32 if f < 174 else max(0, 1.3 - .072 * (f - 174))
    camera(4, tiembla([(f, (.95 - .4 * (f - 142) / 125, m - 7.5 + 1.5 * k + .002 * (f - 142), 1.3 - .05 * k), (.3 - .15 * k, m, 1.55 - .13 * k), 70 - 2 * k) for f in range(142, 268)
                       for m, k in [(sum(y(f + j) for j in range(-12, 13)) / 25, smooth(f, 166, 206))]], pasos, .003, .006), "LINEAR")


def regla():
    # 6, 7 y 8, una sola toma en tres cuartos: la cámara sube un bloque con cada salto y el Golem cruza hasta la torre
    saltos = (274, 316, 355)
    torre(6, desde=[f + 7 for f in saltos])
    p = ch(6, "player")
    p.play([(268, dict(loc=(0, 0, 0), rz=0, head=(0, 0, 0), **SUELTOS))] + sube(saltos[0], 0) + [(292, dict(head=(10, 0, 0))), (298, dict(pitch=2)), (302, dict(pitch=0, head=(0, 0, 0))), (308, dict(head=(0, 0, -40))), (312, dict(head=(0, 0, -78), rz=-26))]
           + sube(saltos[1], 1) + [(350, {})] + sube(saltos[2], 2) + [(372, dict(rz=-24, head=(0, 0, 0))), (376, dict(ATRAS, pitch=-2)), (380, dict(head=(-6, 0, -8)))]
           + [(f, dict(lr=(-20 if i % 2 == 0 else 0, 0, 0))) for i, f in enumerate(range(384, 402, 3))] + [(404, {})], [(268, 405, 2)])
    for f, e in ((268, "neutral"), (376, "aburrido")):
        face(p, f, e)
    pasos = avanza(6, 268, ARRIBO, 0)
    g = next(c for c in GOLEMS if c.name.startswith("C06"))
    g.play(GOLEMS[g] + [(368, dict(CAMINA, loc=(0, LLEGA, 0), rz=0, pitch=4)), (372, dict(pitch=0, head=(-24, 0, 0))), (376, dict(head=(-40, 0, -10)))]
           + [(f, dict(al=(-40, -10, 0), ar=(-88, 10, 0), pitch=-4, head=(-44, 0, -16)) if i % 2 == 0 else dict(al=(-6, -22, 0), ar=(-6, 26, 0), pitch=7, head=(-34, 0, -4))) for i, f in enumerate(range(380, 404, 8))] + [(404, {})], [(268, 405, 4)])
    alza = lambda f: sum(smooth(f, s + 1, s + 15) for s in saltos)
    camera(6, tiembla([(f, (-4.2 + .002 * (f - 268), -5.1, .45 + alza(f)), (-.85 + .002 * (f - 268), .55, 1.2 + alza(f)), 30) for f in range(268, 405)], pasos, .005, .01), "LINEAR")

    # 9: el puño choca con el tercer bloque
    torre(9)
    ch(9, "player").play([(405, dict(loc=(0, .1, 3), rz=180, head=(26, 0, 0), **ATRAS)), (439, {}), (441, dict(loc=(0, .1, 3.04), pitch=-3)), (443, dict(loc=(0, .1, 3), pitch=0)), (453, {}), (459, dict(pitch=14, head=(40, 0, 0))), (467, {})], [(405, 468, 2)])
    ch(9, "golem").play([(405, dict(loc=(0, GY, 0), rz=0, head=(-42, 0, 0), al=(-14, -10, 0))), (419, {}), (423, dict(ar=(20, 0, 0), rz=-10)), (427, dict(ar=(40, 0, 0), pitch=-9, rz=-20, lr=(-16, 0, 0))), (431, dict(ar=(46, 0, 0), pitch=-12, rz=-24)), (435, {}), (437, dict(ar=(-20, 0, 6), pitch=-1, rz=-2, lr=(0, 0, 0))), (438, dict(ar=(-76, 0, 0), pitch=2)),
                         (439, dict(ar=(-121, 0, GOLPE), pitch=6, rz=GIRO, al=(24, -14, 0), head=(-36, 0, -GIRO))), (445, dict(ar=(-120, 0, GOLPE), pitch=5)), (451, {}), (459, dict(head=(-44, 0, -GIRO))), (467, {})], [(405, 435, 4), (439, 451, 6), (451, 468, 4)])
    chips(9, (0, .56, 2.62), 439, ("dirt",), 22, .2, .05, .11, 9, 20, (0, .03, 0), facing=LADO)
    camera(9, [(405, *lateral(9), 35), (467, *[Vector(v) + Vector((.08, 0, 0)) for v in lateral(9)], 35)], "LINEAR")

    # 10: deja pasar la escoba
    torre(10)
    ch(10, "player").play([(468, dict(loc=(0, .16, 3), rz=180, pitch=8, head=(36, 0, 0), **ATRAS)), (478, {}), (482, dict(lr=(-40, 0, 0), pitch=0)), (486, dict(lr=(-84, 0, 0), pitch=-5)), (500, {}), (504, dict(lr=(-92, 0, 0))), (508, dict(lr=(-84, 0, 0))), (512, {})], [(468, 513, 2)])
    ch(10, "golem").play([(468, dict(loc=(0, GY, 0), rz=GIRO, ar=(-70, 0, GOLPE), head=(-40, 0, -GIRO), pitch=0)), (480, dict(ar=(-66, 0, GOLPE))), (488, dict(ar=(-119, 0, GOLPE), pitch=5)), (492, dict(ar=(-117, 0, GOLPE))), (494, {}), (498, dict(ar=(-111, 0, GOLPE), pitch=2)), (502, dict(ar=(-119, 0, GOLPE), pitch=5)), (506, dict(ar=(-117, 0, GOLPE))), (512, {})], [(468, 513, 2)])
    chips(10, (0, .56, 2.6), 488, ("dirt",), 7, .14, .03, .07, 3, 16, (0, .02, 0), facing=LADO)
    chips(10, (0, .56, 2.6), 502, ("dirt",), 2, .08, .02, .06, 5, 10, (0, .02, 0), facing=LADO)
    camera(10, [(468, (-5.6, .6, 3.05), (0, .6, 3.05), 70)])


def burla():
    OFRECE = dict(al=(-64, 0, 34))
    # 11: la saca de detrás de la espalda
    torre(11)
    p = ch(11, "player")
    p.play([(513, dict(loc=(0, .15, 3), rz=180, ar=(0, 4, 0), al=(34, 0, -26), head=(16, 0, 0))), (523, {}), (527, dict(al=(10, -14, 10))), (531, dict(al=(-36, -8, 28))), (535, dict(al=(-70, 0, 34))), (539, OFRECE), (549, dict(pitch=4)), (555, {})], [(513, 556, 2)])
    face(p, 513, "triste")
    for o in (f := amapola(11, .68)):
        vis(o, (523, 555))
    en_mano(p, f[0], "Arm:Left:Lower", .4)
    ch(11, "golem", loc=(0, GY, 0), head=(-46, 0, 0))
    camera(11, [(513, (-2.05, 3.5, 2.45), (.02, .3, 3.95), 28), (555, (-1.98, 3.39, 2.47), (.02, .3, 3.95), 28)], "LINEAR")

    # 12: la flor cae en la palma
    torre(12)
    p = ch(12, "player")
    p.play([(556, dict(loc=(0, .15, 3), rz=180, pitch=4, ar=(0, 4, 0), al=(-82, 0, 0), head=(22, 0, 0))), (564, {}), (568, dict(al=(-76, 0, 0))), (572, dict(al=(-80, 0, 0))), (593, {})], [(556, 594, 2)])
    g = ch(12, "golem")
    PALMA = dict(ar=(-58, 0, 0))
    g.play([(556, dict(loc=(0, GY, 0), rz=0, ar=(-14, 0, 0), head=(-52, 0, 0))), (564, {}), (568, dict(ar=(-34, 0, 0))), (572, dict(ar=(-52, 0, 0))), (576, PALMA), (584, {}), (588, dict(ar=(-54, 0, 0), head=(-40, 0, 10))), (592, PALMA), (593, {})], [(556, 594, 4)])
    a, b = punta(p, "Arm:Left:Lower", 563, (0, 0, .36)), punta(g, "Arm-R:Bend3", 582, (0, .1, .4))
    f = amapola(12, .68)
    move(f[0], [(k, dict(loc=a, rot=(0, 0, 0))) for k in (556, 564)] + [(k, dict(loc=(a.x + (b.x - a.x) * t, a.y + (b.y - a.y) * t + .25 * math.sin(t * math.pi), a.z + (b.z - a.z) * t ** 1.6), rot=(18 * math.sin(t * math.pi * 2), 16 * math.sin(t * math.pi * 3), 400 * t)))
         for k in range(565, 587) for t in [(k - 564) / 22]] + [(593, dict(loc=b, rot=(0, 0, 400)))])
    camera(12, [(556, (-1.7, -1.7, 6.1), (-.05, 1.15, 2.95), 46)])


def resta():
    # 13 y 14, una sola toma: la flor y después los tres bloques, de arriba abajo
    torre(13)
    ch(13, "player").play([(594, dict(loc=(0, .1, 3), rz=180, head=(24, 0, 0), **ATRAS)), (662, {})], [(594, 663, 2)])
    g = ch(13, "golem")
    BAJA = dict(ar=(-22, 6, 0))
    g.play([(594, dict(loc=(0, GY, 0), rz=0, head=(-24, 0, 14), ar=(-58, 0, 0))), (602, dict(ar=(-50, 0, 0), head=(16, 0, 26))), (610, {}), (614, dict(ar=(-34, 4, 0), head=(4, 0, 12))), (618, dict(BAJA, head=(-30, 0, 0))), (630, {}), (634, dict(head=(-22, 0, 0))), (638, dict(head=(-10, 0, 0), pitch=2)), (642, dict(head=(-6, 0, 0), pitch=0)),
            (646, dict(head=(16, 0, 0), pitch=3)), (650, dict(head=(20, 0, 0), pitch=1)), (654, dict(head=(42, 0, 0), pitch=5)), (662, {})], [(594, 663, 4)])
    f = amapola(13, .68)
    en_mano(g, f[0], "Arm-R:Bend3", .45)
    camera(13, [(594, (-5.75, -4.95, 2.2), (-.05, .95, 2.3), 42), (662, (-5.5, -4.7, 2.2), (-.05, .95, 2.3), 42)], "LINEAR")

    # 15 y 16, una sola toma: saca un bloque y se lo pone debajo
    torre(15)
    p = ch(15, "player")
    p.play([(663, dict(loc=(0, .1, 3), rz=180, head=(26, 0, 0), **ATRAS)), (672, {}), (675, dict(ar=(0, 4, 0), pitch=6)), (678, dict(al=(0, -4, 0))), (684, {}), (696, dict(head=(12, 0, 0), pitch=0)), (705, {})], [(663, 684, 3), (684, 706, 6)])
    g = ch(15, "golem")
    g.play([(663, dict(loc=(0, GY, 0), rz=0, ar=(-22, 6, 0), al=(0, 0, 0), head=(40, 0, 0))), (667, dict(al=(26, 0, 0), head=(20, 0, 10))), (671, dict(al=(-30, 0, 0), head=(26, 0, 10))), (675, {}), (679, dict(head=(-20, 0, 0))), (683, {}),
            (685, dict(pitch=9, al=(-20, 0, 0), head=(34, 0, 0))), (687, dict(pitch=12, al=(-12, 0, 0))), (689, dict(loc=(0, GY - .04, .45), pitch=0, al=(-10, -6, 0), ar=(-34, 6, 0), ll=(-6, 0, 0), lr=(6, 0, 0))), (691, dict(loc=(0, GY - .1, 1.0), al=(0, -10, 0))), (693, dict(loc=(0, GY - .18, 1.2))), (695, dict(loc=(0, GY - .24, 1.16))),
            (697, dict(loc=(0, CERCA, 1), pitch=5, ll=(0, 0, 0), lr=(0, 0, 0), ar=(-22, 6, 0), head=(-4, 0, 0))), (701, dict(pitch=0, head=(-20, 0, 0))), (705, {})], [(663, 683, 4), (683, 697, 2), (697, 706, 4)])
    f = amapola(15, .68)
    en_mano(g, f[0], "Arm-R:Bend3", .45)
    b = tierra(15, 1)
    vis(b, (669, 705))
    relleno(b, 689, 693, .45)
    keys, pie = [], Vector((0, CERCA, .5))
    for f in range(669, 706):
        m = punta(g, "Arm-L:Bend3", min(f, 688), (.02, -.42, .12))
        m = Vector((m.x, max(1.04, m.y), max(.5, m.z)))
        t = smooth(f, 690, 694)
        keys.append((f, dict(loc=m.lerp(pie, t))))
    move(b, keys)
    chips(15, (-.4, CERCA, 1.02), 697, ("dirt",), 8, .3, .05, .08, 4, 15, (-.01, 0, 0), facing=LADO)
    alza = lambda f: smooth(f, 688, 702)
    camera(15, [(f, a + Vector((.0008 * (f - 663), 0, alza(f))), m + Vector((0, 0, alza(f))), 35) for f in range(663, 706) for a, m in [map(Vector, lateral(15))]], "LINEAR")

    # 17: tres para abajo, uno para arriba
    torre(17)
    p = ch(17, "player")
    p.play([(706, dict(loc=(0, .1, 3), rz=-90, head=(0, 0, -26), **SUELTOS)), (712, {}), (715, dict(head=(16, 0, 0))), (718, dict(head=(10, 0, 0))), (721, dict(head=(28, 0, 0))), (724, dict(head=(22, 0, 0))), (727, dict(head=(40, 0, 0))), (730, {}), (733, dict(head=(4, 0, -4))), (736, dict(head=(-8, 0, -6), pitch=-7, al=(-14, -26, 0), ar=(-14, 26, 0))), (745, {})], [(706, 736, 3), (736, 746, 6)])
    for k, e in ((706, "mirar_izq"), (714, "neutral"), (732, "parpadeo"), (735, "asombro")):
        face(p, k, e)
    camera(17, [(706, (-4.5, .1, 4.44), (0, .1, 4.56), 70)])

    # 18: el mismo golpe, un bloque más arriba; esta vez llega, y el Golem lo lanza por los aires
    torre(18)
    cube(18, (-.5, CERCA - .5, 0), (.5, CERCA + .5, 1), "tierra_marcada", "bloque_golem")
    p = ch(18, "player")
    p.play([(746, dict(loc=(0, .22, 3), rz=180, head=(4, 0, 0), **SUELTOS)), (761, {}), (762, dict(loc=(0, .19, 3.02), pitch=-9, head=(18, 0, 0), al=(-34, -16, 0), ar=(-34, 16, 0))), (765, dict(loc=(0, .16, 3.05), pitch=-13)),
            (767, dict(loc=(0, .16, 3.5), pitch=-20, head=(10, 0, 0), al=(-60, -30, 0), ar=(-60, 30, 0), ll=(-8, 0, 0), lr=(4, 0, 0))), (771, dict(loc=(0, .22, 4.15), pitch=-30, al=(-90, -40, 0), ar=(-96, 40, 0), ll=(4, 0, 0), lr=(-6, 0, 0))),
            (775, dict(loc=(0, .3, 4.7), pitch=-41, ll=(-4, 0, 0), lr=(6, 0, 0))), (779, dict(loc=(0, .38, 5.1), pitch=-52, ll=(4, 0, 0), lr=(-4, 0, 0)))], [(746, 761, 6), (765, 780, 2)])
    for k, e in ((746, "asombro"), (762, "golpe")):
        face(p, k, e)
    rojo(p, 762, 779)
    g = ch(18, "golem")
    g.play([(746, dict(loc=(0, CERCA, 1), rz=0, head=(-16, 0, 0), ar=(0, 0, 0), al=(-14, -10, 0))), (751, dict(ar=(52, 0, 0), pitch=-9, rz=-16)), (755, dict(ar=(72, 0, 0), pitch=-13, rz=-26, lr=(-14, 0, 0))), (758, {}), (760, dict(ar=(-30, 0, 6), pitch=-2, rz=-4, lr=(0, 0, 0))),
            (761, dict(ar=(-76, 0, 0), pitch=2, rz=-8)), (762, dict(ar=(-127, 0, GOLPE), pitch=7, rz=GIRO, al=(26, -14, 0), head=(-14, 0, -GIRO))), (765, dict(ar=(-130, 0, GOLPE), pitch=8)), (769, dict(ar=(-150, 0, GOLPE), pitch=4, head=(-34, 0, -GIRO))), (779, dict(ar=(-154, 0, GOLPE), head=(-40, 0, -GIRO)))], [(746, 780, 1)])
    f = amapola(18, .68)
    en_mano(g, f[0], "Arm-R:Bend3", .45)
    camera(18, tiembla([(f, (-8, 1.1 - .006 * (f - 746), 3.75), (0, 1.06 - .006 * (f - 746), 3.95), 35) for f in range(746, 780)], [762], .012, .012), "LINEAR")


begin(PLANOS, exterior=(1, 779), lugares=((aldea, "ALDEA", (1, 779)),))
tierra_marcada()
malentendido()
persecucion()
regla()
burla()
resta()
finish(__file__)
