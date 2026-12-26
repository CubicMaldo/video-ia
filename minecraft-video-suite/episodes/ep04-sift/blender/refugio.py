"""El refugio al oeste del charco: se encierra porque el Blub viene, despierta con él encima, lo saca y ya está dentro otra vez."""
from comun import *
from mc_pasos import bota, clava
from mc_vivo import PIERNA

SITIO = (-104, 105, -39)
VISTA = ((.1, -3.0, 2.15), (.04, 1.5, 1.12), 27)
COLCHON = .5725


def refugio(n, *huecos, frente=False):
    """Cuarto de 3x3 por dentro, de roca del Sift, sobre la pradera. huecos: celdas (x, z) sin bloque en la pared del fondo; frente: sin la pared de la cámara."""
    e = PRADO.pon(n, SITIO, mira((-104, -39), (-90, -39)), claro=[(0, 0, 3.8), (0, 5, 1.6), (0, 8, 1.6)])
    L.material("b_refugio", M.textura("the_sift:block/cobbled_siftslate"))
    b = Build("refugio")
    for x in range(-2, 3):
        for y in range(-2, 3):
            for z in range(-1, 4):
                if (abs(x) == 2 or abs(y) == 2 or z in (-1, 3)) and not (y == 2 and (x, z) in huecos) and not (frente and y == -2 and z >= 0):
                    b.cube(x, y, z, "refugio")
    b.done(SH[n], origin=(.5, .5, 0)).location = (0, 0, .01)
    it(n, "torch", size=.5, rel="block/torch").location = (-1.3, 1.1, .26)
    lamp(SH[n], "POINT", (-1.25, .15, 1.1), (0, 0, 0), 34, (1, .62, .3))
    cama(n)
    return e


def cama(n):
    """La cama amarilla del juego, que destaca sobre el suelo rojo. Va en el rincón derecho: x de .5 a 1.5, y de -.5 a 1.5, la almohada contra el fondo y el colchón a COLCHON."""
    M.bloques(SH[n], {(0, 0, -1): "minecraft:yellow_bed[facing=north,part=head]", (0, 0, 0): "minecraft:yellow_bed[facing=north,part=foot]"}, "cama").location = (.495, .495, .01)


def noche(n, *claves):
    """Luz de luna que entra por el hueco: (cuadro, vatios)."""
    o = lamp(SH[n], "AREA", (0, 3.4, 2.0), (0, -1, .6), 0, (.3, .6, 1), 1)
    for f, w in claves:
        o.data.energy = w
        o.data.keyframe_insert("energy", frame=f)
    lamp(SH[n], "AREA", (1.2, -2.6, 2.4), (0, .8, 1.0), 26, (.5, .72, 1), 1)


def asoma(n, b, *claves):
    """Luz que sigue al Blub b y solo lo ilumina a él, para que se lea tras el hueco: (cuadro, vatios). El borrador no tiene sombras y no la necesita."""
    if not K.FINAL:
        return
    r = bpy.data.collections.new(f"asoma_{n:02d}")
    for m in b.meshes:
        r.objects.link(m)
    o = lamp(SH[n], "AREA", (-.6, -1.8, 1.5), (0, 0, .4), 0, (.8, .9, 1), 1)
    o.light_linking.receiver_collection = r
    o.data.use_shadow, o.data.volume_factor, o.data.specular_factor = False, 0, 0
    c = o.constraints.new("COPY_LOCATION")
    c.target, c.use_offset = b.root, True
    for f, w in claves:
        o.data.energy = w
        o.data.keyframe_insert("energy", frame=f)


def polvo(n, at, f, count=12, seed=8):
    burst(n, at, f, count, .04, .02, .1, seed, ("#8E1C2E", "#5E1220", "#B0364A"), 16, (0, -.02, 0), sprites=("generic_3", "generic_5", "generic_6"))


def coloca(n, p, f0, f1, celda):
    """Bloque que Steve lleva en la mano desde f0 y encaja en la celda (x, z) del fondo en f1."""
    fin, g = Vector((celda[0], 2, celda[1] + .51)), cube(n, (0, 0, 0), (1, 1, 1), "refugio", "bloque")
    lleva = [(f, punta(p, f) + Vector((0, 0, -.04))) for f in range(f0, f1 - 3)]
    move(g, [(f, dict(loc=v, scale=.34, rot=(0, 0, 28))) for f, v in lleva] + [(f1 - 4 + i, dict(loc=lleva[-1][1].lerp(fin, i / 4), scale=.34 + .66 * i / 4, rot=(0, 0, 28 - 7 * i))) for i in range(1, 5)])
    vis(g, (f0, SHOTS[n][1]))
    polvo(n, fin - Vector((0, .55, 0)), f1, seed=f1)


def saltos(e, f0, d, xs, h=.5, **k):
    """Brincos seguidos de d cuadros por los puntos (x, y) con los pies en el suelo real."""
    q = [Vector((x, y, e.alto(x, y))) for x, y in xs]
    return mezcla(*[brinco(f0 + i * d, f0 + (i + 1) * d, a, b, h, **k) for i, (a, b) in enumerate(zip(q, q[1:]))])


def c08():
    """El Blub sale del charco directo a la puerta; Steve tapa abajo, tapa arriba en su cara, aguanta el golpe y se sacude las manos."""
    e = refugio(8, (0, 0), (0, 1), frente=True)
    camera(8, [(1221, *VISTA), (1328, (.1, -2.75, 2.1), (.04, 1.5, 1.14), 27)], "LINEAR")
    noche(8, (1221, 200), (1270, 200), (1274, 0))
    lamp(SH[8], "AREA", (.04, 1.75, 2.3), (.04, 3.2, 1.7), 16, (.8, .9, 1), .5)
    p, b = steve(8, "sorpresa"), blub(8)
    en_ = lambda g, rz, x=-.82, y=.62, **k: inclinado(x, y, 0, rz, g, **k)
    freno = dict(ll=(-26, -4, 0), lr=(10, 4, 0))
    actua(p, [(1221, dict(en_(0, 150, head=(8, 0, 22)), ar=(-34, 0, 0), al=(0, -6, 0))), (1227, dict(en_(8, 150, head=(12, 0, 24)), ar=(-46, 0, 0), al=(-6, -8, 0))), (1230, dict(en_(-3, 146, head=(0, 0, 10)), ar=(-36, 0, 0), al=(-10, -14, 0))), (1235, dict(en_(-5, 110, head=(8, 0, -72)), ar=(-40, 0, 0), al=(-24, -36, 0))), (1239, {}),
                  (1244, dict(en_(36, 142, head=(-10, 0, 10)), ar=(-48, 0, 0), al=(-20, -14, 0))), (1248, dict(en_(48, 142, head=(-20, 0, 10)), ar=(-74, 0, 0), al=(-34, -10, 0))), (1250, {}),
                  (1256, dict(en_(-3, 146, head=(12, 0, 20)), ar=(-40, 0, 0), al=(0, -14, 0))), (1262, dict(en_(-7, 152, head=(4, 0, 6)), ar=(-54, 0, 0), al=(-24, -28, 0))), (1267, dict(en_(-10, 154, x=-.78, y=.62, head=(4, 0, 6)), ar=(-62, 0, 0), al=(-50, -10, 0))),
                  (1271, dict(en_(0, 150, x=-.72, y=.72, head=(-6, 0, 0)), ar=(-92, -8, 0), al=(-92, 8, 0), pitch=10, **freno)), (1273, {}), (1275, dict(pitch=0, loc=(-.75, .66, 0), head=(12, 0, -12), ar=(-84, -8, 0), al=(-84, 8, 0))), (1279, dict(pitch=11, loc=(-.72, .7, 0), head=(-8, 0, 0), ar=(-94, -8, 0), al=(-94, 8, 0))), (1283, {}), (1285, dict(pitch=-2, loc=(-.76, .64, 0), head=(14, 0, -14), ar=(-82, -8, 0), al=(-82, 8, 0))), (1289, dict(pitch=11, loc=(-.72, .7, 0), head=(-6, 0, 4), ar=(-94, -8, 0), al=(-94, 8, 0))), (1294, dict(pitch=9, head=(0, 0, -44))), (1298, dict(pitch=5, head=(4, 0, -52), al=(-62, 4, 0))),
                  (1301, dict(FIRME, pitch=-3, rz=120, loc=(-.68, .67, 0), ar=(-50, 10, 0), al=(-34, -14, 0), head=(8, 0, -50))), (1306, dict(FIRME, pitch=3, rz=30, loc=(-.6, .6, 0), ar=(-72, 22, 0), al=(-42, -22, 0), head=(16, 0, -10)))]
                 + [(1309 + 3 * i, dict(pitch=(5, 2)[i % 2], ar=((-40, -76)[i % 2], 22, 0), al=((-76, -40)[i % 2], -22, 0), head=((18, 13)[i % 2], 0, (-14, -6)[i % 2]))) for i in range(3)]
                 + [(1320, dict(rz=16, ar=(12, 38, 0), al=(12, -38, 0), head=(-14, 9, -8), pitch=-8, lado=6)), (1328, dict(head=(-10, 7, -8), pitch=-5, lado=4))], ritmo(8, (1229, 1235), (1240, 1248), (1262, 1292), (1298, 1316)), exacto=[(1246, 1250), (1271, 1273)])
    clava(p, 1221, 1328, [("Right", 1229, 1232), ("Left", 1232, 1235), ("Right", 1239, 1242), ("Left", 1242, 1245), ("Right", 1263, 1266), ("Left", 1266, 1269), ("Left", 1298, 1300), ("Right", 1300, 1302), ("Left", 1302, 1304), ("Right", 1304, 1307)])
    for f, c in ((1233, "asombro"), (1244, "enojado"), (1296, "mirar_der"), (1302, "feliz")):
        face(p, f, c)
    coloca(8, p, 1221, 1248, (0, 0))
    coloca(8, p, 1254, 1271, (0, 1))
    camino = [(.15, 11.3), (.15, 9.3), (.12, 7.3), (.1, 5.5), (.08, 4.2)]
    b.play(mezcla([(1221, dict(loc=(.15, 11.3, e.alto(.15, 11.3)), rz=0))], saltos(e, 1222, 9, camino), brinco(1258, 1272, (.08, 4.2, 0), (.04, 3.1, .2), .75)), ritmo(8, (1221, 1276)))
    vis(b, (1221, 1272))
    asoma(8, b, (1221, 25), (1272, 25))
    polvo(8, (0, 1.4, 1.9), 1274, 8, 3)
    polvo(8, (0, 1.4, 1.7), 1284, 10, 4)


def cenital(n, claves, g=30):
    """Cámara desde arriba, inclinada g grados hacia los pies para que se vea el alto de la cama; está por encima del techo, que queda recortado. claves: (cuadro, x, y, z, lente) con (x, y) = centro del cuadro a la altura del colchón."""
    k = [(f, (x, y - (z - COLCHON) * math.tan(math.radians(g)), z), (x, y, COLCHON), l) for f, x, y, z, l in claves]
    camera(n, k, "LINEAR").data.clip_start = 3.3


def recostado(y, z, g, abre=4, x=0, rz=0, **k):
    """Espalda a g grados del suelo con la cadera en (x, y, z) y las piernas acostadas hacia donde mira: 0 = tumbado."""
    a, t = math.radians(90 - g), math.radians(rz)
    d = .7 * math.sin(a)
    return dict(dict(loc=(x + d * math.sin(t), y - d * math.cos(t), z - .7 * math.cos(a)), rz=rz, pitch=g - 90, ll=(-g, -abre, 0), lr=(-g, abre, 0)), **k)


def c09():
    """Duerme en la cama y respira con el Blub encima; despierta, grita, se lo quita de un empujón y recula sentado hasta la cabecera. El Blub cae al suelo al pie de la cama, ladea la cabeza y se sube otra vez."""
    refugio(9, frente=True)
    cenital(9, [(f, va(f, (1329, .76), (1416, .74), (1470, .75)), va(f, (1329, .32), (1390, .3), (1414, .2), (1470, .27)), 5.17 - .12 * (f - 1329) / 141, 46) for f in range(1329, 1471)])
    lamp(SH[9], "AREA", (.6, -.6, 2.7), (.6, 0, 0), 7, (.45, .68, 1), 2)
    lamp(SH[9], "SPOT", (1.2, 1.15, 2.95), (.9, 0, .3), 200, (.86, .92, 1), .2, 62).name = "foco_cama"
    p, b = steve(9, "parpadeo"), blub(9)
    aire = lambda f: .03 * (1 - math.cos(2 * math.pi * (f - 1329) / 46)) / 2
    duerme, z = range(1329, 1376, 2), COLCHON + .15
    actua(p, [(f, dict(recostado(.23, COLCHON + .19 + .4 * aire(f), 5, 0, x=.985, ll=(0, 0, 0), lr=(0, 0, 0)), al=(0, 3, 0), ar=(0, -1 + 60 * aire(f), 0), head=(0, 0, va(f, (1329, -12), (1340, -12), (1352, 13), (1366, 13), (1375, 0))))) for f in duerme]
                 + [(1379, dict(head=(13, 0, 0))), (1386, {}), (1390, dict(recostado(.23, z + .04, 9, x=.95), al=(-44, 0, 0), ar=(-20, 58, 0), head=(-8, 0, 0))), (1393, dict(recostado(.24, z + .03, 15, x=.94), al=(-70, 0, 0), ar=(-70, 6, 0), head=(18, 0, 0))), (1396, dict(recostado(.28, z + .01, 30, x=.94), al=(-116, 0, 0), ar=(-116, 0, 0), head=(4, 0, 0)))]
                 + [(1399 + 3 * i, dict(recostado(y, z + .05 * (i % 2), g, x=.93 - .01 * i, rz=3 * (i + 1) + (5, -5)[i % 2], al=((-34, -8, 0), (30, -8, 0))[i % 2], ar=((34, 20, 0), (-20, 48, 0))[i % 2], head=(6, 0, (-6, 6)[i % 2])), ll=(-g - (0, 24)[i % 2], -8, 0), lr=(-g - (24, 0)[i % 2], 8, 0))) for i, (y, g) in enumerate(((.3, 33), (.37, 40), (.44, 48), (.5, 54)))]
                 + [(1411, recostado(.55, z, 60, 8, x=.91, rz=10, al=(-20, -3, 0), ar=(-16, 62, 0), head=(-9, 0, 0))), (1414, recostado(.55, z, 58, 8, x=.91, rz=10, al=(-8, -2, 0), ar=(-8, 44, 0), head=(10, 0, 6)))]
                 + [(1418 + 4 * i, recostado(.55, z, (60, 58)[i % 2], 8, x=.91, rz=10, al=(-14, (-4, -2)[i % 2], 0), ar=(-14, (52, 42)[i % 2], 0), head=((-6, 4)[i % 2], 0, 8))) for i in range(3)]
                 + [(1431, recostado(.54, z, 62, 10, x=.91, rz=7, al=(30, -2, 0), ar=(30, 28, 0), head=(-8, 0, 14))), (1436, {})]
                 + [(1440, recostado(.55, z, 61, 12, x=.91, rz=9, al=(-40, -3, 0), ar=(-6, 54, 0), head=(-8, 0, -4))), (1444, dict(recostado(.57, z + .04, 64, 16, x=.9, rz=11, al=(-84, -8, 0), ar=(-14, 58, 0), head=(-8, 0, 6)), ll=(-104, -18, 0), lr=(-96, 20, 0))), (1449, dict(recostado(.57, z, 63, 16, x=.9, rz=11, al=(-66, -6, 0), ar=(-14, 54, 0), head=(-6, 0, -2)), ll=(-90, -18, 0), lr=(-98, 20, 0)))]
                 + [(1453 + 3 * i, dict(rz=11 + (3, -3, 0)[i % 3], head=(-6, 0, (14, -16, 12, -12, 6)[i]), al=((-78, -60)[i % 2], -7, 0), ll=((-96, -90)[i % 2], -18, 0))) for i in range(5)] + [(1470, dict(rz=11, head=(-4, 0, 0), al=(-70, -7, 0)))], ritmo(9, (1387, 1416), (1440, 1468)))
    for f, c in ((1375, "aburrido"), (1378, "parpadeo"), (1381, "sorpresa"), (1387, "asombro"), (1432, "parpadeo"), (1434, "asombro")):
        face(p, f, c)
    encima, cae, pie = Vector((.985, .02, COLCHON + .45)), Vector((.68, -.97, .15)), Vector((.95, -.3, COLCHON + .14))
    echado = dict(front_left_leg=(8, 0, 0), front_right_leg=(8, 0, 0), back_left_leg=(-20, 0, 0), back_right_leg=(-20, 0, 0))
    oreja = lambda f: 62 + (16 * math.sin((f - 1338) * .9) if 1338 <= f <= 1362 else 0)
    vuelo = [(1394 + i, dict(loc=encima.lerp(cae, i / 15) + Vector((-.8, 0, 3.4)) * (i / 15 * (1 - i / 15)), pitch=-52 + 384 * i / 15, rz=165 * i / 15)) for i in range(16)]
    b.play(mezcla([(f, dict(echado, left_ear=(0, oreja(f), 0), right_ear=(0, -oreja(f - 2), 0), loc=encima + Vector((0, 0, aire(f))), rz=0, pitch=-52, head=(0, va(f, (1329, 0), (1340, 0), (1348, 7), (1364, 7), (1372, 0)), 0))) for f in duerme], [(1390, dict(loc=encima)), (1393, {}), (1396, dict(left_ear=(0, 0, 0), right_ear=(0, 0, 0)))], vuelo, clip("blub", "sitting", 1409, 1416),
                  [(1410, dict(pitch=-28, roll=0)), (1420, {}), (1426, dict(roll=18, loc=cae + Vector((0, 0, .09)))), (1436, dict(loc=cae, roll=0))], brinco(1437, 1449, cae, pie, .4, (165, 170)), [(1449, dict(roll=0)), (1453, {}), (1459, dict(roll=-18, loc=pie + Vector((0, 0, .09)))), (1469, {})],
                  clip("blub", "flapping", 1412, 1424, 2), clip("blub", "flapping", 1451, 1469, 1.4)), ritmo(9, (1393, 1410), (1437, 1449)))
    polvo(9, (.82, 1.4, 1.3), 1411, 12, 5)


def pasea(f, t, x, y, giros, amp, **k):
    """Paseo cansado: medio paso de t cuadros hacia cada giro de la lista; empieza y acaba con los pies juntos. Las pisadas las pone clava."""
    d, out = PIERNA * math.sin(math.radians(amp)), []
    for i, rz in enumerate(giros):
        if i:
            a = math.radians((rz + giros[i - 1]) / 2)
            x, y = x + d * math.sin(a), y - d * math.cos(a)
        w = (0, 1, 0, -1)[i % 4]
        out.append((f + i * t, dict(k, loc=(x, y, -.015 * abs(w)), rz=rz, pitch=4 + 4 * abs(w), lado=(0, -3, 0, 3)[i % 4], ll=(-amp * w, 0, 0), lr=(amp * w, 0, 0), al=(-6 + 11 * w, -4, 0), ar=(-6 - 11 * w, 4, 0), head=(12 + 4 * abs(w), 3 * w, -.45 * rz))))
    return out


def c19():
    """Rompe el bloque, coge al Blub de la cama, lo saca con los brazos estirados y tapa; suspira y se pasea medio dormido hacia cámara. Su cuerpo tapa un momento el sitio donde el Blub ya está sentado: lo ve primero el público, luego él. Respingo, un paso atrás y mirada a cámara."""
    e = refugio(19, (0, 1), frente=True)
    ojo = lambda f: ((va(f, (1471, .1), (1550, .1), (1612, -.22)) - .0002 * (f - 1471), va(f, (1471, -3), (1550, -2.85), (1612, -3.4)) + .0005 * (f - 1471), va(f, (1471, 2.15), (1550, 2.1), (1612, 1.95))),
                     (va(f, (1471, .04), (1550, .04), (1612, .43), (1645, .43), (1672, .58)), 1.5, va(f, (1471, 1.12), (1550, 1.1), (1612, .45))), 27)
    camera(19, [(f, *ojo(f)) for f in range(1471, 1691)], "LINEAR")
    noche(19, (1471, 0), (1475, 0), (1476, 200), (1519, 200), (1523, 0))
    p, b = steve(19, "enojado"), blub(19)
    asoma(19, b, (1504, 0), (1507, 25), (1523, 25), (1524, 0))
    pie = lambda g, rz, x=-.1, y=.62, **k: inclinado(x, y, 0, rz, g, **k)
    anda = pasea(1554, 6, -.5, .46, (12, 6, 10, 24, 38, 46, 48, 40, -12), 17.8)
    x, y, _ = anda[-1][1]["loc"]
    actua(p, [(1471, dict(pie(0, 180), ar=(-124, 0, 0), al=(0, -8, 0), head=(0, 0, 0))), (1475, dict(ar=(-80, 0, 0), pitch=8, al=(14, -12, 0))), (1478, dict(pitch=-3, ar=(-34, 0, 0), al=(0, -8, 0))),
                  (1483, dict(pie(4, 84, x=-.04, y=.56, head=(4, 0, -10)), al=(-60, -14, 0), ar=(-60, 14, 0))), (1487, dict(pie(17, 78, x=0, y=.54, head=(8, 0, -16)), al=(-52, 5, 0), ar=(-52, -5, 0))), (1490, dict(pie(20, 78, x=0, y=.54, head=(4, 0, -16)), al=(-54, 5, 0), ar=(-54, -5, 0))),
                  (1495, dict(pie(-9, 92, x=-.1, y=.52, head=(6, 0, -50)), al=(-92, 5, 0), ar=(-92, -5, 0))), (1498, dict(pie(-6, 122, x=-.3, y=.5, head=(4, 0, -60)), al=(-84, 5, 0), ar=(-84, -5, 0))), (1502, dict(pie(-13, 162, x=-.5, y=.5, head=(8, 0, -80)), al=(-100, 5, 0), ar=(-100, -5, 0))), (1505, dict(pie(18, 156, x=-.5, y=.72), al=(-120, 5, 0), ar=(-120, -5, 0), lr=(24, 0, 0), ll=(-16, 0, 0), head=(0, 0, -30))), (1509, dict(pitch=13, al=(-104, 5, 0), ar=(-96, -5, 0))),
                  (1513, dict(pie(-2, 150, x=-.62, y=.66), al=(0, -10, 0), ar=(-40, 0, 0), head=(6, 0, 10))), (1517, dict(ar=(-62, 0, 0), al=(-40, -8, 0), pitch=-10)), (1521, dict(ar=(-92, -6, 0), al=(-92, 6, 0), pitch=9, head=(-4, 0, 0))), (1524, {}), (1527, dict(pitch=2, ar=(-60, -2, 0), al=(-60, 2, 0))),
                  (1531, dict(FIRME, pitch=-2, rz=108, loc=(-.58, .58, 0), ar=(-40, 8, 0), al=(-30, -10, 0), head=(6, 0, -40))), (1537, dict(FIRME, pitch=3, rz=26, loc=(-.5, .46, 0), ar=(-74, 22, 0), al=(-44, -22, 0), head=(16, 0, -8))), (1540, dict(pitch=5, ar=(-42, 22, 0), al=(-76, -22, 0), head=(18, 0, -12))), (1543, dict(pitch=2, ar=(-72, 22, 0), al=(-46, -22, 0), head=(12, 0, -4))),
                  (1548, dict(rz=20, pitch=-7, ar=(6, 16, 0), al=(6, -16, 0), head=(-14, 0, 0)))] + anda
                 + [(1608, dict(pitch=3, head=(2, 5, 0), lado=2, al=(-3, -4, 0), ar=(-3, 4, 0))), (1622, {}), (1632, dict(head=(2, 0, -4), lado=0)), (1643, dict(head=(6, 0, -58))), (1646, {}),
                    (1649, dict(inclinado(x, y, 0, -14, 14, head=(-6, 0, -58)), al=(-30, -16, 0), ar=(-30, 16, 0))), (1653, dict(FIRME, loc=(x + .01, y, .03), rz=-36, pitch=-6, ll=(-14, -12, 0), lr=(12, 12, 0), al=(-60, -58, 0), ar=(-40, 50, 0), head=(-4, 0, -40))), (1657, dict(inclinado(x + .02, y, 0, -54, 6, head=(-4, 0, -24)), al=(-44, -46, 0), ar=(-10, 40, 0))),
                    (1660, dict(inclinado(x + .02, y, 0, -58, 18, head=(-12, 0, -18)), al=(-26, -30, 0), ar=(4, 26, 0))), (1665, dict(loc=(x + .13, y + .03, -.01), rz=-62, pitch=-7, ll=(8, 0, 0), lr=(-8, 0, 0), al=(-66, -14, 0), ar=(-58, 14, 0), head=(4, 0, -14))), (1669, dict(FIRME, loc=(x + .22, y + .06, 0), pitch=-5, al=(-58, -12, 0), ar=(-52, 12, 0), head=(6, 0, -14))), (1672, {}),
                    (1678, dict(rz=-36, pitch=0, head=(4, 0, 18), al=(-24, -8, 0), ar=(-24, 8, 0))), (1683, dict(pitch=6, head=(10, 0, 20), al=(-6, -3, 0), ar=(-6, 3, 0))), (1690, dict(pitch=5, head=(8, 4, 20)))],
                 ritmo(19, (1471, 1510), (1515, 1522), (1526, 1548), (1646, 1671)), exacto=[(1520, 1524)], aire=[(1626, 1646, 0)])
    bota(p, 1649, 1657, .2)
    I, D = "Left", "Right"
    clava(p, 1471, 1649, [(D, 1478, 1481), (I, 1481, 1484), (I, 1493, 1496), (D, 1496, 1499), (I, 1499, 1502), (D, 1502, 1505), (I, 1509, 1512), (D, 1512, 1515), (I, 1527, 1530), (D, 1530, 1533), (I, 1533, 1536), (D, 1536, 1539),
                          (I, 1554, 1560), (D, 1562, 1572), (I, 1574, 1584), (D, 1586, 1596), (I, 1597, 1603)])
    clava(p, 1657, 1690, [(D, 1661, 1665), (I, 1665, 1669), (D, 1672, 1675), (I, 1675, 1678)])
    for f, c in ((1487, "golpe"), (1507, "enojado"), (1532, "feliz"), (1548, "parpadeo"), (1556, "aburrido"), (1586, "parpadeo"), (1590, "aburrido"), (1604, "feliz"), (1622, "neutral"), (1627, "mirar_izq"), (1644, "asombro"), (1673, "parpadeo"), (1676, "aburrido"), (1685, "parpadeo"), (1687, "aburrido")):
        face(p, f, c)
    tapa = cube(19, (-.5, 1.5, 1.01), (.5, 2.5, 2.01), "refugio", "tapa")
    vis(tapa, (1471, 1474))
    polvo(19, (0, 1.6, 1.5), 1475, 26, 6)
    coloca(19, p, 1509, 1521, (0, 1))
    entra, dentro = 1575, Vector((-.65, 1.1, .01))
    agarre = lambda f: (punta(p, f) + punta(p, f, "Left")) / 2 + Vector((0, 0, -.42))
    cama_, alza = Vector((*agarre(1489).xy, COLCHON)), Vector((0, 0, .08))
    lleva = [(f, dict(loc=Vector((*agarre(f).xy, max(COLCHON, agarre(f).z))), rz=math.degrees(p.root.rotation_euler.z) + 180)) for f in range(1489, 1506)]
    sale = lleva[-1][1]["loc"]
    fuera = [(1505 + i, dict(loc=sale.lerp(Vector((0, 4.6, 0)), i / 9) + Vector((0, 0, 1.4 * i / 9 * (1 - i / 9))), rz=360)) for i in range(1, 10)]
    b.play(mezcla([(1471, dict(loc=cama_, rz=244, roll=0)), (1476, {}), (1481, dict(roll=14, loc=cama_ + alza)), (1486, {}), (1488, dict(roll=0, loc=cama_, rz=256))], lleva, fuera, brinco(1514, 1524, (0, 4.6, 0), (0, 3.2, 0), .8),
                  [(entra - 1, dict(loc=(0, 3.2, 0), rz=360)), (entra, dict(loc=dentro, rz=368, roll=0)), (1610, {}), (1617, dict(roll=16, rz=372, loc=dentro + alza)), (1640, {}), (1647, dict(roll=0, loc=dentro)), (1672, {}), (1679, dict(roll=-14, loc=dentro + alza)), (1690, {})],
                  clip("blub", "sitting", entra, 1690), clip("blub", "flapping", 1472, 1486), clip("blub", "flapping", 1612, 1630, 1.3), clip("blub", "flapping", 1670, 1690, 1.3)), ritmo(19, (1487, entra + 1)))
