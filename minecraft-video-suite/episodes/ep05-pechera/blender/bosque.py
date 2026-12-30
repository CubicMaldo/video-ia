"""Bosque de coral: la llegada al charco (3), el campamento (4) y el claro del otro Blub (10)."""
from comun import *

BAJOS = dict(al=(0, -5, 0), ar=(0, 5, 0))
NORMAL = dict(body=(0, 0, 0), s_head=(1, 1, 1), left_ear=(0, 0, 0), right_ear=(0, 0, 0), **{f"{a}_{b}_leg": (0, 0, 0) for a in ("front", "back") for b in ("left", "right")})
POLVO = ("#F2A3A0", "#D9706F")


def pisa(x, y, z, rz, g=0, atras=0, delante=0, baja=0, **k):
    """Steve con el pie izquierdo clavado en (x, y, z) y el torso inclinado g grados. atras: grados que esa pierna queda detrás de la cadera; delante: los que se adelanta la derecha, `baja` bloques más larga."""
    t, a, p = (math.radians(v) for v in (rz, atras, g))
    d = .7 * (math.sin(a) - math.sin(p))
    return dict(dict(loc=(x + d * math.sin(t), y - d * math.cos(t), z + .7 * (math.cos(a) - math.cos(p))), rz=rz, pitch=g, lado=0, ll=(atras - g, 0, 0), lr=(-delante - g, 0, 0, 0, 0, -baja)), **k)


def vuelo(f0, f1, a, b, h):
    """Dónde está en cada cuadro quien salta de a hasta b, `h` bloques por encima de la recta."""
    a, b = Vector(a), Vector(b)
    return [(f, a.lerp(b, t) + Vector((0, 0, 4 * h * t * (1 - t)))) for f in range(f0, f1 + 1) for t in [(f - f0) / (f1 - f0)]]


def puno(p, lado, f):
    """Dónde está el puño de Steve ("Left" o "Right") en el cuadro f."""
    raiz, brazo, h = {(c.data_path, c.array_index): c for c in p.root.animation_data.action.fcurves}, {(c.data_path, c.array_index): c for c in p.arm.animation_data.action.fcurves}, f"Arm:{lado}:Upper"
    lee = lambda cs, via, n: [cs[via, i].evaluate(f) for i in range(n)]
    M, R = Matrix.Translation(lee(raiz, "location", 3)) @ Euler(lee(raiz, "rotation_euler", 3)).to_matrix().to_4x4() @ Matrix.Scale(p.root.scale.x, 4), p.arm.data.bones[h].matrix_local
    giro = Matrix.Translation(lee(brazo, f'pose.bones["{h}"].location', 3)) @ Quaternion(lee(brazo, f'pose.bones["{h}"].rotation_quaternion', 4)).to_matrix().to_4x4()
    return M @ p.arm.matrix_parent_inverse @ p.arm.matrix_basis @ R @ giro @ R.inverted() @ p.arm.data.bones[f"Arm:{lado}:Lower"].tail_local


def c03():
    """Cuadros 6 a 9: llegan, Frijol se baña, Steve presume de armadura, mete un pie y se quema."""
    e = BOSQUE.pon(3, (-284, 100, -53), 90, claro=((.3, -.5, 2.6), (.5, -4, 2.6), (.5, -8, 2.6), (.5, -12, 2.6), (.8, -16, 2.6)))
    p, _ = steve(3)
    O, A, W = (.6, .12, 0), (.7, -1, 1), (.55, -.85, 1)
    mira = lambda f: (va(f, (267, 10), (297, 10), (321, -8), (367, -4)), 0, va(f, (267, 28), (293, 28), (315, 0), (367, -14)))
    brazos = {297: dict(al=(-36, -52, 0), ar=(-36, 52, 0)), 302: dict(al=(-12, -30, 0), ar=(-12, 30, 0), pitch=9)}
    llega = [(f, dict(dict(k, head=mira(f)), **brazos.get(f if f < 321 else f - 30, {}))) for f, k in carrera(267, 367, (.9, -7.5), W[:2], e, T=20, rz=360 + hacia((.9, -7.5), W), pitch=-3)]
    presume = [(377, pisa(*W, 180, -2, head=(8, 0, -34), **BAJOS)), (401, {}), (409, dict(head=(8, 0, -14))), (416, {}), (421, pisa(*W, 188, -14, al=(-96, -18, 0), ar=(-118, 14, 0), head=(-2, 0, 0))), (429, {}), (439, pisa(*W, 164, 3, head=(18, 0, 0), **BAJOS)), (451, {}),
               (460, pisa(*W, 112, 6, al=(12, -34, 0), ar=(-40, -10, 0), head=(26, 0, 0)))] + [(465 + 4 * i, dict(ar=(-(78, 52)[i % 2], -(36, 20)[i % 2], 0))) for i in range(5)] + [(487, pisa(*W, 138, -9, al=(22, -44, 0), ar=(22, 44, 0), head=(-4, 0, 18))), (499, {}),
               (504, pisa(.6, -.6, 1, 168, 6, 18, 26, al=(-10, -30, 0), ar=(-10, 30, 0), head=(20, 0, 0))), (508, dict(loc=(.6, -.18, .72), pitch=2, ll=(-6, 0, 0), lr=(-30, 0, 0), al=(-20, -60, 0), ar=(-20, 60, 0))), (513, pisa(*O, 168, 14, al=(-30, -34, 0), ar=(-30, 34, 0), head=(12, 0, 0)))]
    pie = [(520, pisa(*O, 165, -4, al=(-10, -48, 0), ar=(-10, 48, 0), head=(18, 0, 0))), (525, pisa(*O, 165, -11, 5, 56, al=(-18, -66, 0), ar=(-18, 66, 0), head=(24, 0, 0))), (530, {}), (535, pisa(*O, 165, -7, 43, 10, .08, al=(8, -62, 0), ar=(-34, 58, 0), head=(26, 0, 0))), (541, {})]
    quema = pisa(*O, 165, -16, 39, 13, .1, al=(-70, -76, 0), ar=(-70, 76, 0), head=(-18, 0, 0))
    salto = [(544, quema), (546, {})] + [(f, dict(dict(loc=q), **(dict(pitch=-10, lr=(-96, 0, 0), ll=(-34, 0, 0), al=(-156, -30, 0), ar=(-150, 30, 0), head=(-6, 0, 0)) if f == 551 else {}))) for f, q in vuelo(547, 558, quema["loc"], A, .62)]
    cojo = lambda rz, g=10, **k: pisa(*A, rz, g, **dict(dict(lr=(-84, 0, 0), al=(-66, 16, 0), ar=(-74, -16, 0), head=(22, 0, 0)), **k))
    soba = [(558, cojo(165, 16, al=(-60, -50, 0), ar=(-60, 50, 0), head=(4, 0, 0))), (563, cojo(158)), (565, {}), (572, cojo(140)), (575, {}), (582, cojo(120)), (586, {}), (592, pisa(*A, 108, 2, head=(10, 0, 30), **BAJOS)), (599, dict(head=(6, 0, 50))), (610, {}),
            (618, pisa(*A, 58, 5, ar=(-72, -32, 0), al=(0, -5, 0), head=(28, 0, 0))), (626, {}), (635, pisa(*A, 13, 0, head=(0, 0, 0), **BAJOS)), (644, {}), (649, dict(al=(-26, -40, 0), ar=(-26, 40, 0), head=(2, 8, 0))), (657, {}), (664, dict(BAJOS, head=(4, 0, 0))), (669, {})]
    actua(p, llega + presume + pie + salto + soba, ritmo(3, (267, 395), (413, 443), (457, 490), (500, 593)))
    bota(p, 296, 303, .24)
    bota(p, 326, 333, .24)
    bota(p, 565, 572, .15)
    bota(p, 575, 582, .12)
    for f, c in ((337, "parpadeo"), (340, "neutral"), (417, "parpadeo"), (429, "sorpresa"), (451, "neutral"), (485, "feliz"), (542, "golpe"), (549, "asombro"), (559, "golpe"), (586, "triste"), (599, "neutral"), (631, "parpadeo"), (635, "aburrido")):
        face(p, f, c)
    rojo(p, (542, 551))
    b, N, D = blub(3), (1.65, -.92, 1), (1.7, 2.3, -.3)
    flota = [(f, dict(NORMAL, loc=(va(f, (417, 1.7), (513, 1.6), (669, 1.25)), va(f, (417, 2.3), (461, 2.7), (669, 2.5)), va(f, (417, -.3), (422, -.6), (433, .14), (443, .0), (453, .05)) + .035 * math.sin((f - 453) * .12) * smooth(f, 448, 474)), pitch=-90 + 4 * math.sin(f * .09), roll=0, rz=va(f, (417, 180), (461, 196), (669, 262)), tapa=(va(f, (451, 0), (459, -13), (472, -13), (479, 0)), 0, 0),
                           front_left_leg=(14 * math.sin(f * .15), 0, 0), front_right_leg=(14 * math.sin(f * .15 + 2), 0, 0), back_left_leg=(16 * math.sin(f * .15 + 4), 0, 0), back_right_leg=(16 * math.sin(f * .15 + 1), 0, 0))) for f in range(417, 670, 2)]
    b.play(mezcla(brincos(267, 13, (-.35, -6.9, 3), (-.1, -5.9, 2), (.3, -4.9, 2), (.8, -4, 2), (1.25, -3, 1), (1.55, -2, 1), N, rz=170), clip("blub", "flapping", 347, 361, 1.6), [(347, dict(loc=N, rz=180)), (365, dict(rz=180, tapa=(0, 0, 0))), (377, dict(rz=250)), (381, dict(tapa=(-15, 0, 0))), (387, dict(tapa=(0, 0, 0), rz=250)),
                  (394, dict(rz=180, pitch=0)), (399, dict(pitch=9, s_head=(1.07, 1.07, .86))), (402, {})], [(f, dict(loc=q, pitch=va(f, (402, 9), (404, 9), (416, -90)), s_head=(1, 1, 1), left_ear=(-40, 0, 0), right_ear=(-40, 0, 0))) for f, q in vuelo(403, 416, N, D, .8)], flota), ritmo(3, (267, 479)))
    camera(3, [(267, (1.7, -11.4, 7.4), (.2, -2, 1.6), 24), (389, (2, -6.6, 5.6), (0, 1, .3), 25), (442, (1.9, -4.7, 4.7), (.9, .9, .7), 26), (500, (2.1, -4.1, 4.1), (.9, .7, .8), 26), (535, (3.2, -1.9, 2.8), (.5, .3, .95), 26), (544, (3.25, -2.2, 2.85), (.5, .2, 1.05), 26), (557, (3.1, -4.1, 3.4), (.4, -.4, 1.75), 26), (580, (2.2, -4.9, 3.2), (.35, -.3, 1.75), 30),
               (604, (1.1, -5, 3), (.2, -.2, 1.75), 32), (669, (1, -4.7, 3), (.2, -.2, 1.8), 32)])
    gotas(3, (1.7, 2.3, -.05), 416, 90, .1, .21, 31, 30, talla=4.5)
    gotas(3, (1.7, 2.5, -.05), 430, 18, .05, .09, 32, 18, talla=1.8)
    gotas(3, (.75, .8, -.05), 535, 9, .03, .06, 33, 14, talla=1.5)
    gotas(3, (.8, .8, -.05), 546, 40, .06, .13, 34, 22)
    for f in (487, 585, 640):
        gotas(3, (1.6, 2.6, -.05), f, 5, .03, .05, f, 14, talla=1.5)


def c04():
    """Cuadros 10 y 11: Steve se mete en los barriles; Frijol encuentra el cofre sentándose encima."""
    e = CAMPO.pon(4, (188, 97, -292), 0, claro=((0, -1, 3), (0, -5, 2)))
    p, _ = steve(4)
    for i, (c, f, g) in enumerate((((2, 0, 0), 714, 761), ((1, 0, -1), 781, 853))):
        for abierto in (False, True):
            o = utileria(4, {(0, 0, 0): f"minecraft:barrel[facing=up,open={str(abierto).lower()}]"}, f"barril{i}{abierto}", (c[0], -c[2], e.alto(c[0], -c[2])))
            vis(o, *([(f, g - 1)] if abierto else [(670, f - 1), (g, 1030)]))
    A, B, C, X = (1.08, 0, 0), (.38, .02, 0), (-.6, -1, 0), (-1.5, -1.4, -.45)
    buzo = lambda g, atras, abre=0, alto=1.27, **k: dict(dict(loc=(B[0] + .1 * .68 - .7 * math.sin(math.radians(g)) * .68, B[1] + .1 * .73 - .7 * math.sin(math.radians(g)) * .73, alto - .7 * math.cos(math.radians(g))), rz=137, pitch=g, lado=0, ll=(atras + abre - g, 0, 0), lr=(atras - abre - g, 0, 0), al=(-164, 8, 0), ar=(-164, -8, 0), head=(0, 0, 0)), **k)
    uno = carrera(670, 700, (.2, -2.6), A[:2], e, T=15, pitch=5) + [(707, pisa(*A, 90, 4, al=(-50, 0, 0), ar=(-50, 0, 0), head=(16, 0, 0))), (714, pisa(*A, 90, 14, al=(-88, 6, 0), ar=(-88, -6, 0), head=(14, 0, 0))), (721, pisa(*A, 90, 40, al=(-70, 0, 0), ar=(-70, 0, 0), head=(18, 0, 0)))] + [
        (726 + 4 * i, dict(pisa(*A, 90 + (6, -6)[i % 2], (44, 38)[i % 2]), al=(-(38, 92)[i % 2], 0, 0), ar=(-(92, 38)[i % 2], 0, 0))) for i in range(4)] + [(746, pisa(*A, 90, 40, al=(-66, 0, 0), ar=(-66, 0, 0), head=(26, 0, 0))), (752, {}), (760, pisa(*A, 112, -3, al=(-24, -36, 0), ar=(-24, 36, 0), head=(0, 6, -16))), (765, dict(BAJOS, head=(8, 0, 20)))]
    dos = [(776, pisa(*B, 137, 4, al=(-40, 0, 0), ar=(-40, 0, 0), head=(14, 0, 0))), (781, pisa(*B, 137, 16, al=(-92, 6, 0), ar=(-92, -6, 0), head=(12, 0, 0))), (786, pisa(*B, 137, 8, al=(-70, 0, 0), ar=(-70, 0, 0), head=(20, 0, 0))), (792, buzo(98, 60)), (796, buzo(116, 74, 12))] + [
        (800 + 3 * i, buzo((112, 118)[i % 2], 76, (-22, 22)[i % 2])) for i in range(7)] + [(822, buzo(115, 78, 6)), (830, buzo(115, 78, 6)), (837, buzo(84, 48, 0)), (842, pisa(*B, 137, 34, al=(-60, -10, 0), ar=(-60, 10, 0), head=(-10, 0, 0))), (848, pisa(*B, 120, -4, head=(0, 0, -30), **BAJOS)), (859, pisa(*B, -44, 0, head=(8, 0, -10), **BAJOS)), (867, {})]
    llega = carrera(867, 882, B[:2], C[:2], e, T=12, pitch=6)
    alza = [(887, pisa(*C, -66, 34, al=(-66, 6, 0), ar=(-66, -6, 0), head=(6, 0, 0))), (891, {}), (898, pisa(*C, -66, -7, al=(-84, 6, 0), ar=(-84, -6, 0), head=(12, 0, 0))), (906, {}), (914, pisa(*C, -6, 30, al=(-62, 6, 0), ar=(-62, -6, 0), head=(8, 0, 0))), (917, dict(al=(-54, -10, 0), ar=(-54, 10, 0))),
            (924, pisa(*C, -66, 24, al=(-12, -8, 0), ar=(-74, 0, 0), head=(14, 0, 0))), (929, dict(ar=(-104, 8, 0))), (934, pisa(*C, -66, 38, al=(-60, -10, 0), ar=(-76, 4, 0), head=(10, 0, 0))), (939, {})]
    lee = [(943, dict(ar=(-68, 4, 0), pitch=41)), (953, pisa(*C, -58, 0, al=(-20, -14, 0), ar=(-84, 0, 0), head=(16, 0, -6))), (957, {}), (966, pisa(*C, -25, -3, al=(-84, 8, 0), ar=(-84, -8, 0), head=(14, 0, 0))), (971, {}), (978, dict(head=(14, 17, 0))), (985, {})]
    gira = [(989, dict(al=(-68, 8, 0), ar=(-102, -8, 0), head=(14, 8, 0))), (993, dict(al=(-96, 8, 0), ar=(-74, -8, 0))), (998, dict(al=(-70, 8, 0), ar=(-100, -8, 0), head=(14, -4, 0))), (1003, dict(al=(-86, 8, 0), ar=(-86, -8, 0), head=(16, 0, 0))), (1008, dict(head=(16, 0, 9))), (1015, dict(head=(18, 0, -8))), (1019, {}), (1024, dict(head=(-2, 0, 8))), (1030, {})]
    actua(p, uno + dos + llega + alza + lee + gira, ritmo(4, (670, 739), (765, 852), (855, 971), (985, 1006)))
    clava(p, 760, 781, [("Right", 765, 769), ("Left", 768, 772), ("Right", 772, 776)])
    for f, c in ((749, "parpadeo"), (752, "aburrido"), (765, "neutral"), (837, "sorpresa"), (861, "un_ojo"), (874, "neutral"), (929, "sorpresa"), (954, "neutral"), (976, "un_ojo"), (1000, "neutral"), (1022, "aburrido")):
        face(p, f, c)
    b, S, T = blub(4), (-1.5, -1.4, .43), (-.2, -1.6, 0)
    en = lambda g, d, z: (C[0] + d * math.sin(math.radians(g)), C[1] - d * math.cos(math.radians(g)), z)
    lleva = [(f, dict(loc=(*(S[i] + (en(-66, .72, 0)[i] - S[i]) * smooth(f, 888, 898) for i in (0, 1)), va(f, (888, S[2]), (898, 1.02)) + .02 * math.sin(f)), rz=20)) for f in range(888, 906)] + [(f, dict(loc=en(va(f, (906, -66), (914, -6)), va(f, (906, .72), (914, .8)), va(f, (906, 1.02), (914, .34))), rz=20 + va(f, (906, 0), (914, 60)))) for f in range(906, 915)]
    cuelga = [(894 + 3 * i, {f"{a}_{l}_leg": ((-34, 30)[(i + (l == "left")) % 2], 0, 0) for a in ("front", "back") for l in ("left", "right")}) for i in range(6)]
    suelo = en(-6, .8, 0)
    b.play(mezcla(brincos(670, 13, (-.4, -3.2, 0), (-.3, -2.4, 0), T, rz=170), [(700, dict(loc=T, rz=137, roll=0)), (724, dict(roll=0)), (730, dict(roll=13)), (746, {}), (751, dict(roll=0, tapa=(0, 0, 0)))], clip("blub", "flapping", 731, 749, 1.4), [(759, dict(tapa=(-34, 0, 0), pitch=-8)), (769, {}), (773, dict(tapa=(0, 0, 0), pitch=0, rz=137))],
                  brincos(776, 12, T, (-.62, -1.75, 0), rz=137), [(790, {}), (798, dict(rz=280, pitch=0)), (801, dict(pitch=10)), (808, {}), (810, dict(pitch=0))], brinco(810, 822, (-.62, -1.75, 0), S, .5, (-80, 20)), clip("blub", "sitting", 824, 833), clip("blub", "flapping", 833, 860, 1.3), [(887, dict(loc=S, rz=20))], [(888, NORMAL)], lleva, cuelga, [(918, dict(NORMAL, loc=suelo, rz=80)), (920, dict(rz=80, pitch=0))],
                  brincos(921, 9, suelo, (-1.25, -2.6, 0), (-1.95, -2.5, 0), rz=80), [(971, dict(loc=(-1.95, -2.5, 0), rz=-85)), (987, dict(rz=20))]), ritmo(4, (670, 701), (774, 836), (886, 967)))
    c = mob(4, "cofre", "copper_oxidized")
    c.play([(670, dict(loc=X, rz=10, tapa=(0, 0, 0))), (820, {}), (822, dict(tapa=(2, 0, 0))), (825, dict(tapa=(-7, 0, 0))), (828, dict(tapa=(0, 0, 0))), (924, {}), (930, dict(tapa=(-60, 0, 0))), (936, dict(tapa=(-80, 0, 0))), (941, dict(tapa=(-75, 0, 0)))], ritmo(4, (670, 1030)))
    m, rz = it(4, "mapa", size=.7, rel=MOD + "item/buried_sculkers_lair_map"), next(c for c in p.root.animation_data.action.fcurves if c.data_path == "rotation_euler" and c.array_index == 2)

    def papel(f):
        """El mapa cuelga de la mano derecha hasta que la izquierda lo agarra del otro borde; desde ahí va entre las dos."""
        d, i, t = puno(p, "Right", f), puno(p, "Left", f), smooth(f, 957, 967)
        g, v = rz.evaluate(f), va(f, (985, 0), (989, 70), (992, 78), (998, 165), (1003, 180))
        frente = Matrix.Rotation(g, 3, "Z") @ Vector((0, -1, 0))
        cuelga_ = d + Vector((0, 0, -.27)) + .04 * frente
        return dict(loc=cuelga_.lerp((d + i) / 2 + Vector((0, 0, .05)) + .05 * frente, t), rot=[math.degrees(q) for q in (Matrix.Rotation(g, 3, "Z") @ Matrix.Rotation(math.radians(12 * t), 3, "X") @ Matrix.Rotation(math.radians(180 - v), 3, "Y")).to_euler("XYZ")])
    move(m, [(f, papel(f)) for f in range(940, 1031)])
    vis(m, (940, 1030))
    camera(4, [(670, (.5, -4.7, 3.2), (.9, .2, .9), 21), (761, (.4, -4.7, 3.1), (.55, .1, .9), 21), (818, (-.1, -4.8, 3.1), (-.3, -.4, .85), 21), (868, (-.6, -4.9, 2.95), (-1.0, -1.1, .75), 23), (1030, (-.9, -4.7, 2.7), (-1.2, -1.3, .9), 24)])


def c10():
    """Cuadros 25 y 26: el otro Blub, la torre y la explicación."""
    e = BOSQUE.pon(10, (-262, 103, -70), 0, claro=((0, 0, 3.4), (0, -4, 3)))
    b, m, (p, ropa) = blub(10), mob(10, "blub_meadows"), steve(10, cara="triste")
    encanta(ropa[1:])
    for o in (m.root, *m.huesos.values()):
        o["encoge_ok"] = "animación hopping del mod"
    F, G, S = (-.45, 1, 0), (.55, 1, 0), (1.15, .35, 0)
    BUZON = dict(left_ear=(-62, 0, -6), right_ear=(-62, 0, 6))

    def torre(f, rz, r=0, h=.58):
        """Los dos a la vez: el de arriba gira y se ladea con el de abajo."""
        t, q = math.radians(rz), math.radians(r)
        s = .31 * abs(math.sin(q))
        return (f, dict(BUZON, loc=(*F[:2], s), rz=rz, roll=r)), (f, dict(loc=(F[0] + h * math.sin(q) * math.cos(t), F[1] + h * math.sin(q) * math.sin(t), s + h * math.cos(q)), rz=rz, roll=r, pitch=0))
    juntos = [torre(*q) for q in ((2856, 90, 0), (2864, -38, 0), (2883, -38, 0), (2889, 64, 0), (2894, 60, 0), (3019, 60, 0), (3025, 60, 12), (3049, 60, 12))]
    m.play(mezcla(clip("blub_meadows", "variant_idle", 2700, 3049), clip("blub_meadows", "antennae_idle", 2700, 3049), brinco(2700, 2713, (.75, 1.05, 0), G, .22, (10, -40)), [(2715, dict(rz=-40)), (2720, dict(loc=G, rz=-90, roll=0)), (2755, dict(roll=0)), (2760, dict(roll=14, loc=(.55, 1, .075))), (2773, {}), (2777, dict(roll=0, loc=G))],
                  clip("blub_meadows", "happy", 2783, 2809), [(2810, dict(NORMAL, loc=G, rz=-90, pitch=0)), (2825, dict(pitch=0)), (2828, dict(pitch=8, s_head=(1.08, 1.08, .84))), (2830, dict(pitch=0, s_head=(1, 1, 1)))], brinco(2830, 2845, G, (*F[:2], .58), .62, (-90, -90)), [(2844, dict(NORMAL, loc=(*F[:2], .46), rz=-90)), (2850, dict(loc=(*F[:2], .62))), (2856, dict(rz=-90, loc=(*F[:2], .58))), *(q for _, q in juntos[1:])]), ritmo(10, (2700, 2725), (2781, 2813), (2825, 2868), (2882, 2896)))
    b.play(mezcla(brincos(2700, 13, (-4.5, .3, 0), (-2.65, .7, 0), (-.85, 1, 0), rz=90), [(2726, dict(loc=(-.85, 1, 0), rz=90, pitch=-12)), (2729, dict(loc=(-.68, 1, 0), pitch=-15)), (2732, dict(loc=(-.6, 1, 0), pitch=9)), (2736, dict(pitch=0, rz=90, roll=0)), (2763, dict(roll=0, loc=(-.6, 1, 0))), (2768, dict(roll=-14, loc=(-.6, 1, .075))), (2773, {}), (2777, dict(loc=(-.6, 1, 0), roll=0))], clip("blub", "flapping", 2739, 2751, 1.8),
                  clip("blub", "happy", 2777, 2803), clip("blub", "happy_ears", 2777, 2803), [(2804, NORMAL)], brinco(2811, 2822, (-.6, 1, 0), F, .16, (90, 90)), [(2825, dict(BUZON, pitch=0)), (2841, dict(s_head=(1, 1, 1))), (2844, dict(s_head=(1.12, 1.12, .78))), (2850, dict(s_head=(.97, .97, 1.05))), (2856, dict(s_head=(1, 1, 1)))], [q for q, _ in juntos]), ritmo(10, (2700, 2737), (2775, 2825), (2842, 2868), (2882, 2896)))
    jadea = lambda g: pisa(*S, -114, g, ll=(-g, -7, 0), lr=(-g, 7, 0), al=(12 - g, 5, 0), ar=(12 - g, -5, 0), head=(-g, 0, 0))
    dedo = lambda a, y=0, g=5, **k: pisa(*S, -76, g, ar=(a, y, 0), al=(-24, -44, 0), **k)
    actua(p, carrera(2805, 2839, (3.6, -3.2), S[:2], e) + [(2844, pisa(*S, -128, -12, al=(-40, -50, 0), ar=(-40, 50, 0), head=(6, 0, 0))), (2852, jadea(32)), (2860, jadea(27)), (2869, jadea(33)), (2877, jadea(28)), (2883, jadea(31)), (2889, jadea(28)), (2898, pisa(*S, -104, -4, head=(4, 0, 0), **BAJOS)), (2913, {}),
              (2918, dedo(-60, 10, 4, head=(8, 0, -12))), (2924, dedo(-156, 0, 9, head=(10, 0, -18))), (2931, {})] + [(2936 + 6 * i, dedo((-138, -154)[i % 2], (-14, 12)[i % 2], (6, 10)[i % 2], head=(10, 0, (-26, -10)[i % 2]))) for i in range(5)] + [
              (2968, dedo(-104, 6, 8, head=(8, 0, -26))), (2973, dedo(-88, -8, 14, head=(6, 0, -28))), (2979, dedo(-104, 0, 8))] + [(2984, dedo(-64, -8, 15, head=(16, 0, -28))), (2991, {}), (2998, dedo(-156, 0, 7, head=(8, 0, -22))), (3003, dedo(-152, 14, 7, head=(8, 0, -8))), (3008, dedo(-152, -12, 7, head=(8, 0, -32))), (3014, dedo(-154, 0, 6, head=(8, 0, -20))), (3028, {}), (3036, dedo(-138, 4, 2, head=(4, -7, -22))), (3049, {})],
          ritmo(10, (2805, 2856), (2911, 3019)), aire=[(2848, 2892, 2)])
    for f, c in ((2844, "sorpresa"), (2863, "parpadeo"), (2866, "sorpresa"), (2899, "neutral"), (2919, "enojado"), (3033, "un_ojo")):
        face(p, f, c)
    camera(10, [(2700, (-.7, -2.4, .5), (-.05, 1, .6), 27), (2814, (-.45, -2.5, .55), (0, 1, .68), 27), (2853, (-.5, -3.6, 1.15), (.3, .85, .92), 27), (2905, (-.5, -3.7, 1.3), (.35, .8, 1), 27), (3049, (-.4, -3.4, 1.3), (.35, .8, 1.05), 27)])
    K.burst(10, (-.75, .95, .05), 2727, 9, .03, .035, seed=5, mats=POLVO, life=14, bias=(.03, 0, 0))
    K.burst(10, (S[0], S[1], .05), 2841, 7, .025, .03, seed=6, mats=POLVO, life=13, bias=(-.02, .02, 0))
