"""La guarida de los Sculkers: el pasillo (5), la sala de los cofres (6) y el yunque (7)."""
import mc_vivo
from bosque import pisa
from comun import *

PULIDA = "the_sift:polished_soulshale"
BAJOS = dict(al=(0, -5, 0), ar=(0, 5, 0))
CHISPA = dict(mats=("#FFFFFF", "#D8DCE6", "#FFE9A8"), life=11, sprites=("spark_2", "spark_4", "spark_6"))
POLVO = dict(mats=("#2C615B", "#3C7A72", "#183D44"), sprites=("generic_2", "generic_3"))


def guarida(n, punto, giro, techo):
    """La guarida con las losas a media altura, para que nadie pise en el aire."""
    e = GUARIDA.pon(n, punto, giro)
    entero, L = e.alto, e.lugar

    def alto(x, y, desde=techo):
        z, (gx, _, gz) = entero(x, y, desde), e.juego(x, y)
        t = L.ids[L.A[math.floor(gx) - L.esq[0], e.y + z - 1 - L.esq[1], math.floor(gz) - L.esq[2]]]
        return z - .5 * ("slab" in t and "type=top" not in t and "type=double" not in t)
    e.alto = alto
    caidas(n, e)
    return e


def abre(e, *celdas):
    """Quita esos bloques (x, y, z) solo en el plano de `e`; las caras vecinas que quedan a la vista se dibujan."""
    L, A = e.lugar, e.lugar.A.copy()
    for x, y, z in celdas:
        gx, _, gz = e.juego(x, y)
        A[math.floor(gx) - L.esq[0], e.y + z - L.esq[1], math.floor(gz) - L.esq[2]] = L.ids.index("minecraft:air")
    d = dict(bloques=A, nombres=L.ids, esquina=L.esq)
    e.objetos["terreno"].data = M.terreno(L.col, d, (0, 0, 0), L.caja, (*S.PLANTAS, *S.SIN_MODELO), nombre=f"{L.nombre}.abierto", material=S.material).data


def sala(n):
    """Sala de los tres cofres del altar, al oeste, con el centro del piso en el origen y el sur al fondo. La salida queda al este."""
    return guarida(n, (-553, 39, 1544), 180, 3)


ALTAR = ((-4, 1, 1), (-4, -1, 1), (-5, 0, 0))


def camara(n, claves, *golpes):
    """Cámara de curva continua que tiembla en cada golpe = (cuadro, fuerza)."""
    fs = [f for f, *_ in claves]
    c = [mc_vivo._curva(fs, [(*a, *b, l)[i] for _, a, b, l in claves]) for i in range(7)]
    keys = [(fs[0] + i, v[:3], v[3:6], v[6]) for i, v in enumerate(zip(*c))]
    for f, a in golpes:
        keys = tiembla(keys, [f], a)
    return camera(n, keys, "LINEAR")


def pegado(p, f, v):
    """Punto v = (x, y, z) en bloques desde los pies del personaje, en el cuadro f, con su giro y su inclinación."""
    c = {(q.data_path, q.array_index): q for q in p.root.animation_data.action.fcurves}
    lee = lambda via: [c[via, i].evaluate(f) for i in range(3)]
    return Vector(lee("location")) + Euler(lee("rotation_euler")).to_matrix() @ Vector(v)


def c05():
    """Cuadros 12 a 14: bajan en silencio, el Stalker araña la pechera, Steve lo vence y el alma del Scavenger lo atraviesa."""
    e = guarida(5, (-565, 39, 1551), 0, 4)
    abre(e, *((x, y, 0) for x in (4, 5, 6, 7) for y in (6, 8)))
    p, _ = steve(5)
    S = (.6, -.55)
    mira = lambda f: (va(f, (1031, 14), (1077, 14), (1093, 0)), 0, va(f, (1039, 0), (1055, 30), (1067, 30), (1085, -34), (1101, -34), (1117, 0)))
    borde = lambda x, y: max(e.alto(x + l, y - d) for l in (-.25, .25) for d in (0, .35, .7))
    baja = [(f, dict(k, head=mira(f), loc=(*k["loc"][:2], borde(*k["loc"][:2]) + .06 * (i % 2)))) for i, (f, k) in enumerate(carrera(1031, 1127, (-.2, -10.8), S, e, T=16, pitch=3))]
    en = lambda x, y, rz, pitch=0, **k: dict(k, loc=(x, y, 0), rz=rz, pitch=pitch, lado=k.get("lado", 0))
    guardia = dict(ar=(-62, 14, 0), al=(-30, -22, 0), head=(0, 0, 0))
    arriba, tajo = dict(ar=(-168, 6, 0), al=(-48, -34, 0)), dict(ar=(-34, -34, 0), al=(22, -36, 0))
    calla = [(1132, dict(QUIETO, **en(*S, 180), head=(0, 0, 0))), (1138, dict(head=(-4, 0, -38))), (1151, dict(head=(-6, 5, -42)))]
    zarpas = [(1154, dict(head=(0, 0, 34))), (1159, en(.62, -.55, 262, -4, al=(-40, -40, 0), ar=(-40, 40, 0), head=(-4, 0, 0))), (1161, {}), (1165, en(.74, -.53, 258, -15, al=(-66, -58, 0), ar=(-52, 58, 0), head=(12, 0, 0))), (1172, en(.76, -.52, 262, -2, al=(-44, -30, 0), ar=(-44, 30, 0), head=(4, 0, 0))), (1175, {}),
              (1179, en(.86, -.5, 266, -13, al=(-58, -52, 0), ar=(-66, 56, 0), head=(12, 0, 0))), (1185, en(.86, -.5, 278, 5, head=(30, 0, 6), al=(-16, -26, 0), ar=(-16, 26, 0))), (1195, {}), (1199, dict(en(.86, -.5, 266, 2), **guardia)), (1203, {})]
    golpes = [(1206, dict(en(.8, -.5, 270, -9, head=(6, 0, 0)), **arriba)), (1209, dict(en(.52, -.5, 262, 19, head=(-10, 0, 0)), **tajo)), (1212, {}), (1219, dict(en(.7, -.5, 266, -3), **guardia)), (1222, dict(en(.84, -.5, 268, -17, head=(12, 0, 0)), ar=(-86, -30, 0), al=(-50, -40, 0))), (1226, {}),
              (1230, dict(en(.74, -.5, 272, -10, head=(8, 0, 0)), **arriba)), (1233, dict(en(.44, -.48, 260, 20, head=(-10, 0, 0)), **tajo)), (1236, {}), (1240, dict(en(.4, -.46, 276, -14, head=(10, 0, 0)), ar=(-176, 10, 0), al=(-60, -50, 0))), (1244, dict(en(.1, -.42, 256, 26, head=(-16, 0, 0)), ar=(-26, -40, 0), al=(34, -44, 0))), (1249, {})]
    gana = [(1257, dict(QUIETO, **en(.16, -.4, 250, 2), head=(18, 0, 0), ar=(-16, 12, 0))), (1262, {}), (1269, en(.36, -.34, 335, -9, al=(18, -42, 0), ar=(-168, 20, 0), head=(-6, 0, 6))), (1275, en(.36, -.34, 337, -5, ar=(-160, 14, 0), head=(-2, 0, 8))), (1286, en(.36, -.34, 337, -8, ar=(-172, 24, 0), head=(-6, -6, 6))), (1301, {})]
    reta = [(1306, dict(head=(0, 0, -60))), (1316, dict(BAJOS, **en(.38, -.32, 216, 0), head=(0, 0, 0))), (1323, en(.38, -.32, 204, -3, al=(-14, -64, 0), ar=(-14, 64, 0), head=(-6, 0, 0))), (1331, en(.38, -.32, 202, -9, al=(4, -98, 0), ar=(4, 98, 0), head=(-8, 7, 0))), (1350, {}), (1357, {})]
    hiere = [(1361, en(.38, -.5, 206, -22, al=(-78, -40, 0), ar=(-78, 40, 0), head=(26, 0, 0))), (1367, en(.38, -.62, 204, -12, head=(20, 0, 0))), (1375, en(.38, -.74, 210, 26, al=(-54, 26, 0), ar=(-60, -20, 0), head=(20, 0, 0))), (1380, {}), (1388, en(.38, -.74, 330, 7, al=(-66, 38, 0), ar=(-20, 16, 0), head=(26, 0, 0))), (1396, dict(head=(22, 0, 0))), (1400, dict(head=(-8, 0, 14), pitch=-4))]
    huye = carrera(1407, 1426, (.5, -.86), (2.1, -2.6), e, T=10, rz=360 + hacia((.5, -.86), (2.1, -2.6)), al=(-120, -30, 0), ar=(-60, 40, 0))
    actua(p, baja + calla + zarpas + golpes + gana + reta + hiere + huye, ritmo(5, (1031, 1131), (1152, 1187), (1200, 1279), (1304, 1327), (1357, 1427)), aire=[(1131, 1152, .4)])
    clava(p, 1132, 1403, [("Left", 1153, 1156), ("Right", 1156, 1159), ("Right", 1161, 1166), ("Left", 1166, 1169), ("Right", 1175, 1180), ("Left", 1180, 1183), ("Left", 1183, 1187), ("Right", 1195, 1198), ("Left", 1206, 1209), ("Right", 1210, 1213), ("Right", 1216, 1219), ("Left", 1219, 1222), ("Right", 1222, 1225), ("Left", 1230, 1233), ("Right", 1234, 1237),
                         ("Left", 1241, 1244), ("Right", 1246, 1249), ("Right", 1261, 1265), ("Left", 1265, 1269), ("Right", 1269, 1272), ("Right", 1305, 1309), ("Left", 1309, 1313), ("Right", 1313, 1317), ("Left", 1358, 1363), ("Right", 1363, 1367), ("Left", 1368, 1373), ("Right", 1377, 1381), ("Left", 1381, 1385), ("Right", 1385, 1390)])
    for f, c in ((1071, "parpadeo"), (1074, "neutral"), (1155, "sorpresa"), (1161, "golpe"), (1167, "sorpresa"), (1175, "golpe"), (1182, "sorpresa"), (1195, "enojado"), (1259, "neutral"), (1266, "feliz"), (1309, "neutral"), (1322, "feliz"), (1358, "golpe"), (1371, "asombro"), (1385, "triste"), (1399, "asombro")):
        face(p, f, c)
    rojo(p, (1358, 1370))
    util(5, p, "netherite_sword", (1198, 1426))
    b, F, M_ = blub(5), (1.03, .5, 0), (-.62, -.95, 0)
    salto = lambda f, q, rz, h=.16: brinco(f, f + 9, q, q, h, (rz, rz))
    b.play(mezcla(brincos(1031, 11, (-.8, -9.9, 2), (-.87, -8.86, 1), (-.9, -7.55, 0), rz=180, h=.6), brincos(1053, 11, (-.9, -7.55, 0), (-.85, -6.4, 0), (-.7, -5.2, 0), (-.3, -4, 0), (.3, -2.7, 0), (.95, -1.7, 0), (1.03, -.55, 0), F, rz=180), [(1131, dict(loc=F, rz=165, pitch=0)), (1137, dict(rz=165)), (1147, dict(rz=290)), (1149, dict(rz=290, tapa=(0, 0, 0)))], salto(1155, F, -70, .3), [(1166, dict(rz=-70, loc=F))], salto(1175, F, -70),
                  clip("blub", "flapping", 1209, 1247, 1.4), [(1248, dict(left_ear=(0, 0, 0), right_ear=(0, 0, 0)))], clip("blub", "happy", 1251, 1271), [(1272, dict(body=(0, 0, 0), head=(0, 0, 0), loc=F, rz=-70)), (1279, dict(rz=-150))], brincos(1281, 9, F, (.5, 1.05, 0), (-.5, .55, 0), M_, rz=-150),
                  [(1318, dict(loc=M_, rz=0)), (1326, dict(rz=160)), (1332, dict(tapa=(0, 0, 0)))], [(1336 + 9 * i, dict(tapa=((-24, 0)[i % 2], 0, 0), rz=-200)) for i in range(2)], [(1349, dict(tapa=(-28, 0, 0))), (1357, {})], salto(1358, M_, -200, .26), [(1360, dict(tapa=(0, 0, 0))), (1375, dict(rz=-200)), (1381, dict(rz=-255))],
                  brincos(1388, 8, M_, (.15, -1.75, 0), (1.3, -2.35, 0), (1.98, -2.8, 0), (1.98, -3.6, 0), rz=-255)), ritmo(5, (1031, 1149), (1153, 1189), (1207, 1317), (1356, 1427)))
    s = mob(5, "stalker")
    X = (-.64, -.42, 0)
    firme = dict(RightLeg=(0, 0, 0), LeftLeg=(0, 0, 0))
    paso = lambda f, q=16: [(f, dict(RightLeg=(q, 0, 0), LeftLeg=(-q, 0, 0))), (f + 4, firme)]
    vuela = lambda f0, f1, a, b, h: [(f, dict(loc=Vector(a).lerp(Vector(b), t) + Vector((0, 0, 4 * h * t * (1 - t))))) for f in range(f0, f1 + 1) for t in [(f - f0) / (f1 - f0)]]
    s.play(mezcla(solo(clip("stalker", "idle", 1198, 1266), "Body"), ruta(1139, 1150, (-4.6, -7, 0), (-2.4, -6.6, 0), (-1.1, -4.4, 0)), clip("stalker", "run", 1139, 1147, 1.6), clip("stalker", "dash", 1150, 1155), vuela(1150, 1158, (-1.1, -4.4, 0), X, .55), [(f, dict(rz=va(f, (1150, 149), (1159, 84)))) for f in range(1150, 1160)],
                  [(1159, firme)], paso(1211, -26), paso(1219), paso(1235, -26), [(1245, dict(RightLeg=(-20, 0, 0), LeftLeg=(26, 0, 0)))],
                  solo(clip("stalker", "attack", 1158, 1194, .6), "Body", "RightClaw", "LeftClaw"), [(1158, dict(RightArm=(-120, 0, 0), pitch=-8)), (1161, dict(RightArm=(-46, 0, 34), pitch=10)), (1165, dict(RightArm=(-12, 0, 30), pitch=6)), (1168, dict(LeftArm=(-70, 0, 0), pitch=0)), (1172, dict(LeftArm=(-124, 0, 0), pitch=-8)), (1175, dict(LeftArm=(-46, 0, -34), pitch=11)), (1179, dict(LeftArm=(-12, 0, -30), pitch=6))],
                  [(1184, dict(pitch=0, rz=84, LeftArm=(-20, 0, 0), RightArm=(-20, 0, 0), Head=(0, 0, 0))), (1190, dict(RightArm=(-64, 0, 0), Head=(26, 0, -12))), (1199, dict(RightArm=(-64, 0, 0), Head=(26, 0, -12))), (1204, dict(Head=(-14, 0, 0), RightArm=(-20, 0, 0)))], vuela(1209, 1215, X, (-.88, -.3, 0), .2), [(1208, dict(pitch=0)), (1211, dict(pitch=-17, LeftArm=(-50, 0, 0), RightArm=(-50, 0, 0))), (1216, dict(pitch=0)), (1218, dict(RightArm=(-120, 0, 0), pitch=-8))],
                  vuela(1216, 1222, (-.88, -.3, 0), (-.68, -.4, 0), .1), [(1222, dict(RightArm=(-40, 0, 36), pitch=14)), (1226, dict(RightArm=(-14, 0, 24), pitch=6)), (1232, dict(pitch=2, RightArm=(-14, 0, 0)))], vuela(1233, 1239, (-.68, -.4, 0), (-.9, -.25, 0), .2), [(1236, dict(pitch=-19, LeftArm=(-60, 0, 0), RightArm=(-60, 0, 0))), (1240, dict(pitch=-4)), (1243, dict(pitch=0, roll=0, loc=(-.9, -.25, 0)))],
                  vuela(1244, 1254, (-.9, -.25, 0), (-.42, .02, .9), .35), [(1247, dict(roll=22, pitch=-14)), (1254, dict(roll=88, pitch=0, rz=84)), (1266, dict(roll=88, loc=(-.42, .02, .9)))]), ritmo(5, (1139, 1184), (1205, 1267)))
    rojo(s, (1209, 1216), (1233, 1240), (1244, 1266))
    vis_mob(s, (1139, 1266))
    g = mob(5, "scavenger")
    alto = lambda f: .82 + .06 * math.sin(f * .16)
    flota = lambda f0, f1, *q, **m: [(f, dict(k, loc=(k["loc"].x, k["loc"].y, alto(f)))) for f, k in ruta(f0, f1, *q, **m)]
    G, H = (-.45, 5.3, 0), (-.35, 4.5, 0)
    dispara = lambda f: [(f - 12, dict(pitch=0)), (f - 3, dict(pitch=-22)), (f - 1, dict(pitch=-22)), (f + 2, dict(pitch=18)), (f + 9, dict(pitch=0))]
    g.play(mezcla(flota(1223, 1284, (5.6, 7, 0), (2.4, 7, 0), (.4, 6.6, 0), G, frena=14), [(f, dict(loc=(*G[:2], alto(f)), rz=va(f, (1284, -38), (1299, 9)))) for f in range(1285, 1373)], flota(1373, 1385, G, H, arranca=3, frena=4), [(f, dict(loc=(*H[:2], alto(f)), rz=8)) for f in range(1387, 1400)], flota(1400, 1426, H, (-.1, 2.2, 0), arranca=8), clip("scavenger", "move", 1223, 1426), clip("scavenger", "shoot", 1335, 1354), clip("scavenger", "shoot", 1390, 1412), dispara(1350), dispara(1406)), ritmo(5, (1223, 1286), (1317, 1427)))
    vis_mob(g, (1223, 1426))
    d = mob(5, "sniffer")
    olfatea = [(1340 + 6 * i, dict(head=((-6, 5)[i % 2], 0, 0))) for i in range(13)]
    d.play(mezcla(ruta(1279, 1338, (7.3, 7, 0), (2.9, 7, 0), frena=14), [(1340, dict(loc=(2.9, 7, 0), rz=-90)), (1426, {})], olfatea), ritmo(5, (1279, 1340)))
    vis_mob(d, (1279, 1426))
    camara(5, [(1031, (.9, -13, 4.5), (-.2, -8, 1.7), 20), (1075, (1, -11.2, 4.1), (.1, -5, 1.2), 20), (1135, (.7, -6.3, 2.4), (.2, -.3, 1), 24), (1160, (-.1, -4.7, 1.6), (-.05, -.2, 1), 25), (1264, (-.1, -4.5, 1.6), (0, 0, 1.05), 25), (1308, (-.6, -4.1, 2), (.1, 2, 1.1), 25), (1358, (-.6, -4.1, 2), (.2, 1, 1.05), 25), (1426, (-.5, -4.2, 2), (.6, .8, 1.05), 24)],
           (1161, .009), (1175, .011), (1209, .008), (1233, .008), (1244, .014), (1254, .009), (1358, .014))
    for (f0, f1, f2, f3, a, b_, c) in ((1336, 1350, 1358, 1361, (-.35, 4.55, 1.75), (.38, -.25, 1.15), (.66, -2, .95)), (1391, 1406, 1413, 1418, (-.25, 3.75, 1.75), (.15, -1, 1.5), (.35, -4.6, 1.4))):
        a_ = it(5, f"alma_scavenger{f0}", size=.6, rel=MOD + "entity/scavenger/scavenger_projectile")
        move(a_, [(f0, dict(loc=a)), (f1, dict(loc=a)), (f2, dict(loc=b_)), (f3, dict(loc=c))])
        vis(a_, (f0, f3 - 1))
    humo(5, (-.42, .9, .1), 1267)
    for f, at in ((1161, (.42, -.6, 1.2)), (1175, (.52, -.55, 1.15)), (1209, (-.45, -.45, 1.35)), (1233, (-.5, -.45, 1.35)), (1244, (-.65, -.35, 1.4))):
        K.burst(5, at, f, 9, .05, .05, seed=f, **CHISPA)
    for f, at in ((1158, (-.72, -.42, .06)), (1254, (-.42, .8, .06))):
        K.burst(5, at, f, 12, .045, .035, seed=f, life=14, **POLVO)
    K.burst(5, (.4, -.55, 1.15), 1358, 16, .05, .05, seed=9, mats=("#BFF6FF", "#5FE3F0"), life=16, sprites=("glitter_2", "glitter_4"))


def c06():
    """Cuadros 15 a 17: carne, sculk, el libro detrás de la cara tallada y el bloque de recuerdo."""
    e = sala(6)
    p, _ = steve(6)
    P = (-2.3, .12)
    gira = lambda q: hacia(P, q)
    de = lambda f, rz, pitch=0, **k: (f, pisa(*P, 0, rz, pitch, **k))
    A, B, C, D = gira(ALTAR[0]), gira(ALTAR[1]), -90, 198 - 360
    primero = [de(1427, A, 18, al=(-74, 8, 0), ar=(-74, -8, 0), head=(4, 0, 0)), de(1435, A, 24, al=(-70, 6, 0), ar=(-70, -6, 0), head=(0, 0, 0)), de(1442, A, 4, al=(-128, -10, 0), ar=(-128, 10, 0), head=(-4, 0, 0)), de(1448, A, -4, head=(-2, 0, 0), **BAJOS), (1452, {}), (1457, dict(head=(4, 13, 0))), (1462, {})]
    segundo = [de(1468, B, 14, al=(-70, 6, 0), ar=(-70, -6, 0), head=(4, 0, 0)), de(1475, B, 24, head=(0, 0, 0)), de(1481, B, 2, al=(-128, -10, 0), ar=(-128, 10, 0)), de(1486, B, -15, al=(-58, -62, 0), ar=(-58, 62, 0), head=(6, 0, 0)), (1491, {}), de(1497, C, 0, head=(22, 0, 0), **BAJOS), (1501, {})]
    pica = lambda f, rz, g=20: [de(f - 6, rz, g - 26, ar=(-164, 4, 0), al=(-20, -22, 0), head=(16, 0, 0)), de(f, rz, g, ar=(-66, -8, 0), al=(12, -26, 0), head=(0, 0, 0)), (f + 1, {})]
    rompe_ = pica(1508, C) + pica(1516, C, 26)
    saca = [de(1521, C, 14, ar=(-40, 0, 0), al=(0, -14, 0), head=(16, 0, 0)), de(1528, C, 40, ar=(-96, 4, 0), al=(26, -20, 0), head=(-8, 0, 0)), (1534, {}), de(1543, C, 2, ar=(-88, -6, 0), al=(0, -5, 0), head=(10, 0, 0)), (1551, {}), de(1560, 28, 2, ar=(-82, -14, 0), al=(-12, -10, 0), head=(16, 0, 6)), (1568, {}), (1577, dict(head=(14, 14, 6))), (1585, {}), (1592, dict(head=(14, -12, 6))), (1600, {})]
    duda = [de(1608, 48, -6, ar=(-70, 16, 0), al=(-44, -56, 0), head=(-4, 12, 4)), de(1617, 48, -4, ar=(-66, 12, 0), al=(-40, -50, 0)), (1630, {}), de(1638, 40, 3, ar=(-22, 6, 0), al=(0, -5, 0), head=(6, 0, 0)), de(1646, 20, 0, head=(4, 0, -20), **BAJOS), de(1655, 20, 0, head=(12, 0, -44)), de(1666, D, 4, head=(30, 0, 0), **BAJOS), (1670, {})]
    abraza = [de(1692, D, 24, ar=(-58, -6, 0), al=(-58, 6, 0), head=(6, 0, 0)), de(1696, D, 24), de(1703, D - 60, -8, ar=(-82, -20, 0), al=(-82, 20, 0), head=(8, 0, 0)), de(1712, 58 - 360, -5, ar=(-72, -26, 0), al=(-72, 26, 0), head=(4, 0, 0))] + [(1718 + 6 * i, dict(lado=(4, -4)[i % 2], head=(6, (-9, 9)[i % 2], 0))) for i in range(3)]
    actua(p, primero + segundo + rompe_ + saca + duda + pica(1679, D) + pica(1687, D, 24) + abraza + [(1734, dict(lado=1, head=(4, 0, 0)))], ritmo(6, (1427, 1447), (1466, 1495), (1502, 1546), (1604, 1614), (1661, 1716)))
    util(6, p, "netherite_pickaxe", (1501, 1519), (1670, 1689))
    for f, c in ((1447, "sorpresa"), (1455, "aburrido"), (1466, "neutral"), (1483, "asombro"), (1493, "aburrido"), (1500, "un_ojo"), (1504, "enojado"), (1517, "sorpresa"), (1559, "neutral"), (1575, "un_ojo"), (1590, "neutral"), (1601, "parpadeo"), (1605, "sorpresa"), (1638, "neutral"), (1653, "sorpresa"), (1674, "enojado"), (1688, "feliz")):
        face(p, f, c)
    for loc, f in zip(ALTAR, (1435, 1475, 1523)):
        c = mob(6, "cofre")
        c.play([(1427, dict(loc=loc, rz=90, tapa=(0, 0, 0))), (f, {}), (f + 5, dict(tapa=(-84, 0, 0))), (f + 8, dict(tapa=(-72, 0, 0))), (f + 11, dict(tapa=(-75, 0, 0)))], ritmo(6, (1427, 1734)))
    for o, f, a, b in ((it(6, "beef", size=.6), 1440, (-4, 1, 1.4), (-3.5, .85, 2.3)), (cube(6, (-.2, -.2, -.2), (.2, .2, .2), "sculk"), 1480, (-4, -1, 1.4), (-3.5, -.9, 2.25))):
        a, b = Vector(a), Vector(b)
        move(o, [(g, dict(loc=a.lerp(b, va(g, (f, 0), (f + 7, 1.08), (f + 11, 1), (f + 20, 1), (f + 26, 0))), rot=(0, 0, 3 * (g - f)))) for g in range(f, f + 27)])
        vis(o, (f, f + 26))
    cara = utileria(6, {(0, 0, 0): "the_sift:chiseled_soulshale"}, "cara", (-4, 0, 0))
    vis(cara, (1427, 1515))
    crack(6, (-4.5, -.5, 0), 1508, 1515)
    luz = L.lamp(SH[6], "AREA", (-3.75, -.25, .92), (-4.7, 0, .35), 9, (1, .86, .98), .3)
    luz.data.volume_factor = 0
    for f, w in ((1514, 0), (1518, 9)):
        luz.data.energy = w
        luz.data.keyframe_insert("energy", frame=f)
    libro = it(6, "enchanted_book", size=.6)
    mano = bpy.data.objects.new("C06.mano", None)
    SH[6].objects.link(mano)
    p.hold(mano, "Arm:Right:Lower", (0, -.16, -.2), (90, 0, 0))
    libro.parent = mano
    move(libro, [(1427, dict(loc=(0, 0, 0), rot=(0, 0, 0))), (1568, {}), (1569, dict(rot=(0, 0, 0))), (1576, dict(rot=(0, 0, 180))), (1585, dict(rot=(0, 0, 180))), (1591, dict(rot=(0, 0, 360))), (1734, {})])
    vis(libro, (1533, 1642))
    vis(utileria(6, {(0, 0, 0): PULIDA}, "recuerdo", (-2, 1, 0)), (1427, 1686))
    crack(6, (-2.5, .5, 0), 1679, 1686)
    q = utileria(6, {(0, 0, 0): PULIDA}, "recuerdo_suelto")
    q.scale = (.5,) * 3
    T = Vector((-2, .95, .02))
    move(q, [(f, dict(loc=T.lerp(pegado(p, f, (0, -.5, .78)), smooth(f, 1694, 1703)) if f > 1692 else T + Vector((0, 0, .5 * (f - 1687) / 5 * (1 - (f - 1687) / 5))), rot=(0, 0, math.degrees(next(c for c in p.root.animation_data.action.fcurves if c.data_path == "rotation_euler" and c.array_index == 2).evaluate(f)) * smooth(f, 1694, 1703)))) for f in range(1687, 1735)])
    vis(q, (1687, 1734))
    b, F = blub(6), sobre(e, -2.7, 2)
    salto = lambda f, rz, h=.2: brinco(f, f + 10, F, F, h, (rz, rz))
    quieto = lambda f, rz, **k: (f, dict(k, loc=F, rz=rz))
    b.play(mezcla([quieto(1427, -40, tapa=(0, 0, 0)), quieto(1440, -40)], salto(1442, -62), [quieto(1457, -62), (1458, dict(tapa=(0, 0, 0))), (1462, dict(tapa=(-26, 0, 0))), (1467, {}), (1471, dict(tapa=(0, 0, 0)))], [quieto(1480, -62), quieto(1490, -20)], salto(1508, -20, .1), salto(1516, -20, .22), [quieto(1531, -20), quieto(1541, 0), quieto(1570, 0, roll=0), (1576, dict(roll=13, loc=Vector(F) + Vector((0, 0, .075)))), (1588, {}), quieto(1595, 0, roll=0), quieto(1656, 0), quieto(1666, 24)],
                  clip("blub", "flapping", 1609, 1627, 1.5), salto(1679, 24, .1), salto(1687, 24, .28), [quieto(1703, 24)], clip("blub", "happy", 1708, 1734)), ritmo(6, (1440, 1475), (1506, 1546), (1607, 1630), (1676, 1734)))
    camara(6, [(1427, (.9, -2.5, 3.2), (-3.4, .05, 1.1), 27), (1497, (.8, -2.5, 3.1), (-3.4, -.05, 1.05), 27), (1518, (.3, -1.5, 2.2), (-3.2, -.1, .95), 27), (1638, (.1, -1.45, 2.1), (-3, -.05, 1.05), 27),
               (1674, (1.1, -1.7, 2.5), (-2.3, .45, .85), 27), (1734, (1, -1.6, 2.4), (-2.2, .35, .95), 27)], (1508, .003), (1516, .006), (1679, .003), (1687, .006))
    for at, f, k, seed in (((-3.4, 0, .5), 1508, 6, 1), ((-3.4, 0, .5), 1516, 26, 2), ((-2, .45, .7), 1679, 6, 3), ((-2, .45, .7), 1687, 26, 4)):
        K.burst(6, at, f, k, .045, .04, seed=seed, life=15, **POLVO)


def c07():
    """Cuadros 18 y 19: el yunque en silencio, el golpe, el sculk que despierta y la carrera con los dos guardias detrás."""
    e = sala(7)
    p, ropa = steve(7)
    for loc in ALTAR:
        cofre(7, loc, 1735, 90, tapa=(-75, 0, 0))
    encanta(ropa[1:], 1877)
    P = (0, .95)
    de = lambda f, pitch=0, rz=0, **k: (f, pisa(*P, 0, rz, pitch, **k))
    planta = [de(1735, 6, **BAJOS, head=(26, 0, 0)), de(1740, 8, al=(-6, -12, 0), ar=(-66, -34, 0), head=(26, 0, 0)), de(1747, 20, al=(-50, 8, 0), ar=(-50, -8, 0), head=(4, 0, 0)), de(1752, 16), de(1760, -8, al=(-172, 10, 0), ar=(-172, -10, 0), head=(-6, 0, 0)), de(1765, -2, lado=-12), de(1769, -13, lado=11, head=(-2, 0, 0)), de(1772, -4, lado=0), de(1775, 34, al=(-68, 4, 0), ar=(-68, -4, 0), head=(-12, 0, 0)), (1778, {})]
    calla = [de(1784, 14, al=(-44, -26, 0), ar=(-44, 26, 0), head=(-4, 0, 0)), (1788, {}), (1793, dict(head=(-4, 0, 40))), (1799, {}), (1805, dict(head=(-4, 0, -40))), (1810, {}), de(1817, 0, al=(0, -5, 0), ar=(-20, 10, 0), head=(6, 0, 0)), de(1823, 14, ar=(-74, -14, 0), head=(12, 0, 0)), (1828, {}), de(1834, 4, head=(22, 0, 0), **BAJOS), (1855, {})]
    clang = [de(1864, -9, ar=(-176, 6, 0), al=(-24, -30, 0), head=(18, 0, 0)), (1874, {}), de(1877, 26, ar=(-54, -10, 0), al=(26, -34, 0), head=(-6, 0, 0))] + [(1879 + 2 * i, dict(lado=(5, -5)[i % 2] * (1 - i / 7), head=(-6, (-10, 10)[i % 2] * (1 - i / 7), 0))) for i in range(7)] + [
        de(1898, -4, head=(36, 0, 0), al=(-30, -44, 0), ar=(-30, 44, 0)), (1906, {}), de(1911, -6, ar=(-74, -36, 0), al=(-6, -26, 0), head=(28, 0, 0)), (1915, dict(ar=(-56, -30, 0))), (1919, dict(ar=(-76, -36, 0))), (1928, {})]
    ve = [(1933, dict(head=(0, 0, 0), ar=(-60, -30, 0))), (1938, dict(BAJOS, head=(-4, 0, 62), pitch=0)), (1944, {}), (1950, dict(head=(-4, 0, -62))), (1955, {}), (1962, dict(head=(16, 0, 34))), (1967, {}), de(1971, -13, 30, al=(-60, -70, 0), ar=(-60, 70, 0), head=(-4, 0, 0))]
    corre_ = [(f, dict(k, head=(-4, 0, va(f, (1992, 0), (2000, 62))))) for f, k in carrera(1976, 2012, (.39, .89), (4.5, .15), e, T=12, panico=1)]
    actua(p, planta + calla + clang + ve + corre_, ritmo(7, (1735, 1782), (1860, 1895), (1932, 2013)), aire=[(1778, 1818, .3), (1837, 1860, .3)])
    for f, c in ((1749, "enojado"), (1775, "golpe"), (1780, "asombro"), (1792, "mirar_izq"), (1803, "mirar_der"), (1815, "neutral"), (1846, "parpadeo"), (1849, "neutral"), (1865, "enojado"), (1877, "golpe"), (1893, "asombro"), (1908, "feliz"), (1934, "sorpresa"), (1963, "asombro")):
        face(p, f, c)
    bota(p, 1970, 1977, .16)
    y, Y = utileria(7, {(0, 0, 0): "minecraft:anvil[facing=east]"}, "yunque"), Vector((0, -.2, 0))
    gira = next(c for c in p.root.animation_data.action.fcurves if c.data_path == "rotation_euler" and c.array_index == 1)
    alza = lambda f: pegado(p, f, (0, -.62 + .6 * smooth(f, 1752, 1760), .62 + 1.34 * smooth(f, 1752, 1760)))
    S0 = alza(1771)
    move(y, [(f, dict(loc=alza(f), rot=(0, 1.3 * math.degrees(gira.evaluate(f)), 0))) for f in range(1747, 1772)] + [(f, dict(loc=S0.lerp(Y, t) + Vector((0, 0, .5 * t * (1 - t))), rot=(0, 0, 0))) for f, t in ((1772, .1), (1773, .3), (1774, .62), (1775, 1))])
    vis(y, (1747, 2012))
    o = it(7, "enchanted_book", size=.5)
    M0, M1 = Vector((-.3, .35, 1.3)), Vector((0, -.2, 1.03))
    move(o, [(f, dict(loc=M0.lerp(M1, smooth(f, 1821, 1829)), rot=(90 - 90 * smooth(f, 1821, 1829), 0, 12))) for f in range(1820, 1877)])
    vis(o, (1820, 1876))
    b, F = blub(7), Vector((-1.15, .3, 0))
    salto = lambda f, rz, h: brinco(f, f + 10, F, F, h, (rz, rz))
    quieto = lambda f, rz, **k: (f, dict(k, loc=F, rz=rz))
    OREJAS, ARRIBA = dict(left_ear=(-66, 0, -8), right_ear=(-66, 0, 8)), dict(left_ear=(0, 0, 0), right_ear=(0, 0, 0))
    b.play(mezcla([quieto(1735, 60, pitch=0)], salto(1775, 60, .24), [quieto(1787, 60, pitch=0), quieto(1818, 60), quieto(1825, 72), (1858, ARRIBA), (1864, dict(OREJAS, pitch=5)), (1876, {})], salto(1877, 72, .5), [quieto(1888, 72, pitch=0, **OREJAS), quieto(1898, 40), (1903, OREJAS), (1908, ARRIBA), quieto(1914, 180), quieto(1924, 180)], salto(1925, 180, .14), [quieto(1940, 180), quieto(1946, 90), quieto(1953, 90)],
                  brincos(1957, 9, F, (-.75, -.95, 0), (.4, -1.25, 0), (1.75, -1.05, 0), (3.1, -.95, 0), (3.97, -.97, 0), rz=90, h=.4), brincos(2004, 9, (3.97, -.97, 0), (5.2, -.98, .5), rz=90, h=.65)), ritmo(7, (1773, 1788), (1856, 1891), (1906, 2013)))
    puntos = [(-2.4, 1.6), (2.3, 2), (-2.6, -1.4), (1.3, 2.8), (-1.2, 2.9), (3.4, 2.7), (-3, .4)]
    for i, (x, v) in enumerate(puntos):
        despierta = 1903 + 4 * i
        for fase, cuando in (("inactive", (1735, despierta - 1)), ("active", (despierta, 2012))):
            vis(utileria(7, {(0, 0, 0): f"minecraft:sculk_sensor[sculk_sensor_phase={fase}]"}, f"sensor{i}_{fase}", (x, v, e.alto(x, v) + .005)), cuando)
    luce("sculk_sensor_tendril_active", .9)
    s, g = mob(7, "stalker"), mob(7, "scavenger")
    s.play(mezcla(ruta(1982, 2012, (.5, -3.4, 0), (.9, -2, 0), (1.5, -.7, 0)), clip("stalker", "run", 1982, 2012, .9)), ritmo(7, (1982, 2013)))
    g.play(mezcla([(f, dict(k, loc=(k["loc"].x, k["loc"].y, .8 + .06 * math.sin(f * .16)))) for f, k in ruta(1992, 2016, (.4, -4, 0), (.5, -2.6, 0), (1.1, -1.7, 0)) if f < 2013], clip("scavenger", "move", 1992, 2012)), ritmo(7, (1992, 2013)))
    vis_mob(s, (1982, 2012))
    vis_mob(g, (1992, 2012))
    camara(7, [(1735, (.5, -4.6, 2.2), (0, .4, 1), 27), (1890, (.5, -4.4, 2.1), (0, .4, 1), 27), (1937, (1.2, -4.5, 2.3), (.2, .4, 1), 25), (1970, (3.9, -2.9, 2), (.7, .3, .9), 23), (1988, (5.3, -1.5, 1.9), (1.9, .3, .95), 23), (2012, (7.5, -.35, 1.75), (3.6, .05, .95), 23)], (1775, .012), (1877, .02))
    for x in (-.4, .4):
        K.burst(7, (x, -.35, .05), 1775, 9, .04, .035, seed=int(20 + x * 10), life=15, **POLVO)
    K.burst(7, (0, -.2, 1.06), 1877, 26, .07, .07, seed=21, mats=("#FFFFFF", "#C9A2FF", "#8A4DFF"), life=18, sprites=("spark_2", "spark_4", "glitter_2"))
