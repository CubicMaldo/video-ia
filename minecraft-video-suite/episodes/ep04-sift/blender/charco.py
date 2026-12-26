"""Steve huye del Blub y salta el charco; el Blub lo cruza."""
from comun import *


def ladea(base, g, **k):
    """Blub inclinado g grados sobre las patas de un lado, sin hundirlas."""
    return dict(k, roll=g, loc=Vector(base) + Vector((0, 0, .31 * abs(math.sin(math.radians(g))))))


def c05():
    """Se agacha a mirarlo, ladea la cabeza y el Blub lo imita. Va a tocarlo, el Blub salta y Steve huye; el Blub sale detrás."""
    e = PRADO.pon(5, (-94, 103, -12), mira((-94, -8), (-96, -30)), claro=[(0, .2, 1.9), (0, -2.8, 2.0), (0, -4.6, 1.6)])
    p, b, z = steve(5, "asombro"), blub(5), e.alto(0, 0)
    dobla = lambda g, **k: inclinado(-.62, 0, z, 54, g, **k)
    recto = dict(FIRME, loc=(-.62, 0, z), pitch=0)
    actua(p, [(787, dict(recto, rz=54, **CAIDO, head=(24, 0, 0))), (793, dict(pitch=2)), (797, dict(dobla(-5, head=(20, 0, 4)))), (804, dobla(33, head=(-26, 0, 12))), (810, dobla(30)), (817, dobla(32, lado=8, head=(-26, 22, 12))), (826, dobla(30, lado=7, head=(-24, 22, 12))), (833, dobla(33, lado=-8, head=(-26, -20, 12))), (842, dobla(31, lado=-7, head=(-24, -20, 12))),
                  (847, dict(dobla(29, lado=0, head=(-24, 0, 12)), al=(-44, 4, 0))), (851, dict(dobla(31, head=(-26, 0, 12)), al=(-82, 2, 0))), (854, dict(dobla(28, head=(-20, 0, 8)), al=(-62, 0, 0))), (860, dict(dobla(37, head=(-28, 0, 12)), al=(-106, 0, 0))), (862, {}),
                  (865, dict(recto, loc=(-.64, 0, z + .13), rz=62, pitch=-13, head=(14, 0, 0), al=(-70, -62, 0), ar=(-70, 62, 0), ll=(-26, -8, 0), lr=(16, 8, 0))), (868, dict(recto, loc=(-.66, 0, z), rz=66, pitch=-9, head=(20, 0, 0), al=(-34, -46, 0), ar=(-34, 46, 0), ll=(-14, 0, 0), lr=(12, 0, 0))), (873, dict(pitch=-11, head=(22, 0, -6))), (878, dict(head=(22, 0, 4))),
                  (882, dict(recto, loc=(-.66, 0, z), rz=78, pitch=9, al=(34, -16, 0), ar=(34, 16, 0), head=(-4, 0, -8))), (885, dict(rz=8, pitch=2, al=(-90, -40, 0), ar=(-70, 40, 0), ll=(-22, 0, 0), lr=(18, 0, 0), head=(0, 0, 10)))]
                 + huye(888, 903, (-.66, 0, z), (-3.9, .5, z), -90, head=(0, 0, 0)), ritmo(5, (863, 870), (878, 916)))
    face(p, 802, "feliz")
    face(p, 863, "asombro")
    b.play(mezcla([(787, dict(loc=(.72, 0, z), rz=-76)), (817, ladea((.72, 0, z), 0)), (823, ladea((.72, 0, z), 17)), (834, {}), (840, ladea((.72, 0, z), -17)), (850, {}), (855, ladea((.72, 0, z), 0))], clip("blub", "flapping", 792, 816), brinco(859, 878, (.72, 0, z), (.3, 0, z), .36),
                  brinco(893, 906, (.3, 0, z), (-.95, .1, z), .34, (-76, -90)), brinco(906, 919, (-.95, .1, z), (-2.6, .2, z), .34)), ritmo(5, (859, 878), (893, 916)))
    camera(5, [(787, (.05, -4.9, 1.15), (0, 0, 1.02), 33), (915, (.05, -4.5, 1.12), (0, 0, 1.0), 33)], "LINEAR")["calma_ok"] = "se miran antes de que Steve recule"
    for f, x in ((889, -.7), (895, -1.6)):
        burst(5, (x, 0, z + .05), f, 9, .05, .05, .1, f, ("#F0A0A4", "#E88A90", "#F7C4C6"), 16, (.04, 0, 0), sprites=("generic_3", "generic_5", "generic_7"))


def c06():
    """6 y 7 en una toma, en diagonal sobre el cuello norte del charco: Steve lo salta de la orilla este a la oeste y se cree a salvo;
    el Blub llega a la orilla este, lo cruza nadando de espaldas, sale, se sacude encima de él y lo sigue."""
    e = PRADO.pon(6, (-91, 103, -45), 0, claro=[(-.5, -1, 1.7), (-3.4, -3.6, 2.6), (6.4, -.4, 2.6), (-3, -1, 1.6)])
    p, b, z = steve(6, "golpe"), blub(6), e.alto(-.7, -.9)
    A, B, L = (4.75, -.1), (.05, -.95), (-.66, -1.02)
    pedal = lambda t: math.cos(math.tau * 1.25 * t) * (1 - .55 * t)
    vuelo = [(f, dict(loc=(A[0] + (B[0] - A[0]) * t, A[1] + (B[1] - A[1]) * t, z + 5 * t * (1 - t)), rz=-83 + 5 * t, pitch=10 - 16 * t, ll=(-46 * pedal(t) - 16 * t, 0, 0), lr=(46 * pedal(t) - 16 * t, 0, 0), al=(-150 + 34 * math.sin(math.tau * 1.25 * t), 30 - 60 * t, 0), ar=(-150 - 34 * math.sin(math.tau * 1.25 * t), 60 * t - 30, 0), head=(6, 0, 0))) for f in range(927, 944) for t in [(f - 926) / 18]]
    jadeo = lambda g, cabeza, **k: inclinado(*L, z, -44, g, head=(cabeza, 0, 0), **k)
    pie = lambda x=0, y=0, dz=0: (L[0] + x, L[1] + y, z + dz)
    actua(p, huye(916, 926, (6.75, -.62, z), (*A, z), -83, head=(-4, 0, 0)) + vuelo
                 + [(944, dict(inclinado(*B, z, -78, 16), al=(-120, -34, 0), ar=(-120, 34, 0), head=(4, 0, 0))), (947, dict(inclinado(*B, z, -74, 40), al=(6, -26, 0), ar=(6, 0, 0), head=(-22, 0, 0))), (951, dict(FIRME, loc=(-.3, -1.03, z), rz=-70, pitch=8, ll=(-28, 0, 0), lr=(24, 0, 0), al=(-24, -14, 0), ar=(-34, 2, 0))), (955, dict(FIRME, loc=pie(), rz=-46, pitch=12, head=(0, 0, 0))),
                    (960, jadeo(45, -14)), (966, jadeo(32, -30)), (971, jadeo(44, -18)), (978, jadeo(32, -32)), (984, jadeo(42, -24)), (992, jadeo(31, -30)), (999, jadeo(38, -30)), (1002, jadeo(43, -24)),
                    (1008, dict(FIRME, loc=pie(), rz=-40, pitch=-10, head=(-4, 0, 0), al=(-24, -44, 0), ar=(-30, 30, 0))), (1013, dict(pitch=-4, head=(-4, 5, -6), al=(10, -36, 0), ar=(-26, 28, 0)))]
                 + [(1018 + 3 * i, dict(pitch=(-9, -4)[i % 2] + i * .5, lado=(5, 2)[i % 2], head=((-10, -3)[i % 2], (9, 4)[i % 2], -6 + 2 * i), al=(8, (-42, -34)[i % 2], 0), ar=(-26, (32, 24)[i % 2], 0))) for i in range(6)]
                 + [(1038, dict(pitch=-4, lado=4, head=(-2, 6, 4), al=(8, -34, 0), ar=(-26, 24, 0))), (1044, {}), (1047, dict(pitch=-3, lado=0, loc=pie(0, 0, .1), al=(-26, -46, 0), ar=(-36, 34, 0), head=(-6, 0, 0), ll=(-10, -6, 0), lr=(10, 6, 0))), (1050, dict(FIRME, loc=pie(), pitch=3, al=(-10, -14, 0), ar=(-10, 14, 0), head=(2, 0, 0))), (1054, dict(pitch=0)), (1060, dict(rz=-26, head=(-4, 0, 38))), (1072, dict(head=(-8, 0, 33), pitch=3)), (1080, dict(head=(-6, 0, -26), pitch=0)), (1090, dict(head=(-4, 0, -26))), (1096, dict(rz=-16, head=(0, 0, 28))), (1107, dict(head=(6, 0, 24), pitch=5)),
                    (1114, dict(pitch=-9, al=(-50, -40, 0), ar=(-50, 32, 0), head=(4, 0, 20))), (1122, dict(pitch=-6, head=(-8, 0, 18))), (1131, dict(rz=-10, pitch=3, head=(12, 0, 16), al=(-10, -10, 0), ar=(-10, 10, 0))), (1138, {}),
                    (1141, dict(rz=-4, pitch=-17, al=(-86, -58, 0), ar=(-86, 48, 0), head=(-10, 0, -14))), (1145, dict(loc=pie(-.05, -.03), pitch=-10, ll=(-14, 0, 0), lr=(10, 0, 0), head=(4, 0, -8))), (1150, dict(FIRME, loc=pie(-.09, -.05), pitch=-3, al=(-40, -30, 0), ar=(-40, 22, 0), head=(8, 0, 4))), (1153, dict(pitch=-19, al=(-104, -62, 0), ar=(-104, 50, 0), head=(-12, 0, 8))), (1156, dict(loc=pie(-.13, -.08), pitch=-14, ll=(12, 0, 0), lr=(-14, 0, 0), head=(0, 0, 4))), (1161, dict(FIRME, loc=pie(-.16, -.1), pitch=-6, ar=(-96, 24, 0))),
                    (1167, dict(pitch=2, al=(-14, -34, 0), ar=(-14, 12, 0), head=(12, 0, 16))), (1173, dict(pitch=-2, head=(-6, 0, -38))), (1177, {}), (1180, dict(head=(10, 0, 10), ar=(-10, 6, 0))), (1183, dict(pitch=13, rz=-34, al=(36, -14, 0), ar=(36, 4, 0), head=(-6, 0, -20))),
                    (1186, dict(rz=-92, pitch=6, loc=pie(-.2, -.08, .55), al=(-150, 30, 0), ar=(-150, -30, 0), ll=(-30, 0, 0), lr=(34, 0, 0), head=(0, 0, 0))), (1188, dict(loc=pie(-.58, 0, 1.06), ll=(-62, 0, 0), lr=(12, 0, 0))), (1191, dict(loc=pie(-1.36, .26, 1.08), pitch=10, ll=(-14, 0, 0), lr=(6, 0, 0), al=(-120, 34, 0), ar=(-120, -34, 0)))]
                 + huye(1192, 1210, (*pie(-1.56, .28)[:2], z + 1), (-6.2, -.3, z + 1), -90, head=(0, 0, 0)), ritmo(6, (916, 952), (1044, 1052), (1138, 1162), (1180, 1212)), aire=[(1076, 1094, .2)])
    for f, c in ((952, "triste"), (976, "sorpresa"), (999, "feliz"), (1046, "sorpresa"), (1057, "asombro"), (1079, "aburrido"), (1086, "parpadeo"), (1089, "aburrido"), (1099, "triste"), (1114, "sorpresa"), (1131, "asombro"), (1141, "golpe"), (1161, "sorpresa"), (1172, "aburrido"), (1179, "asombro")):
        face(p, f, c)
    rojo(p, (1142, 1147), (1153, 1158))
    O, D, w = (5.0, -.02, z), (.2, -1.06, z), lambda f: -.05 + .035 * math.sin((f - 1048) * .18)
    nada = lambda f: Vector((4.0, -.15, 0)).lerp(Vector((1.0, -1.0, 0)), min(1, (f - 1048) / 68)) + Vector((0, 0, w(f)))
    nado = [(f, dict(loc=nada(f), rz=78, pitch=-86, roll=5 * math.sin(i * .5), left_ear=(25 + 32 * math.sin(i * .7), 0, 0), right_ear=(25 - 32 * math.sin(i * .7), 0, 0), **{f"{a}_{c}_leg": (34 * s * math.sin(i * .9), 0, 0) for a, c, s in (("front", "left", 1), ("front", "right", -1), ("back", "left", -1), ("back", "right", 1))})) for i, f in enumerate(range(1048, 1117, 3))]
    b.play(mezcla([(916, dict(loc=(9.4, -1.25, z), rz=-85))], brinco(962, 976, (9.4, -1.25, z), (7.9, -1.0, z), .4), brinco(976, 990, (7.9, -1.0, z), (6.1, -.2, z), 1.1), brinco(990, 1003, (6.1, -.2, z), O, .36),
                  [(1008, dict(pitch=0, roll=0)), (1012, dict(pitch=15)), (1020, {}), (1025, dict(ladea(O, 0), pitch=0)), (1028, ladea(O, 13)), (1033, {}), (1035, ladea(O, 0))], clip("blub", "flapping", 1025, 1033, 2), brinco(1036, 1048, O, (4.0, -.15, -.05), .7, (-85, 78)),
                  [(f, dict(pitch=va(f, (1039, 0), (1047, -86)))) for f in range(1039, 1049)], nado, [(1119, dict(loc=(1.0, -1.0, -.12), pitch=0, roll=0, rz=-60))], brinco(1119, 1133, (1.0, -1.0, -.12), D, .6, (-60, -74)),
                  [(f, ladea(D, (15, -15)[i % 2], rz=-74 + (24, -24)[i % 2])) for i, f in enumerate(range(1139, 1160, 2))], [(1137, {}), (1161, ladea(D, 0, rz=-78))], clip("blub", "flapping", 1163, 1176, 1.7), [(1182, ladea(D, 0)), (1188, ladea(D, 14, rz=-80)), (1196, {}), (1199, ladea(D, 0))],
                  brinco(1199, 1210, D, (-.6, -1.15, z), .36, (-80, -90)), brinco(1210, 1223, (-.6, -1.15, z), (-2.62, -.7, z + .955), .95)), ritmo(6, (962, 1003), (1036, 1048), (1119, 1161), (1195, 1221)))
    camera(6, [(916, (-4.5, -4.35, 3.3), (1.0, -.2, .62), 33), (952, (-4.5, -4.35, 3.3), (.95, -.2, .62), 34), (1010, (-4.35, -4.25, 3.1), (.85, -.3, .62), 36), (1135, (-4.25, -4.2, 2.95), (.7, -.4, .62), 36), (1178, (-4.25, -4.2, 2.95), (.5, -.4, .66), 36), (1220, (-4.2, -4.3, 2.95), (-.1, -.3, .85), 34)])
    for q, f in (((*B, z + .05), 944), ((-1.4, -.8, 1.05), 1192)):
        burst(6, q, f, 9, .05, .04, .1, f, ("#F0A0A4", "#E88A90", "#F7C4C6"), 14, sprites=("generic_3", "generic_5", "generic_7"))
    gotas(6, (4.0, -.15, .0), 1044, 26, .06, .12, 3)
    gotas(6, (.95, -1.0, .0), 1121, 20, .05, .1, 5)
    for i, f in enumerate(range(1063, 1113, 8)):
        gotas(6, nada(f) + Vector((.3, 0, .12)), f, 4, .03, .05, f, 12)
    for f in range(1139, 1158, 3):
        gotas(6, (D[0] - .1, D[1] - .05, z + .5), f, 12, .07, .07, f, 20, (-.05, .01, .01))
