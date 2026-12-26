"""La regla, el ritual del portal, la pradera y el Blub que asoma."""
from comun import *
from mc_vivo import _curva


def c01():
    e = PRADO.pon(1, (-83, 103, -42), mira((-90, -42), (-81, -42)), claro=[(0, .4, 1.5), (-1.2, -.6, .9), (0, -3.5, 2)])
    p, z = steve(1, "sorpresa"), e.alto(.1, .35)
    q = lambda g: cuclillas(.1, .45, z, -16, g)
    actua(p, [(1, dict(q(26), ar=(-78, 14, 0), al=(-24, -4, 0), head=(2, 14, 6))), (5, dict(ar=(-70, 14, 0))), (9, dict(ar=(-58, 14, 0))), (12, {}), (15, dict(q(10), ar=(-112, 20, 0), al=(-8, -8, 0), head=(18, 8, 6))), (24, dict(ar=(-104, 20, 0))), (45, {}),
            (54, dict(q(22), ar=(-46, 16, 0), al=(-22, -4, 0), head=(6, 14, 6))), (66, dict(head=(-16, 12, 14))), (75, dict(head=(-18, 12, 16))), (80, {}), (84, dict(q(25), head=(-4, 12, 16), ar=(-60, 24, 0))), (89, dict(q(19), head=(-20, 12, 15), ar=(-136, -34, 0))),
            (93, dict(head=(-18, 14, 4), ar=(-132, -18, 0))), (97, dict(head=(-18, 8, 24), ar=(-132, -50, 0))), (101, dict(head=(-18, 14, 6), ar=(-132, -20, 0))), (105, dict(head=(-18, 9, 20), ar=(-132, -46, 0))), (108, dict(head=(-20, 12, 14), ar=(-130, -30, 0)))], [(1, 12, 2), (12, 45, 6), (45, 109, 2)], exacto=[(1, 24)])
    for f, c in ((45, "triste"), (66, "neutral"), (83, "parpadeo"), (87, "neutral")):
        face(p, f, c)
    m = Vector((-.42, -.95, 0))
    a = it(1, "golden_apple", size=.46)

    def oro(nt):
        im = nt.nodes.new("ShaderNodeTexImage")
        im.image, im.interpolation = S._tira("manzana_dorada", [L.pixels(L.TX + "item/golden_apple.png")]), "Closest"
        return im.outputs[0]
    a.data = a.data.copy()
    a.data.materials[0] = S._emision("manzana_dorada", oro, 1)
    cae = [(f, dict(loc=punta(p, f) - Vector((0, .04, .2)), rot=(0, 0, 0))) for f in range(1, 5)]
    s = cae[-1][1]["loc"]
    cae += [(4 + i, dict(loc=Vector((*s.lerp(m, i / 7).xy, s.z + (m.z - s.z) * (i / 7) ** 2)), rot=(0, 40 * i / 7, 0))) for i in range(1, 8)]
    move(a, cae + [(16, dict(loc=m + Vector((0, 0, .02)), rot=(12, 52, 0))), (30, dict(loc=m + Vector((0, 0, .03)), rot=(8, 60, 0))),
                   (60, dict(loc=m - Vector((0, 0, .08)), rot=(6, 36, 0))), (108, dict(loc=m - Vector((0, 0, .2)), rot=(6, 22, 0)))])
    camera(1, [(1, (-.75, -4.2, 1.8), (-.15, -.6, .06), 36), (45, (-.7, -4.1, 1.7), (-.15, -.6, .08), 36), (66, (-.6, -3.9, 1.4), (-.12, -.5, .16), 36), (108, (-.55, -3.7, 1.35), (-.12, -.5, .18), 36)])
    for f, s in ((11, 1), (17, 2), (30, 3), (52, 4), (74, 5), (92, 6)):
        burst(1, m - Vector((0, 0, .06)), f, 12 if f < 20 else 5, .03, .07, .05, s, ("#FFE36B", "#F2A93B", "#5FE9F0", "#E65FE2"), 16)
    for i in range(16):
        f, dx = 12 + 6 * i, .16 * math.sin(i * 2.4)
        h = vis(particula(1, "flame" if i % 3 == 0 else f"generic_{7 - i % 4}", .13 if i % 3 == 0 else .16), (f, min(f + 20, 108)))
        move(h, [(f, dict(loc=m + Vector((dx, -.03, .1)))), (f + 20, dict(loc=m + Vector((dx * 1.4, -.03, .62 if i % 3 else .34))))])


def marco(n, e, prende=None):
    """Borde encendido del portal, como en el juego cuando sale el Singer. Con `prende` = (a, b) se enciende entre esos cuadros, del centro del piso
    hacia los lados y de ahí al dintel. Devuelve sus dos luces."""
    a, b = CIUDAD.portal.min(0), CIUDAD.portal.max(0) + 1
    m, g, x, medio = S.liso("borde_portal", (190, 255, 250), 1.3), .09, a[0] + .98, (a[2] + b[2]) / 2
    for z in (a[2], b[2]):
        vuelta, t = [e.aqui(x, *q) for q in ((a[1], medio), (a[1], z), (b[1], z), (b[1], medio))], 0
        total = sum((q - p).length for p, q in zip(vuelta, vuelta[1:]))
        for p, q in zip(vuelta, vuelta[1:]):
            d, u = q - p, (q - p).length / total
            o = S.plano(SH[n], "borde", [[(0, 0, -g), (d.x, 0, -g), (d.x, 0, g), (0, 0, g)] if abs(d.x) > 1 else [(-g, 0, 0), (g, 0, 0), (g, 0, d.z), (-g, 0, d.z)]], m)
            o.location = p
            if prende:
                f0, f1 = (round(prende[0] + (prende[1] - prende[0]) * k) for k in (t, t + u))
                move(o, [(f0, dict(scale=(.05, 1, 1) if abs(d.x) > 1 else (1, 1, .05))), (f1, dict(scale=1))])
                vis(o, (f0, SHOTS[n][1]))
            t += u
    return [lamp(SH[n], "POINT", e.aqui(962.6, -33, z), e.aqui(962, -36, z), 60, (.45, .95, 1)) for z in (-744, -728)]


def brilla(luz, *claves):
    """Potencia de una luz por claves (cuadro, vatios)."""
    for f, w in claves:
        luz.data.energy = w
        luz.data.keyframe_insert("energy", frame=f)
    return luz


def pasos(f0, f1, a, b, rz, n=1, tramo=(0, 1), alza=.09, **k):
    """n pasos cortos de a hasta b en cualquier dirección sin cambiar el giro: un pie se adelanta, el otro se junta y el que apoya no se mueve.
    `tramo` hace solo esa parte del recorrido: (0, .5) deja el pie adelantado y (.5, 1) junta el otro."""
    a, b, t, out = Vector(a), Vector(b), math.radians(rz), []
    s = (b - a) / n
    frente, der = s.x * math.sin(t) - s.y * math.cos(t), -s.x * math.cos(t) - s.y * math.sin(t)
    guia, otra = ("lr", "ll") if der >= 0 else ("ll", "lr")
    for f in range(f0, f1 + 1):
        g = (f - f0) / (f1 - f0)
        g = tramo[0] + (tramo[1] - tramo[0]) * (g + g * g * (3 - 2 * g)) / 2
        i = min(int(g * n), n - 1)
        c, pose, baja = g * n - i, {}, 0
        for pierna, u in ((guia, 2 * c), (otra, 2 * c - 1)):
            u = min(1, max(0, u))
            d = u * u * (3 - 2 * u) - c
            pose[pierna] = (-math.degrees(math.asin(d * frente / .7)), math.degrees(math.asin(d * der / .7)), 0, 0, 0, alza * math.sin(math.pi * u))
            if u in (0, 1):
                baja = max(baja, .7 - math.sqrt(.49 - (d * s.length) ** 2))
        out.append((f, dict(pose, loc=a + s * (i + c) - Vector((0, 0, baja)), **(k if f == f0 else {}))))
    return out


def trenza(poses, *tramos):
    """Une poses clave con tramos de un cuadro por clave (`pasos`) sin que estos congelen el resto del cuerpo: ahí cada parte sigue su curva entre poses."""
    cur, partes, out = {}, {}, dict(poses)
    for f, k in poses:
        cur.update(k)
        for c, v in cur.items():
            partes.setdefault(c, []).append((f, tuple(v) if hasattr(v, "__len__") else (v,)))
    for f, k in (x for t in tramos for x in t):
        out[f] = {**out.get(f, {}), **k}
        for c, v in partes.items():
            fs, vs = zip(*v)
            if c not in out[f] and fs[0] <= f <= fs[-1]:
                q = [_curva(fs, w)[f - fs[0]] for w in zip(*vs)]
                out[f][c] = tuple(q) if len(q) > 1 else q[0]
    return sorted(out.items())


def enfoca(n, *claves, pisadas=(), a=.003, b=.006):
    """Cámara con las claves (cuadro, posición, objetivo, lente) unidas sin frenar en las intermedias y con un temblor en cada pisada. Una última clave pasado el corte la deja viva."""
    fs = [k[0] for k in claves]
    c = [_curva(fs, v) for v in zip(*((*k[1], *k[2], k[3]) for k in claves))]
    return camera(n, tiembla([(fs[0] + i, v[:3], v[3:6], v[6]) for i, v in enumerate(zip(*c)) if fs[0] + i <= SHOTS[n][1] + 1], pisadas, a, b), "LINEAR")


def sonoros(n, e, cambio=None):
    """Los ocho sonorous_deepslate de la consola, cada uno bajo su note_block, en modo note. Con `cambio` empiezan en horn y desde ese cuadro pasan a note uno por uno,
    del centro hacia fuera, soltando partículas del bloque, como convertHornToNote del mod. Crear antes la cámara del plano."""
    a, b = SHOTS[n]
    for modo in ("horn", "note") if cambio else ("note",):
        f = Path(tempfile.gettempdir()) / f"sonoro_{modo}.npz"
        np.savez(f, bloques=np.zeros((1, 1, 1), int), nombres=[f"the_sift:sonorous_deepslate[mode={modo}]"], esquina=(965, -42, 0))
        me = M.terreno(CIUDAD.col, f, (0, 0, 0), nombre=f"sonoro_{modo}", material=S.material).data
        for i, z in enumerate((-737, -735, -739, -733, -741, -731, -743, -729)):
            t = cambio + 4 * i if cambio else a
            o = bpy.data.objects.new(f"sonoro_{modo}{n}_{i}", me)
            o.matrix_world = e.matriz @ Matrix.Translation((0, -z, 0))
            SH[n].objects.link(o)
            vis(o, (a, t - 1) if modo == "horn" else (t, b))
            if modo == "note" and cambio:
                burst(n, e.aqui(966.15, -41.3, z + .5), t, 10, .04, .05, seed=i, mats=("#63636A", "#3E3D45", "#BCC49A"), life=16, sprites=("generic_0", "generic_2", "generic_4"))


def singer(gesto, *puntos):
    """Claves de una animación del Singer con el tiempo repartido a mano: puntos = (cuadro, segundo de la animación del mod)."""
    fs, ss = zip(*puntos)
    return [clip("singer", gesto, f, f, desde=float(np.interp(f, fs, ss)))[0] for f in range(fs[0], fs[-1] + 1)]


def se_va(antes, *puntos, cruce=7, vueltas=.3):
    """"disappear" del mod: sube los brazos, gira cada vez más rápido y se hunde. Sale de la pose `antes` en `cruce` cuadros;
    `vueltas` reduce el giro, que a esta velocidad parpadearía."""
    out, nada = [], (0,) * 6
    for i, (f, k) in enumerate(singer("disappear", *puntos)):
        x, y, z, *d = k["body"]
        k["body"], t = (x, y, z * vueltas, *d), smooth(i, 0, cruce)
        for h in {*k, *antes}:
            a, b = (q.get(h, (1, 1, 1) if h.startswith("s_") else nada) for q in (antes, k))
            k[h] = tuple(p + (q - p) * t for p, q in zip(a, b))
        out.append((f, k))
    return out


def nota(f, lado, antes=4, fuerza=1):
    """Golpe a un note_block con el brazo `lado` (-1 izquierdo, 1 derecho), cada uno al suyo: el hombro se va atrás con el brazo en alto, entra con todo el torso y rebota."""
    k, otro = ("ar", "al")[::lado]
    return [(f - antes, {k: (-166, -18 * lado, 0), otro: (-24, lado * -14, 0), "rz": 180 + 8 * lado, "pitch": -8 * fuerza, "head": (-20, 0, -8 * lado)}),
            (f, {k: (-96, 0, 0), otro: (24, lado * -20, 0), "rz": 180 - 22 * lado, "pitch": 10 * fuerza, "head": (-6, 0, 10 * lado)}), (f + 1, {}),
            (f + 3, {k: (-104, -8 * lado, 0), otro: (-60, 0, 0), "rz": 180 - 8 * lado, "pitch": 0})]


def c21():
    """2b y 2c en una toma: la cámara no cambia de sitio. Empieza cerrada sobre Steve, sube con los aros del cuerno hasta el Singer, baja un momento a ver a Steve
    echarse atrás, vuelve para el apoyo y el salto, se abre con el impacto y sigue abriendo nota a nota, en el orden de la melodía del mod, hasta los ocho rayos.
    Mira a los lados, toma aire y sopla: los bloques pasan a modo nota y el marco se enciende. El Singer sale como en el mod (SingerSummoner y la animación "appear"),
    del centro del piso del portal, y Steve responde a cada aro de su canto con un golpe que enciende un rayo."""
    e = CIUDAD.pon(21, (967, -42, -736), mira((976, -736), (960, -736)), portal=False, radio=0)
    GOLPES, SALE, CAE, SUELTA = (358, 371, 383, 393, 402, 410, 417, 425), 180, 334, 188
    for l in marco(21, e, (168, 190)):
        brilla(l, (109, 6), (166, 8), (190, 70), (204, 46), (450, 60))
    p, z = steve(21), e.alto(0, 1)
    vis(mano(p, it(21, "goat_horn", size=.72), (0, -115, 90), (.05, -.14, .02)), (109, 343))
    en_pie = lambda x=0, y=.95, dz=0: (x, y, z + dz)
    sopla = [(f, dict(ar=(-118 - 4 * (i % 2), -8, 0), pitch=5 + i * .7 - 3 * (i % 2), rz=116 + 2 * (i % 2), head=(-16 - i, 0, 0))) for i, f in enumerate(range(156, 185, 4))]
    sitio, T = lambda i, dz=0: en_pie((-.22, .22)[i % 2], .78, dz), .62
    toca = [nota(f, (-1, 1)[i % 2], 5 if i < 3 else 4 if i < 5 else 3, 1.5 if i == 7 else 1) for i, f in enumerate(GOLPES)]
    lados = [pasos(a + 2, b - 1, sitio(i), sitio(i + 1), 180, alza=.13) for i, (a, b) in enumerate(zip(GOLPES, GOLPES[1:-1]))]
    actua(p, trenza(mezcla([(109, dict(loc=en_pie(), rz=108, pitch=3, ar=(-44, -10, 0), al=(-10, -10, 0), head=(2, 0, -52))), (116, {}), (122, dict(rz=118, head=(0, 0, 58))), (128, {}), (133, dict(head=(-26, 0, 30))), (137, {}),
                     (141, dict(ar=(-66, -14, 0), head=(26, 0, -10), pitch=5)), (145, {}), (151, dict(pitch=-10, ar=(-112, -8, 0), al=(10, -18, 0), head=(-28, 0, 0))), (153, {})], sopla,
                    [(SUELTA, dict(pitch=13, ar=(-106, -4, 0), head=(-6, 0, 0), al=(16, -14, 0))), (195, dict(pitch=0, rz=126, ar=(-64, -4, 0), al=(-2, -8, 0), head=(-14, 0, 20))), (202, dict(rz=132, head=(-26, 0, 36))), (212, dict(pitch=5, al=(-12, -20, 0), head=(-24, 0, 38))), (247, {}),
                     (251, dict(pitch=-4, al=(-58, -50, 0), ar=(-62, 30, 0), head=(-30, 0, 34))), (255, dict(pitch=-6)), (261, dict(pitch=2, al=(-24, -26, 0), ar=(-50, 8, 0), head=(-34, 0, 36))), (267, dict(head=(-36, 9, 38))), (CAE - 14, {}),
                     (CAE, dict(pitch=-5, rz=142, al=(-60, -44, 0), ar=(-56, 34, 0), head=(-36, 0, 32))), (CAE + 2, dict(loc=en_pie(0, T, .08))), (CAE + 5, dict(loc=en_pie(0, T), rz=154, pitch=5, al=(-14, -16, 0), ar=(-40, 8, 0))),
                     (343, dict(rz=180, pitch=0, ar=(-36, -30, 0), al=(-4, -8, 0), head=(-26, 0, 0)))], *toca,
                    [(420, dict(loc=sitio(0), ll=(0, 0, 0), lr=(0, 0, 0))), (422, dict(loc=en_pie(0, .74, .24), ll=(0, -20, 0), lr=(0, 20, 0))), (425, dict(loc=en_pie(.22, .69), ll=(0, 0, 0), lr=(0, 0, 0))),
                     (433, dict(al=(-20, -30, 0), ar=(-40, 30, 0), rz=180, pitch=-4, head=(-30, 0, 0))), (444, dict(al=(-2, -8, 0), ar=(-2, 8, 0), pitch=-3, head=(-38, 0, 8))), (450, dict(head=(-40, 0, -8)))]),
                    pasos(251, 259, en_pie(), en_pie(0, T), 134), pasos(343, 352, en_pie(0, T), sitio(0), 180), *lados, pasos(433, 442, en_pie(.22, .69), en_pie(.05, .52), 180)),
          ritmo(21, (341, 432)), exacto=[(251, 259), (343, 445)])
    s, q = mob(21, "singer"), e.aqui(960.28, -34, -736)
    sale = singer("appear", (SALE, .1), (194, .75), (204, 1.25), (211, 1.75), (219, 2.25), (247, 3.25), (251, 3.46), (266, 4.04), (288, 4.875), (294, 5.25), (305, 5.67), (311, 5.92), (327, 6.5), (CAE, 6.75), (344, 7.3))
    for f, k in sale:
        k["loc"] = q + Vector((0, .42 * (1 - smooth(f, 311, CAE)), 0))
    canta = singer("sing", (344, 0), (405, 2.2))
    s.play(mezcla([(109, dict(loc=q, rz=0, talla=1.2))], sale, canta, se_va(canta[-1][1], (405, 0), (420, 1.25), (423, 2.1), (444, 5)), [(450, {})]), [(109, 451, 1)])
    s.huesos["body"]["encoge_ok"] = "animación disappear del mod"
    for o in s.meshes:
        vis(o, (SALE, 444))
    ojo = (0, -11, 4.8)
    enfoca(21, (109, ojo, (0, 1.5, 1.95), 78), (150, ojo, (0, 1.5, 2), 85), (160, ojo, (0, 1.734, 2.376), 78.3), (168, ojo, (0, 2.138, 3.008), 66.7), (175, ojo, (0, 2.525, 3.621), 55.6),
           (182, ojo, (.05, 2.8, 5), 53), (200, ojo, (.39, 3, 8), 104), (212, ojo, (.39, 3, 8.15), 113), (222, ojo, (.39, 3, 8.6), 118), (240, ojo, (.39, 3, 8.65), 122), (252, ojo, (0, 3, 1.5), 78), (263, ojo, (0, 3, 1.6), 80),
           (275, ojo, (.39, 3, 8.6), 104), (311, ojo, (.39, 3, 8.8), 100), (325, ojo, (.39, 3, 9), 94), (CAE, ojo, (.39, 3, 8.9), 90), (348, ojo, (-3.4, 3, 5.2), 30.5), (371, ojo, (-3.1, 3, 5.4), 29), (383, ojo, (-.4, 3, 6.1), 22.5), (393, ojo, (0, 3, 6.25), 20.5), (402, ojo, (0, 3, 6.42), 19.6),
           (410, ojo, (0, 3, 6.52), 18.4), (417, ojo, (0, 3, 6.62), 16.9), (426, ojo, (0, 3, 6.65), 16.4), (475, ojo, (0, 3, 6.7), 15.4), pisadas=(219, CAE), a=.004, b=.013)
    for i, c in enumerate(ARCOIRIS):
        x, y, z1 = e.aqui(965.5, -40, -728.5 - 2 * i)
        f, tinte = GOLPES[[0, 2, 6, 5, 4, 1, 3, 7].index(i)], "#%02X%02X%02X" % c
        k = cube(21, (x - .13, y - .13, z1), (x + .13, y + .13, z1 + 26), "#FFFFFF", "rayo")
        move(k, [(f, dict(loc=(x, y, z1 + 1), scale=(.5, .5, 2))), (f + 2, dict(loc=(x, y, z1 + 4), scale=(.46, .46, 8))), (f + 5, dict(loc=(x, y, z1 + 13), scale=(.4, .4, 26))), (f + 12, dict(scale=(.26, .26, 26)))])
        for luz in (k, *K.emisor(21, k, c, alcance=14)):
            vis(luz, (f, 450))
        vis(brilla(lamp(SH[21], "POINT", (x, y - 1.2, z1 + 1.2), (x, y, z1), 0, tuple(S.lineal(c))[:3]), (f, 130), (f + 9, 36), (450, 44)), (f, 450))
        aro, boca = K._de_ichor(21, "sound_wave", "#FFFFFF", .3, 1.6), q + Vector((0, -.4, 2.9))
        move(aro, [(f - 15 + j, dict(loc=boca.lerp(Vector((x, y, z1 + .3)), j / 14), scale=.3 + .5 * j / 14)) for j in range(15)])
        vis(aro, (f - 15, f - 1))
        n = K._de_ichor(21, "note", tinte, .8, 2.4)
        move(n, [(f + j, dict(loc=(x * .93 + .6 + .12 * math.sin(j / 3), y - .7, z1 + .6 + 1.6 * (1 - (1 - j / 20) ** 2)))) for j in range(21)])
        vis(n, (f, min(f + 20, 450)))
        gotas(21, punta(p, f, ("Left", "Right")[GOLPES.index(f) % 2]), f, 8, .07, .05, i, 11, talla=2.6, mats=(tinte, "#FFFFFF"), sprites=("glitter_0", "generic_0"))
    brilla(lamp(SH[21], "AREA", (0, -3.5, 4.2), (0, 0, 1), 150, (.7, .86, 1), 3), (109, 90), (160, 95), (190, 150))
    lamp(SH[21], "AREA", q + Vector((-1.5, -4, 3)), q + Vector((0, 0, 1.2)), 45, (1, .9, .74), 2.5)
    brilla(lamp(SH[21], "POINT", (0, 3.4, 5.5), (0, 3.4, 5), 0, (.45, .95, 1)), (166, 0), (188, 45), (204, 26))
    brilla(lamp(SH[21], "POINT", (0, 1.2, 2.3), (0, 1.2, 0), 4, (.4, .95, 1)), (155, 4), *[(f, 26 - 14 * (i % 2)) for i, f in enumerate(range(158, 190, 4))], (200, 8))
    sonoros(21, e, 158)
    for i, f in enumerate((158, 167, 176)):
        o, a, b = K._de_ichor(21, "sound_wave", "#BFF8FF", .3, 1.5), punta(p, f), q + Vector((0, -.8, 1.4))
        move(o, [(f + j, dict(loc=a.lerp(b, j / 18), scale=.25 + .9 * j / 18)) for j in range(19)])
        vis(o, (f, f + 18))
    S.plano(SH[21], "fondo", [[tuple(e.aqui(930.2, y, z)) for y, z in ((-90, -640), (-90, -830), (80, -830), (80, -640))]], S.liso("fondo_ciudad", (13, 19, 27), 1))
    for i, f in enumerate((*range(SALE, 300, 3), *range(423, 443, 2))):
        gotas(21, q + Vector((.75 * math.sin(i * 2.4), -.45, .08)), f, 8, .05, .07, i, 15, talla=4 + 1.5 * (i % 3), mats=("#FFFFFF", "#9FF3FF", "#39D3E6", "#1B8FA6"), sprites=("sift_portal_fragment",))
    polvo = dict(mats=("#59616C", "#3C434D", "#7C8792"), sprites=("generic_0", "generic_1", "generic_2"))
    for i, (f, x) in enumerate(((160, -1.2), (166, 1.6), (172, -.4), (178, 2.1), (184, -1.9), (211, -.9), (219, 1), (CAE, -1.4), (CAE, 0), (CAE, 1.4), (CAE + 2, -2.6), (CAE + 2, 2.6))):
        gotas(21, (x, 4.3, 7.9), f, 7 if f < 300 else 10, .03, .015 if f < 300 else .05, 40 + i, 24, talla=3.5, **polvo)
    for i, (f, at) in enumerate(((255, (.2, .6, .05)), (259, (-.1, .55, .05)), (CAE + 5, (0, .6, .05)), (425, (.5, .4, .05)))):
        burst(21, at, f, 7, .035, .02, seed=60 + i, life=12, **polvo)


def c23():
    """2d: el destello del portal lo echa atrás, baja el brazo, mira, duda, consulta a cámara, se encoge de hombros y entra de un salto."""
    e = CIUDAD.pon(23, (962, -35, -736), mira((976, -736), (960, -736)), radio=0)
    marco(23, e)
    p = steve(23, "sorpresa")
    empuja = lambda *t: pasos(*t[:2], (0, .5, 0), (0, -.1, 0), t[4], tramo=t[2:4])
    actua(p, trenza(mezcla([(451, dict(rz=224, pitch=-4, al=(-60, -30, 0), ar=(-90, 10, 0), head=(-4, 0, -26))), (455, dict(pitch=-14, al=(-136, 16, 0), ar=(-150, 30, 0), head=(20, 0, 26))), (459, dict(pitch=6, head=(22, 0, 24))), (465, dict(pitch=3)),
                     (471, dict(rz=206, ar=(-96, -10, 0), al=(-60, -10, 0), head=(0, 0, 0))), (475, dict(rz=182, ar=(-16, 10, 0), al=(-10, -12, 0), pitch=-6, head=(-30, 0, 0))), (480, dict(loc=(0, -.1, 0))), (484, dict(loc=(0, -.1, .1), rz=238, head=(-14, 0, 30))), (487, dict(loc=(0, -.1, .06), rz=308)),
                     (489, dict(loc=(0, -.1, 0), rz=322, pitch=0, head=(-2, 0, 22), al=(-6, -10, 0), ar=(-6, 10, 0))), (491, {}), (494, dict(loc=(0, -.1, .04), al=(-30, -62, 0), ar=(-30, 62, 0), head=(-4, 15, 24))), (499, {}), (501, dict(loc=(0, -.1, 0), al=(-4, -10, 0), ar=(-4, 10, 0), head=(6, 0, 4))), (504, dict(loc=(0, -.1, .1), rz=256, head=(0, 0, -20))), (506, dict(loc=(0, -.1, .07), rz=194)),
                     (508, dict(loc=(0, -.1, 0), rz=180, pitch=5, head=(-10, 0, 0)))], walk(508, 517, 9, (0, -.1, 0), (0, .85, 0), amp=20, rz=180, pitch=7, head=(-14, 0, 0)),
                    [(520, dict(loc=(0, .95, .8), pitch=6, ll=(-50, 0, 0), lr=(12, 0, 0), al=(-60, -30, 0), ar=(-70, 30, 0))), (523, dict(loc=(0, 1.3, 1.14))), (526, dict(loc=(0, 1.72, 1.18), ll=(-40, 0, 0), lr=(28, 0, 0))), (528, dict(loc=(0, 2.06, 1.06), pitch=9, al=(-40, -26, 0), ar=(-40, 26, 0)))]), empuja(452, 457, 0, .5, 224), empuja(467, 472, .5, 1, 206)),
          ritmo(23, (451, 460), (480, 529)), exacto=[(452, 457), (467, 472), (509, 528)])
    for f, c in ((470, "asombro"), (486, "neutral"), (490, "parpadeo"), (492, "aburrido"), (500, "neutral")):
        face(p, f, c)
    enfoca(23, (451, (0, -6.1, 1.5), (0, 0, 2), 24), (456, (0, -6.3, 1.5), (0, 0, 2), 24), (480, (0, -5.2, 1.5), (0, .1, 1.7), 24), (500, (0, -4.4, 1.5), (0, .2, 1.55), 24), (528, (0, -3.2, 1.9), (0, 1.6, 2.1), 24), (540, (0, -2.6, 2), (0, 2, 2.2), 24), pisadas=(452,), a=.008)["corta_ok"] = "cruza el portal; la toma siguiente empieza al otro lado"
    p.arm["patina_ok"] = "el destello lo empuja"
    sonoros(23, e)
    brilla(lamp(SH[23], "AREA", (0, 1.2, 3), (0, 0, 1), 60, (.4, 1, 1), 4), (451, 1300), (455, 800), (467, 70), (514, 70), (526, 500))
    lamp(SH[23], "AREA", (0, -4, 2.5), (0, 0, 1), 80, (.75, .86, 1), 2)
    velo = S.plano(SH[23], "destello", [[tuple(e.aqui(960.52, y, z)) for y, z in ((-34, -746), (-34, -726), (-28, -726), (-28, -746))]], S._traslucido(S.liso("destello", (225, 255, 255), 1.5), lambda nt: K._nodo(nt, "ShaderNodeObjectInfo").outputs["Alpha"]))
    for f, a in ((451, .95), (454, .8), (464, 0)):
        velo.color[3] = a
        velo.keyframe_insert("color", frame=f)
    vis(velo, (451, 463))
    trozos = dict(mats=("#FFFFFF", "#9FF3FF", "#39D3E6", "#1B8FA6"), sprites=("sift_portal_fragment",))
    for i in range(7):
        gotas(23, (-3 + i, 1.9, 1.6 + 2.6 * (i % 3) / 2), 451, 9, .06, .06, i, 24, (0, -.12, 0), 4.5, **trozos)
    for i, f in enumerate(range(462, 516, 6)):
        gotas(23, (2.6 * math.sin(i * 2.1), 1.9, 1.3 + .8 * (i % 3)), f, 3, .02, .04, 20 + i, 24, (0, -.03, 0), 3, **trozos)
    for i, a in enumerate(range(0, 360, 45)):
        gotas(23, (.62 * math.cos(math.radians(a)), 1.9, 2.1 + .95 * math.sin(math.radians(a))), 523 + i % 3, 5, .05, .04, 40 + i, 14, (.05 * math.cos(math.radians(a)), -.04, .04 * math.sin(math.radians(a))), 4.5, **trozos)


def c03():
    """De puntas: mira el pasto y el cielo, casi pisa una flor, la rodea de un salto, va a tocarla y retira la mano."""
    e = PRADO.pon(3, (-88, 104, -28), mira((-88, -14), (-87, -41)), claro=[(0, 0, 1.1), (.3, 1.6, .9), (0, -1.6, .9)])
    p, z = steve(3, "mirar_izq"), e.alto(0, 0)
    codos = dict(al=(-52, 34, 0), ar=(-52, -34, 0))

    def puntas(f0, pasos, y0, y1, lado=1, dura=14):
        """Paso de dibujo animado: levanta mucho la pierna, se queda en vilo, la baja despacio y el torso se vence hacia el pie de apoyo, que no se mueve."""
        largo, giro, out = (y1 - y0) / pasos, math.radians(202), []
        contra = lambda y, pie: math.degrees(math.asin((y - pie) / .7))
        for i in range(pasos):
            y_i, s = y0 + largo * i, lado * (-1) ** i
            for t, avance, sube, alto, vence, g in ((0, 0, None, 0, 0, 8), (.36, .3, -56, .03, 9, -4), (.64, .5, -46, .03, 11, -3), (.93, .95, None, 0, 2, 8)):
                y, b = y_i + largo * avance, .7 * math.sin(math.radians(g))
                apoyo = contra(y, y_i + largo / 2) - g
                vuelo = (sube if sube else contra(y, y_i + largo * (1.5 if t else -.5))) - g
                izq, der = (apoyo, vuelo) if s > 0 else (vuelo, apoyo)
                out.append((round(f0 + dura * (i + t)), dict(codos, loc=(.05 * (y - y0) - b * math.sin(giro), y + b * math.cos(giro), z + alto + .7 * (1 - math.cos(math.radians(g)))), rz=202, pitch=g, lado=s * vence,
                                                             head=(14 - g, -s * vence * .6, -30), ll=(izq, 0, 0), lr=(der, 0, 0))))
        return out
    actua(p, puntas(529, 3, -1.4, -.4) + [(577, dict(FIRME, loc=(.05, -.4, z), pitch=4, lado=0, head=(16, 0, 40))), (583, {}), (588, dict(head=(-42, 0, 10))), (594, {})] + puntas(598, 1, -.4, .1, -1)
           + [(616, dict(FIRME, loc=(.05, .1, z), pitch=3, lado=0)), (620, dict(loc=(.05, .2, z), rz=186, ll=(-52, 0, 0), lr=(0, 0, 0), lado=-6, pitch=-8, al=(-40, -62, 0), ar=(-40, 62, 0), head=(34, 0, 0))), (624, dict(pitch=-3, lado=7, al=(-40, -30, 0), ar=(-40, 96, 0))), (628, dict(pitch=-9, lado=-13, al=(-40, -100, 0), ar=(-40, 34, 0))),
              (631, dict(pitch=6, lado=0, ll=(0, 0, 0))), (637, dict(loc=(.45, .6, z + .5), rz=236, pitch=0, ll=(0, -30, 0), lr=(0, 30, 0), al=(-90, -50, 0), ar=(-90, 50, 0))), (643, dict(FIRME, loc=(.86, .98, z), rz=292, pitch=4, head=(26, 0, 0), **codos)),
              (648, dict(pitch=0)), (655, dict(al=(-74, 4, 0), pitch=7)), (659, dict(al=(-80, 4, 0))), (662, dict(al=(-40, 50, 0), ar=(-40, -50, 0), pitch=-13, lado=5, loc=(.96, .95, z), head=(6, 0, 0))), (666, dict(head=(8, 0, 30))), (669, dict(head=(8, 0, -26))), (672, dict(head=(8, 0, 24)))], ritmo(3, (631, 643)), exacto=[(657, 660)])
    face(p, 618, "sorpresa")
    for a in (45, 135):
        it(3, "whisperbloom", (.1, 1.12, z + .5), 1, (0, 0, a), BAYA.replace("item/blubby_berries", "block/whisperbloom"))
    camera(3, [(529, (1.6, -9.6, 4.9), (.1, 6, 1.0), 27), (672, (1.1, -7.4, 4.1), (.1, 6, 1.1), 27)], "LINEAR")


def c04():
    """La hierba se mueve, asoman las orejas dos veces y el Blub sale de un salto."""
    e = PRADO.pon(4, (-94, 103, -14), mira((-94, -8), (-94, -30)), claro=[(.1, -2.9, .75), (.1, -1.6, .7), (0, -.4, .8)])
    b, z = blub(4), e.alto(0, 0)
    P1, P2 = (-.3, 2, z), (.28, 2, z)
    b.play(mezcla([(673, dict(loc=P1, rz=0))], brinco(676, 692, P1, P2, .62), brinco(698, 712, P2, (.1, 1.9, z), .75), brinco(716, 731, (.1, 1.9, z), (0, .5, z), .55), [(738, {}), (744, dict(roll=-10)), (750, dict(rz=8, roll=0))],
                  brinco(756, 772, (0, .5, z), (0, -.7, z), .34, (8, 0)), clip("blub", "flapping", 773, 786, 1.6), [(f, dict(roll=va(f, (773, 0), (780, 13)))) for f in range(773, 787)]), ritmo(4, (673, 731), (756, 772)))
    camera(4, [(673, (.12, -3.5, z + .42), (0, 0, z + .62), 42), (786, (.12, -3.1, z + .4), (0, 0, z + .6), 42)], "LINEAR")
    for f, x, n in ((674, -.3, 7), (689, .28, 7), (699, .2, 9), (710, .1, 7), (721, .05, 18)):
        burst(4, (x, 1.15, z + .85), f, n, .05, .06, .1, f, ("#F0707C", "#E05A66", "#F59AA2"), 18, sprites=("generic_4", "generic_5", "generic_6"))
