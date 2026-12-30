"""La casa: Frijol callado (2), el patio y el golem (11), y el ronquido en estéreo con el Singer en la ventana (12)."""
from bosque import NORMAL, pisa, vuelo
from comun import *
from guarida import PULIDA, POLVO, camara, pegado

GOLEM = (-12.5, -3.8, LOMA)
CAMA, BANCO = 6.57, 6.505
VENTANA = (-9.55, -8.95, 6)
BAJOS = dict(al=(0, -5, 0), ar=(0, 5, 0))
GACHAS = dict(left_ear=(-58, 0, -10), right_ear=(-58, 0, 10))
TIERRA = dict(mats=("#6B4A2F", "#8A6240", "#5E9A34"), sprites=("generic_2", "generic_3", "generic_4"))


def sienta(x, y, z, rz, g=0, **k):
    """Steve sentado en el suelo con la cadera quieta y el torso inclinado g grados."""
    t, p = math.radians(rz), math.radians(g)
    return dict(dict(loc=(x + .7 * math.sin(p) * -math.sin(t), y + .7 * math.sin(p) * math.cos(t), z + .15 - .7 * math.cos(p)), rz=rz, pitch=g, lado=0, ll=(-88 - g, -8, 0), lr=(-88 - g, 8, 0)), **k)


def elastico(b):
    for o in (b.root, *b.huesos.values()):
        o["encoge_ok"] = "animación hopping del mod"
    return b


def dos(n):
    """Frijol y el otro Blub."""
    return blub(n), elastico(mob(n, "blub_meadows"))


def c02():
    """Cuadros 4 y 5: Steve espera el ronquido y nada; se pone la armadura para animarlo y Frijol sigue mirando la ventana."""
    casa(2)
    luz_cuarto(2)
    p = ch(2, "player")
    casco, pechera = armadura(p, "netherite")
    vis(casco, (228, 266))
    vis(pechera, (215, 266))
    S, C = (-8.6, -10.65, 6.06), (-9.5, -9.98, 6)
    en = lambda rz, g=0, **k: pisa(*C, rz, g, **k)
    oye = [(114, sienta(*S, -84, 5, al=(-60, 10, 0), ar=(12, 12, 0), head=(2, 0, -14))), (122, sienta(*S, -88, 15, al=(-150, -24, 0), ar=(22, 16, 0), head=(-4, 9, -12))), (149, {}), (155, sienta(*S, -88, 13, al=(-148, -24, 0), head=(-6, 11, -12))), (162, sienta(*S, -84, 17, al=(-22, -10, 0), ar=(6, 12, 0), head=(20, 0, -8))), (168, {})]
    idea = [(173, sienta(*S, -88, -4, al=(24, -20, 0), ar=(24, 20, 0), head=(0, 0, -62))), (179, sienta(*S, -92, 20, al=(38, -20, 0), ar=(38, 20, 0), head=(-8, 0, -50)))]
    sube = [(184, dict(loc=(-8.95, -10.6, 5.82), rz=-108, pitch=26, ll=(-62, -4, 0), lr=(-84, 4, 0), al=(-24, -26, 0), ar=(-24, 26, 0), head=(-10, 0, -40))), (190, dict(loc=(-9.12, -10.5, 6), rz=-132, pitch=8, ll=(-16, 0, 0), lr=(4, 0, 0), al=(-20, -14, 0), ar=(10, 14, 0), head=(-4, 0, -30))), (198, en(-180, 6, al=(-50, -4, 0), ar=(-50, 4, 0), head=(8, 0, 0)))]
    abre_ = [(201, en(-180, 18, al=(-66, 6, 0), ar=(-66, -6, 0), head=(4, 0, 0))), (207, en(-180, 4, al=(-124, -8, 0), ar=(-124, 8, 0))), (212, en(-180, 40, al=(-76, 0, 0), ar=(-76, 0, 0), head=(4, 0, 0))), (215, en(-180, 26, al=(-60, 10, 0), ar=(-60, -10, 0)))]
    casco_ = [(222, en(-190, -10, al=(-168, 12, 0), ar=(-168, -12, 0), head=(-14, 0, 0))), (225, {}), (228, en(-190, 10, al=(-148, 18, 0), ar=(-148, -18, 0), head=(16, 0, 0))), (232, en(-190, 2, al=(-140, 20, 0), ar=(-140, -20, 0), head=(0, 0, 0)))]
    luce = [(238, en(-160, 6, head=(6, 0, 20), **BAJOS)), (246, en(-52, -10, al=(-26, -86, 0), ar=(-26, 86, 0), head=(-6, 0, -20))), (256, {}), (263, en(-52, 3, al=(-6, -26, 0), ar=(-6, 26, 0), head=(14, 0, -20))), (266, {})]
    actua(p, oye + idea + sube + abre_ + casco_ + luce, ritmo(2, (114, 125), (153, 164), (169, 249), (254, 267)), aire=[(125, 151, .4)])
    clava(p, 190, 266, [("Right", 190, 194), ("Left", 194, 198), ("Left", 217, 221), ("Right", 232, 236), ("Left", 236, 240), ("Right", 240, 245)], 6)
    for f, c in ((114, "neutral"), (138, "parpadeo"), (141, "neutral"), (160, "triste"), (172, "sorpresa"), (182, "neutral"), (228, "golpe"), (232, "neutral"), (243, "feliz"), (260, "triste")):
        face(p, f, c)
    y = it(2, "netherite_helmet", size=.62)
    move(y, [(f, dict(loc=pegado(p, f, (0, -.62 + .5 * smooth(f, 215, 222), 1.1 + 1.06 * smooth(f, 212, 222) - .3 * smooth(f, 224, 228))), rot=(0, 0, 0))) for f in range(212, 228)])
    vis(y, (212, 227))
    b, F = blub(2), (-10.6, -10.35, CAMA)
    b.play([(114, dict(GACHAS, loc=F, rz=175, tapa=(0, 0, 0), s_head=(1, 1, 1))), (138, {}), (147, dict(s_head=(1.03, 1.03, 1.06), tapa=(-5, 0, 0))), (150, {}), (159, dict(s_head=(1.05, 1.05, .86), tapa=(0, 0, 0), left_ear=(-76, 0, -16), right_ear=(-76, 0, 16))), (172, dict(s_head=(1, 1, 1), **GACHAS)), (250, dict(rz=175)), (254, dict(right_ear=(-40, 0, 10))), (259, dict(right_ear=(-58, 0, 10))), (266, {})], ritmo(2, (144, 162)))
    c = mob(2, "cofre")
    c.play([(114, dict(loc=(-9.5, -8.85, 6.005), rz=0, tapa=(0, 0, 0))), (201, {}), (208, dict(tapa=(-84, 0, 0))), (212, dict(tapa=(-72, 0, 0))), (217, dict(tapa=(-75, 0, 0))), (266, {})], ritmo(2, (114, 266)))
    camara(2, [(114, (-6.1, -12.1, 8.5), (-9.9, -10.1, 6.95), 22), (182, (-6.2, -12.1, 8.45), (-9.8, -10.1, 6.95), 22), (266, (-6.5, -12, 8.3), (-9.7, -10, 7), 23)])


def c11():
    """Cuadro 27: pone el bloque de recuerdo y la calabaza y se va; los dos revientan, como en el juego, y el Echo Golem se pone de pie a su espalda."""
    casa(11)
    luz_patio(11)
    p, ropa = steve(11)
    encanta(ropa[1:])
    x, y, z = GOLEM
    P, C = (x + 1.2, y - .2), Vector((x + .85, y + 1.1, z + .005))
    G0, G1, NACE = -95, hacia(P, C), 3140
    en = lambda rz, g=0, **k: pisa(*P, z, rz, g, **k)
    pone = [(3050, en(G0, -7, al=(-58, 12, 0), ar=(-58, -12, 0), head=(8, 0, 0))), (3058, en(G0, -14, al=(-70, 12, 0), ar=(-70, -12, 0), head=(8, 0, 0))), (3064, en(G0, 26, al=(-64, 8, 0), ar=(-64, -8, 0), head=(-4, 0, 0))), (3066, {})]
    coge = [(3073, en(G0 - 20, 2, head=(16, 0, -30), **BAJOS)), (3081, en(G1, 38, al=(-86, 14, 0), ar=(-86, -14, 0), head=(-6, 0, 0))), (3084, {}), (3092, en(G1 + 34, -10, al=(-122, 12, 0), ar=(-122, -12, 0), head=(-4, 0, 0))), (3095, en(G0, -12, al=(-126, 12, 0), ar=(-126, -12, 0), head=(-4, 0, 0)))]
    encaja = [(3099, en(G0, 17, al=(-104, 10, 0), ar=(-104, -10, 0), head=(-6, 0, 0))), (3101, {}), (3107, en(G0, 0, al=(-6, -14, 0), ar=(-158, -6, 0), head=(4, 0, 0))), (3111, en(G0, 10, ar=(-116, -8, 0), head=(-2, 0, 0))), (3114, dict(ar=(-134, -6, 0))), (3117, dict(ar=(-116, -8, 0))), (3122, en(G0, -6, al=(-14, -34, 0), ar=(-14, 34, 0), head=(6, 10, 0))), (3126, {})]
    A, B = P, (x + 4.6, y + .5)
    sale_ = carrera(3133, 3173, A, B, None, T=16, rz=hacia(A, B) - 360 if hacia(A, B) - G0 > 180 else hacia(A, B), pitch=2)
    actua(p, pone + coge + encaja + [(f, dict(k, loc=(*k["loc"][:2], z + k["loc"][2]))) for f, k in sale_] + [(3191, {})], ritmo(11, (3050, 3122), (3125, 3191)))
    clava(p, 3050, 3133, [("Right", 3067, 3071), ("Left", 3071, 3076), ("Right", 3076, 3080), ("Left", 3085, 3090), ("Right", 3090, 3094), ("Left", 3094, 3097), ("Right", 3125, 3129)], z)
    for f, c in ((3050, "neutral"), (3064, "golpe"), (3067, "neutral"), (3081, "golpe"), (3087, "neutral"), (3099, "golpe"), (3104, "neutral"), (3119, "feliz")):
        face(p, f, c)
    q, k = utileria(11, {(0, 0, 0): PULIDA}, "bloque"), utileria(11, {(0, 0, 0): "minecraft:carved_pumpkin[facing=north]"}, "calabaza")
    D = Vector((x, y, z + .005))
    lleva = lambda f: pegado(p, f, (0, -.84, .5 + .12 * smooth(f, 3050, 3058)))
    S0 = lleva(3060)
    move(q, [(f, dict(loc=lleva(f), rot=(0, 0, 0))) for f in range(3050, 3061)] + [(f, dict(loc=S0.lerp(D, t), rot=(0, 0, 0))) for f, t in ((3061, .16), (3062, .42), (3063, .74), (3064, 1))])
    rz = next(c for c in p.root.animation_data.action.fcurves if c.data_path == "rotation_euler" and c.array_index == 2)
    giro = lambda f: math.degrees(rz.evaluate(f)) - G0

    def alto(f):
        """Sube recta y solo después pasa por encima del bloque."""
        a, h, v = pegado(p, f, (0, -.8, .98)), smooth(f, 3088, 3095), smooth(f, 3084, 3091)
        return Vector((*C.lerp(a, h)[:2], C.z + (max(a.z, z + 1.12) - C.z) * v))
    T0 = alto(3096)
    move(k, [(3050, dict(loc=C, rot=(0, 0, giro(3084)))), (3084, dict(loc=C, rot=(0, 0, giro(3084))))] + [(f, dict(loc=alto(f), rot=(0, 0, giro(f)))) for f in range(3085, 3097)] + [(f, dict(loc=T0.lerp(D + Vector((0, 0, 1.002)), t), rot=(0, 0, giro(3096) * (1 - t)))) for f, t in ((3097, .3), (3098, .7), (3099, 1))])
    vis(q, (3050, NACE - 1))
    vis(k, (3050, NACE - 1))
    g = mob(11, "echo_golem")
    sentado = {h: v for h, v in clip("echo_golem", "sit", 1, 1)[0][1].items()}
    de_pie = {h: (0, 0, 0) for h in sentado}
    hondo = dict(sentado, body=(14, 0, 0, 0, 0, -.36))
    g.play([(NACE, dict(SIN_ALMA, loc=(x, y, z + .05), rz=180, head=(0, 0, 0), **sentado)), (NACE + 2, dict(loc=(x, y, z))), (NACE + 7, {}), (NACE + 10, dict(hondo, head=(-12, 0, 0))), (NACE + 15, dict(de_pie, body=(-7, 0, 0, 0, 0, .05), head=(4, 0, 0), right_arm=(0, 26, 0), left_arm=(0, -26, 0))), (NACE + 19, dict(de_pie, head=(0, 0, 0), right_arm=(0, 0, 0), left_arm=(0, 0, 0))), (3167, {}), (3171, dict(head=(0, 0, -14))), (3176, {}), (3182, dict(head=(0, 0, -52), rz=180)), (3191, {})], ritmo(11, (NACE, NACE + 20), (3167, 3184)))
    vis_mob(g, (NACE, 3191))
    camara(11, [(3050, (x - 1.1, y + 6, z + 1.9), (x + .35, y, z + 1.3), 30), (3139, (x - 1, y + 5.7, z + 1.75), (x + .3, y, z + 1.3), 30), (3191, (x - .9, y + 4.7, z + 1.5), (x + .05, y, z + 1.35), 31)], (3064, .004), (3099, .003), (NACE, .008), (NACE + 15, .004))
    for dx in (-.45, .45):
        K.burst(11, (x + dx, y + .5, z + .06), 3064, 7, .035, .03, seed=int(9 + dx * 10), life=14, **POLVO)
    for i, (dx, dz) in enumerate(((-.36, .25), (.36, .25), (0, .5), (-.36, .75), (.36, .75))):
        K.burst(11, (x + dx, y + .56, z + dz), NACE - 1, 12, .05, .045, seed=31 + i, life=22, **POLVO)
        K.burst(11, (x + dx, y + .56, z + 1 + dz), NACE - 1, 12, .05, .045, seed=41 + i, life=22, mats=("#E38A1D", "#C76F12", "#F2A93B"), sprites=("generic_2", "generic_3"))
    K.burst(11, (x, y + .4, z + .06), NACE + 15, 9, .04, .03, seed=33, life=14, **TIERRA)


CAMAS = ((-11.18, -10.5, CAMA + .32), (-10.2, -10.5, CAMA + .32))
PARADOS = ((-11.5, -10.5, CAMA), (-10.5, -10.5, CAMA))
MIRAN = ((-11.45, -9.38, BANCO), (-10.42, -9.38, BANCO))
APOYADO = dict(rz=180, g=12, al=(-50, -6, 0), ar=(-50, 6, 0), head=(-8, 0, 14))


def ronquido(f0, f1, loc, fase):
    """Blub dormido boca arriba: se infla despacio, con la boca entreabierta, y suelta el aire de golpe."""
    out = []
    for f in range(f0, f1 + 1, 2):
        t = ((f - f0) / 36 + fase) % 1
        s = smooth(t, 0, .66) if t < .66 else 1 - smooth(t, .66, .94)
        tiembla_ = math.sin(f * 2.2) * (.62 < t < .9)
        out.append((f, dict(loc=(loc[0], loc[1], loc[2] + .05 * s), rz=90, pitch=-90, roll=0, talla=1 + .13 * s, tapa=(-16 * s + 5 * tiembla_, 0, 0), tail=(74, 0, 0), front_left_leg=(20 * s, 0, 0), front_right_leg=(20 * s, 0, 0), back_left_leg=(-24 * s, 0, 0), back_right_leg=(-24 * s, 0, 0))))
    return out


def despierta(f, a, b, c):
    """De boca arriba a de pie de un brinco (f a f + 9) y otro hasta el banco de la ventana (f + 16 a f + 27)."""
    vuela = [(g, dict(loc=q, pitch=va(g, (f + 2, -90), (f + 9, 0)), rz=va(g, (f, 90), (f + 4, 180)), talla=1, tapa=(0, 0, 0), tail=(74 * (1 - smooth(g, f, f + 6)), 0, 0))) for g, q in vuelo(f, f + 9, a, b, .42)]
    patas = {h: v for h, v in NORMAL.items() if h.endswith("_leg")}
    return mezcla(vuela, [(f, patas), (f + 9, dict(NORMAL, loc=b, rz=180, pitch=0, s_head=(1.12, 1.12, .8))), (f + 13, dict(s_head=(1, 1, 1))), (f + 16, {})], brinco(f + 16, f + 27, b, c, .22, (180, 180)), [(f + 28, dict(NORMAL, loc=c, rz=180, pitch=0))])


def singer(gesto, *puntos):
    """Animación del Singer con el tiempo repartido a mano: puntos = (cuadro, segundo de la animación del mod)."""
    fs, ss = zip(*puntos)
    return [clip("singer", gesto, f, f, desde=float(np.interp(f, fs, ss)))[0] for f in range(fs[0], fs[-1] + 1)]


def c12():
    """Cuadros 28 a 31, sin corte: roncan en estéreo, se callan a la vez y se asoman; la cámara se acerca hasta la ventana, el golem canta, el Singer sale del suelo con la animación del mod y mete la mano con un bloque de alma."""
    casa(12)
    luz_cuarto(12)
    luz_patio(12)
    x, y, z = GOLEM
    g = mob(12, "echo_golem")
    parado = dict(body=(0, 0, 0), right_arm=(0, 0, 0), left_arm=(0, 0, 0))
    canta = [(3349 + 9 * i, dict(head=(-24, (-13, 13)[i % 2], 0), body=(-9, 0, 0, 0, 0, .06 * (i % 2)), right_arm=(0, (30, 10)[i % 2], 0), left_arm=(0, (-10, -30)[i % 2], 0))) for i in range(8)]
    g.play([(3192, dict(SIN_ALMA, loc=GOLEM, rz=0, head=(0, 0, 0), **parado)), (3241, {}), (3251, dict(head=(0, 12, 0))), (3294, {}), (3300, dict(head=(0, 0, 0))), (3339, {})] + canta + [(3424, dict(parado, head=(0, 0, 0))), (3434, dict(head=(-6, 0, 40))), (3456, dict(head=(-18, 0, 46))), (3478, dict(head=(-18, 0, 40))), (3512, dict(head=(-10, 0, 14))), (3593, {})], ritmo(12, (3339, 3426)))
    s, A, B = mob(12, "singer"), Vector((-11.2, -4.6, z)), Vector((-11.2, -5.8, z))
    SALE, CAE = 3376, 3462
    sale_ = singer("appear", (SALE, .1), (3383, .75), (3390, 1.25), (3396, 1.75), (3404, 2.25), (3422, 3.25), (3425, 3.46), (3432, 4.04), (3440, 4.875), (3443, 5.25), (3448, 5.67), (3451, 5.92), (3458, 6.5), (CAE, 6.75), (3470, 7.3))
    pasos = [(f, dict(k, loc=A.lerp(B, va(f, (3478, 0), (3504, 1))))) for f, k in clip("singer", "walk", 3478, 3504, 2.3, .29)]
    quieto = {h: (0, 0, 0) for h in ("left_leg", "right_leg", "right_arm", "head", "body")}
    s.play(mezcla([(3192, dict(loc=A, rz=0, talla=1.2, pitch=0))], sale_, [(3472, dict(quieto, left_arm=(0, 0, 0))), (3477, {})], pasos, [(3508, dict(quieto, left_arm=(0, 0, 0), loc=B, pitch=0)), (3512, dict(left_arm=(14, 0, 0))), (3529, dict(left_arm=(-124, 0, 22), head=(4, 0, 0))), (3535, dict(left_arm=(-112, 0, 20))), (3544, {}), (3555, dict(head=(4, 14, 0))), (3573, {}), (3584, dict(head=(4, 2, 0), left_arm=(-118, 0, 20))), (3593, {})]), ritmo(12, (SALE, 3537)))
    vis_mob(s, (SALE, 3593))
    q = utileria(12, {(0, 0, 0): "the_sift:soul_block"}, "alma")
    q.parent = s.huesos["left_hand"]
    q.location, q.scale = (0, -.3, -.72), (.45,) * 3
    vis(q, (3502, 3593))
    p = ch(12, "player")
    H = (-8.6, -10.6, 6.06)
    echado = dict(loc=(H[0] + .7, H[1], 6.2), rz=90, pitch=-90, lado=0, ll=(0, -3, 0), lr=(0, 3, 0), al=(0, -14, 0), ar=(0, 14, 0))
    tapa = dict(al=(-177, 3, 0), ar=(-177, -3, 0))
    cabeza = lambda s, **k: dict(k, head=(10, 0, 0, 0, 0, 0) if not s else (10, 0, 24 * s, 0, 0, 0))
    duerme = [(3192, dict(echado, **cabeza(0))), (3199, {}), (3206, cabeza(1)), (3219, {}), (3228, cabeza(-1)), (3239, {}), (3248, dict(tapa, **cabeza(0))), (3255, {}), (3266, cabeza(.15)), (3276, cabeza(-.15)), (3280, {}), (3302, {})]
    alza = [(3311, sienta(*H, 90, 8, al=(20, -30, 0), ar=(20, 30, 0), head=(-6, 0, 0))), (3316, {}), (3322, sienta(*H, 104, 16, al=(30, -20, 0), ar=(-20, 24, 0), head=(-4, 0, 60)))]
    ve = [(3328, dict(loc=(-8.75, -10.5, 5.86), rz=150, pitch=24, ll=(-70, -4, 0), lr=(-56, 4, 0), al=(-20, -26, 0), ar=(-20, 26, 0), head=(-6, 0, 40))), (3332, dict(loc=(-8.95, -10.3, 6), rz=196, pitch=8, ll=(-14, 0, 0), lr=(14, 0, 0), al=(12, -10, 0), ar=(-20, 10, 0), head=(-6, 0, 0)))]
    corre_ = [(f, dict(k, loc=(*k["loc"][:2], 6 + k["loc"][2]))) for f, k in carrera(3332, 3344, (-8.95, -10.3), VENTANA[:2], None, T=12, rz=hacia((-8.95, -10.3), VENTANA) % 360, pitch=4)]
    en = lambda rz, g, dy=0, **k: pisa(VENTANA[0], VENTANA[1] + dy, 6, rz, g, **k)
    asoma = [(3348, en(APOYADO["rz"], APOYADO["g"], **{h: v for h, v in APOYADO.items() if h not in ("rz", "g")})), (3360, dict(head=(-4, -10, 18))), (3376, {}), (3383, en(180, 16, head=(6, 0, 10))), (3396, {}), (3405, en(180, -8, -.12, al=(-60, -46, 0), ar=(-60, 46, 0), head=(-6, 0, 6))), (3414, en(180, 2, -.12, al=(-40, -20, 0), ar=(-40, 20, 0), head=(-2, 0, 6))), (3436, {}), (3458, dict(head=(-20, 0, 6)))]
    recibe = [(3463, en(180, -9, -.2, al=(-30, -44, 0), ar=(-30, 44, 0), head=(-20, 0, 6))), (3470, en(180, 0, -.2, head=(-24, 0, 6), **BAJOS)), (3516, {}), (3526, en(180, -14, -.36, al=(-74, -36, 0), ar=(-74, 36, 0), head=(-2, 0, 8))), (3535, en(180, -3, -.36, al=(-44, -14, 0), ar=(-44, 14, 0), head=(-6, 0, 8))), (3546, {}), (3555, dict(head=(8, 0, 50))), (3568, {}), (3576, dict(head=(-14, 0, 8))), (3585, en(180, 6, -.36, al=(-80, -4, 0), ar=(-10, 10, 0), head=(-6, 6, 14))), (3593, {})]
    actua(p, duerme + alza + ve + corre_[1:] + asoma + recibe, ritmo(12, (3302, 3349), (3399, 3416), (3458, 3472), (3516, 3538), (3549, 3560), (3571, 3588)), aire=[(3280, 3301, 0)])
    clava(p, 3348, 3593, [("Left", 3400, 3404), ("Right", 3404, 3407), ("Left", 3460, 3463), ("Right", 3464, 3467), ("Right", 3520, 3523), ("Left", 3524, 3528)], 6)
    for f, c in ((3192, "aburrido"), (3209, "parpadeo"), (3213, "aburrido"), (3245, "golpe"), (3284, "aburrido"), (3290, "neutral"), (3296, "sorpresa")):
        face(p, f, c)
    b, m = dos(12)
    F, O = MIRAN
    r, t = (ronquido(3192, 3280, a, fase) for a, fase in zip(CAMAS, (.1, .6)))
    salto = lambda t, f, q, h, rz=180: brinco(f, f + 9, q, q, h, (rz, rz))
    fijo = lambda f, q, **k: (f, dict(k, loc=q, rz=k.get("rz", 180)))
    b.play(mezcla(r, [(3301, {})], despierta(3301, r[-1][1]["loc"], PARADOS[0], F), [fijo(3349, F, roll=0, pitch=0)], [fijo(3362, F, roll=0), fijo(3369, F, roll=9), fijo(3380, F, roll=0)], salto(0, 3404, F, .22), [fijo(3416, F)], salto(0, 3462, F, .14), [fijo(3472, F, pitch=0), fijo(3480, F, pitch=-9), fijo(3522, F, pitch=0, roll=0), fijo(3546, F, rz=180), fijo(3554, F, rz=232), fijo(3568, F, rz=232), fijo(3576, F, rz=180), fijo(3584, F, roll=11), fijo(3593, F)]), ritmo(12, (3300, 3342), (3404, 3416), (3462, 3472)))
    m.play(mezcla(t, [(3301, {})], despierta(3301, t[-1][1]["loc"], PARADOS[1], O), clip("blub_meadows", "antennae_idle", 3349, 3593), [fijo(3349, O, roll=0, pitch=0)], [fijo(3364, O, roll=0), fijo(3371, O, roll=-9), fijo(3382, O, roll=0)], salto(0, 3407, O, .18), [fijo(3419, O)], salto(0, 3464, O, .12), [fijo(3474, O, pitch=0), fijo(3482, O, pitch=-9), fijo(3524, O, pitch=0, roll=0), fijo(3553, O, roll=0), fijo(3561, O, roll=11), fijo(3575, O, roll=11), fijo(3584, O, roll=-11), fijo(3593, O)]), ritmo(12, (3300, 3342), (3407, 3420), (3464, 3474)))
    camara(12, [(3192, (-7.1, -12.3, 9), (-10.2, -9.1, 7), 19), (3306, (-7.25, -12.3, 8.95), (-10.2, -9.1, 7.05), 19), (3336, (-8.7, -12.05, 8.32), (-10.7, -7.4, 7.2), 23), (3364, (-10.1, -11.6, 8.3), (-11.4, -5, 7.35), 32), (3378, (-10.1, -11.6, 8.3), (-11.3, -5, 7.4), 31), (3410, (-10.1, -11.6, 8.25), (-10.8, -5, 7.8), 24), (3462, (-10.1, -11.6, 8.2), (-10.6, -5, 8.3), 24), (3593, (-10, -12.6, 7.95), (-10.4, -6, 8.2), 24)],
           (3383, .004), (3390, .004), (3404, .007), (CAE, .012))
    for i, f in enumerate(range(3352, 3420, 9)):
        o = K._de_ichor(12, "note", ("#3FE0B4", "#8CF5D6", "#58B8FF")[i % 3], .34, 1.6)
        k = (-1, 1)[i % 2]
        move(o, [(f + j, dict(loc=(x + .3 * k + .012 * k * j + .06 * math.sin(j / 3), y - .5, z + 1.9 + .034 * j))) for j in range(27)])
        vis(o, (f, f + 26))
    terrones(12, A, SALE, 90, (.45, .95), 1, 60)
    for f, dx, n_, r, h in ((3380, .5, 16, .3, 1.3), (3389, -.5, 16, .3, 1.3), (3402, 0, 56, .85, 1.6), (3411, 0, 14, .7, 1), (3417, 0, 14, .7, 1), (3432, .55, 12, .3, 1), (3440, -.55, 12, .3, 1), (3448, 0, 56, .85, 1.7), (CAE, 0, 48, .9, 1.3)):
        terrones(12, (A.x + dx, A.y, z), f, n_, (.4, h), f, 3, r, .035)
