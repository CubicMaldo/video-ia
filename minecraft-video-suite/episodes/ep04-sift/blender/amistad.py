"""El Blub le salva la vida junto al mismo charco, se hacen amigos y caminan hasta la montaña hueca."""
from comun import *

ORILLA = (-93, 103, -41)
CLARO = [(0, -1, 2.6), (-2.6, -1, 1.6), (0, -3.4, 2.4), (0, -5.6, 2.2), (0, -7.6, 2)]
SENTADO = dict(ll=(-88, 0, 17), lr=(-88, 0, -8), loc=(.8, -1, -.6), pitch=-6)
QUIETO = (-.62, -1.05, 0)


def orilla(n):
    """Orilla oeste del charco grande, mirando al norte: el líquido empieza en x=1.5 y sigue por detrás."""
    return PRADO.pon(n, ORILLA, mira((-93, -41), (-93, -50)), claro=CLARO)


def apoya(claves, hasta):
    """Sentado: hasta ese cuadro, las piernas se quedan sobre el suelo aunque el torso se incline o se ladee."""
    g = l = 0
    for f, k in claves:
        g, l = k.get("pitch", g), k.get("lado", l)
        k.update(dict(ll=(-94 - g, 0, 17), lr=(-94 - g + .7 * min(0, l), 0, -8)) if f <= hasta else dict(ll=SENTADO["ll"], lr=SENTADO["lr"]))
    return claves


def c10():
    """10 y 11 en una toma. Retrocede hacia el charco mandándolo lejos; con el pie bajando hacia el líquido, el Blub le muerde el pantalón, le arranca la pierna de apoyo y lo sienta en la orilla. Duda, le ofrece la baya; el Blub se la come y salen corazones. Steve se atreve a acariciarlo y sonríe por primera vez."""
    e = orilla(10)
    p, salvaje, manso, z1 = steve(10, "enojado"), blub(10), blub(10, "tamed_blub"), e.alto(-2.75, -1)
    for b, tramo in ((salvaje, (1691, 1921)), (manso, (1922, 2000))):
        for o in b.meshes:
            vis(o, tramo)
    ofrece = dict(ar=(-58, 0, 0), head=(16, 0, -24), pitch=0)
    en_x = lambda x, z=0: (x, -1, z)
    atras = lambda f0, f1, x0, x1, **k: [(f, dict(q, ll=q["lr"], lr=q["ll"])) for f, q in walk(f0, f1, 24, en_x(x0), en_x(x1), amp=24, arms=False, rz=-76, **k)]
    regana = lambda f0, f1, x0, x1: [(f, dict(q, pitch=(7, 3)[i % 2], ar=((-100, -84)[i % 2], (-6, 6)[i % 2], 0), al=(q["ll"][0] * .7, -10, 0), head=((22, 12)[i % 2], 0, 0))) for i, (f, q) in enumerate(atras(f0, f1, x0, x1))]
    seno, coseno = lambda g: math.sin(math.radians(g)), lambda g: math.cos(math.radians(g))

    def cadera(s, z, g, l, r, abre=(5, 5), gira=(0, 0), **k):
        """Cadera a s bloques de (.8, -1) hacia el charco y a la altura z, torso a g grados y cada pierna a l y r contra el suelo."""
        return dict(dict(rz=-76, pitch=g, loc=(.8 + .97 * (s + .7 * seno(g)), .242 * (s + .7 * seno(g)) - 1, z - .7 * coseno(g)), ll=(l - g, -abre[0], gira[0]), lr=(r - g, abre[1], gira[1])), **k)

    def sobre(pie, g, l, r, **k):
        """De pie sobre una pierna rígida: la cadera gira alrededor del pie apoyado (la izquierda en 0, la derecha en .4)."""
        a = r if pie else l
        return cadera(pie - .7 * seno(a), .7 * coseno(a) + .11 * abs(seno(a)), g, l, r, **k)

    sentado = lambda g, l, r, gira=(8, -8), **k: cadera(.07, .096, g, l, r, (0, 0), gira, **k)
    s0, z0 = .4 + .7 * seno(23), .7 * coseno(23) + .11 * seno(23)
    libre, jalada, abre = (18, 7, -7, -23, -40, -56, -71, -83, -92, -99), (-32, -42, -52, -61, -70, -78, -85, -91, -97, -102), (10, 24, 30, 36, 36, 30, 22, 12, 4, 0)
    cae = [(1799 + n, cadera(s0 + (.07 - s0) * n / 10, z0 + .012 * n + (.096 - z0 - .12) * n * n / 100, va(n, (0, 0), (8, -30), (10, -24)), libre[n - 1], jalada[n - 1], (abre[n - 1], 5 - n / 2), (.8 * n, -.8 * n),
                             al=va(n, (0, Vector((0, -40, 0))), (5, Vector((4, -84, 18))), (9, Vector((-6, -122, 42)))), ar=va(n, (0, Vector((-70, 14, 0))), (5, Vector((-44, 74, -14))), (9, Vector((-10, 118, -40)))), head=(va(n, (0, 36), (5, 14), (9, -8)), 0, 0))) for n in range(1, 11)]
    actua(p, regana(1691, 1715, -.9, .3) + [(1719, dict(loc=en_x(.3, -.02), ll=(8, 0, 0), lr=(-20, 0, 0), pitch=5, ar=(-96, 0, 0), al=(-6, -10, 0), head=(16, 0, 0)))] + [(1723 + 4 * i, dict(pitch=(11, 4)[i % 2], ll=((2, 9)[i % 2], 0, 0), lr=((-26, -19)[i % 2], 0, 0), al=((26, 8)[i % 2], -16, 0), ar=(-78, (-30, 22)[i % 2], 0), head=(20, (-6, 6)[i % 2], (8, -8)[i % 2]))) for i in range(3)] + [(1735, dict(pitch=-6, ll=(12, 0, 0), lr=(-48, 0, 0), al=(-20, -30, 0), ar=(-140, -8, 0), head=(18, 0, 0))), (1738, dict(pitch=13, ll=(-5, 0, 0), lr=(-29, 0, 0), al=(30, -16, 0), ar=(-88, 0, 0), head=(10, 0, 0)))]
                 + regana(1742, 1754, .3, .8) + [(1757, dict(FIRME, loc=en_x(.8), al=(-14, -8, 0), ar=(-14, 8, 0), pitch=-5, head=(12, 0, 0))), (1761, dict(al=(-98, -10, 0), ar=(-98, 10, 0), pitch=10, head=(20, 0, 0))), (1765, dict(al=(-26, -6, 0), ar=(-26, 6, 0), pitch=-3, head=(12, 0, 0))), (1769, dict(al=(-100, -12, 0), ar=(-100, 12, 0), pitch=10, head=(22, 0, 0))),
                    (1772, sobre(0, 4, 1, 6, abre=(5, 14), al=(-50, -12, 0), ar=(-64, 8, 0), head=(16, 0, 0))), (1774, sobre(0, 2, -8, 16, abre=(5, 16), al=(-24, -14, 0), ar=(-70, 2, 0))), (1776, sobre(0, 3, -16.6, 16.6, al=(-6, -16, 0), ar=(-96, 0, 0), head=(14, 0, 0))), (1779, sobre(0, 9, -16.6, 16.6, ar=(-66, -8, 0), al=(8, -18, 0), head=(22, 0, 4))), (1782, sobre(0, 4, -16.6, 16.6, ar=(-92, 4, 0), head=(16, 0, 0))),
                    (1785, sobre(.4, 6, -15, 8, abre=(12, 5), ar=(-78, -22, 0), al=(2, -16, 0), head=(18, 0, 8))), (1788, sobre(.4, 5, 3, -1, abre=(24, 5), ar=(-80, 18, 0), al=(-12, -18, 0), head=(18, 0, -8))), (1791, sobre(.4, 6, 29, -9, abre=(14, 5), ar=(-78, -16, 0), al=(-28, -20, 0), head=(18, 0, 6))), (1794, sobre(.4, 5, 38, -16, abre=(6, 5), ar=(-82, 8, 0), al=(-34, -22, 0), head=(18, 0, 0))),
                    (1797, sobre(.4, 8, 30, -21, ar=(-74, 6, 0), al=(-20, -30, 0), head=(34, 0, 0))), (1798, sobre(.4, 4, 27, -22, ar=(-72, 10, 0), al=(-10, -36, 0), head=(35, 0, 0))), (1799, sobre(.4, 0, 23, -23, ar=(-70, 14, 0), al=(0, -40, 0), head=(36, 0, 0)))]
                 + cae + [(1811, sentado(-7, -98, -100, head=(10, 0, 0))), (1812, sentado(3, -96, -96)), (1813, sentado(9, -93, -93, al=(0, -78, 30), ar=(0, 76, -28), head=(28, 0, 0))), (1815, sentado(9, -93, -93, al=(26, -26, 0), ar=(26, 24, 0), head=(28, 0, 0))), (1819, sentado(-5, -93, -93, al=(20, -28, 0), ar=(20, 25, 0), head=(10, 0, 0))), (1822, sentado(-3, -93, -93, head=(12, 0, 0))),
                    (1825, sentado(-4, -106, -93, (19, -15), rz=-69, head=(10, 0, 40))), (1827, sentado(-5, -93, -93, (31, -22), rz=-62, head=(8, 0, 66))), (1830, sentado(-6, -93, -106, (24, -15), rz=-55, al=(26, -30, 0), ar=(24, 26, 0), head=(10, 0, 72))), (1832, dict(SENTADO, rz=-48, pitch=-8)), (1837, dict(SENTADO, pitch=-7, head=(14, 0, 72))),
                    (1842, dict(rz=-48, pitch=-2, head=(30, 6, 4), ll=(-108, 0, 17))), (1846, dict(ll=(-104, 0, 17))), (1849, dict(ll=(-88, 0, 17), head=(26, 0, 2))), (1854, dict(head=(16, 0, -22), rz=-45, pitch=-6)), (1860, dict(head=(14, 0, -22)))]
                 + apoya([(1861, dict(SENTADO, rz=-45, head=(14, 0, -22), al=(26, -30, 0), ar=(24, 26, 0))), (1868, dict(head=(4, 0, 32))), (1874, dict(head=(8, 0, 34), pitch=-8)), (1880, dict(head=(16, 0, -20), ar=(44, 14, 0), pitch=-4)), (1885, dict(ar=(48, 6, 0), pitch=-2)),
                  (1891, dict(ofrece, ar=(-42, 0, 0), pitch=-7)), (1895, dict(ar=(-38, 6, 0), pitch=-11, head=(12, 0, -12))), (1902, dict(ar=(-60, 0, 0), pitch=-6, lado=-3, head=(16, -6, -20))), (1909, dict(ar=(-60, 0, 0), pitch=6, lado=-8, head=(14, -9, -24))), (1919, {}),
                  (1923, dict(ar=(-108, 14, 0), pitch=-13, lado=5, head=(22, 4, -30))), (1929, dict(ar=(-78, -4, 0), pitch=-6, lado=0, head=(26, 0, -16))), (1935, dict(ar=(-86, -10, 0), head=(24, 0, -10))), (1940, dict(ar=(-104, 8, 0), pitch=-3, head=(14, 0, -22))), (1945, dict(ar=(-134, 16, 0), pitch=-6, head=(16, 0, -20))),
                  (1950, dict(loc=(.8, -1, -.6), rz=-45, pitch=-2, ar=(-118, 14, 0))), (1954, dict(loc=(.68, -.95, -.55), rz=-54, pitch=5, ar=(-132, 18, 0), head=(10, 0, -4))), (1958, dict(loc=(.57, -.9, -.6), rz=-62, pitch=-4, head=(16, 0, 2), ar=(-116, 20, 0))), (1963, dict(ar=(-88, 14, 0), pitch=6, lado=-9, head=(14, -8, 4)))]
                 + [(1968 + 5 * i, dict(ar=((-90, -86)[i % 2], (5, 22)[i % 2], 0), pitch=(9, 6)[i % 2], lado=(-10, -8)[i % 2], head=((13, 10)[i % 2], (-9, -5)[i % 2], 4 + i))) for i in range(6)] + [(1997, dict(head=(8, -10, 14), ar=(-88, 10, 0))), (2000, {})], 1919), ritmo(10, (1768, 1840), (1919, 1926), (1946, 2000)), exacto=[(1913, 1920), (1963, 1994)])
    for f, c in ((1756, "aburrido"), (1770, "enojado"), (1796, "sorpresa"), (1809, "golpe"), (1818, "neutral"), (1826, "asombro"), (1839, "sorpresa"), (1850, "parpadeo"), (1853, "asombro"), (1866, "mirar_der"), (1877, "neutral"), (1920, "sorpresa"), (1934, "neutral"), (1948, "parpadeo"), (1951, "neutral"), (1968, "feliz")):
        face(p, f, c)

    def tira(n):
        """Blub con el pantalón en la boca: sigue al pie que arranca y en el quinto cuadro lo suelta."""
        bpy.context.scene.frame_set(1799 + min(n, 5))
        q, d = p.arm.matrix_world @ p.arm.pose.bones["Leg:Right:Lower"].tail, .33 - .016 * min(n, 5) + .18 * max(0, n - 5)
        return (q.x - .97 * d, q.y - .242 * d - .08, .28 * n / 8 * (1 - n / 8))
    muerde, cayo = tira(0), tira(8)
    baya = vis(mano(p, it(10, "blubby_berries", size=.42, rel=BAYA), (70, 0, 0), (0, -.02, -.16)), (1885, 1921))
    m = punta(p, 1919)
    come = Vector((m.x - .5, m.y - .02, 0))
    mimo = (-.37, -.66, 0)
    for b in (salvaje, manso):
        b.play(mezcla([(1691, dict(loc=en_x(-2.75, z1), rz=90))], brinco(1694, 1713, en_x(-2.75, z1), en_x(-1.0), .75), [(1719, dict(roll=0)), (1724, dict(roll=16)), (1738, {}), (1742, dict(roll=0))], brinco(1745, 1759, en_x(-1.0), en_x(-.45), .24), clip("blub", "flapping", 1760, 1770, 1.8),
                      [(1771, dict(pitch=0, left_ear=(0, 0, 0), right_ear=(0, 0, 0))), (1775, dict(pitch=-10, left_ear=(-34, 0, 0), right_ear=(-34, 0, 0))), (1779, {}), (1781, dict(pitch=0, left_ear=(0, 0, 0), right_ear=(0, 0, 0)))], brinco(1783, 1796, en_x(-.45), muerde, .34, (90, 104)),
                      [(1784, dict(tapa=(0, 0, 0))), (1791, dict(tapa=(-48, 0, 0))), (1794, dict(tapa=(-48, 0, 0))), (1796, dict(loc=muerde, tapa=(-6, 0, 0), pitch=0)), (1798, dict(pitch=7)), (1799, dict(loc=muerde, pitch=0, left_ear=(0, 0, 0), right_ear=(0, 0, 0)))],
                      [(1799 + n, dict(loc=tira(n), rz=104, pitch=va(n, (0, 0), (3, -20), (8, 6)), tapa=(va(n, (4, -6), (6, -34), (8, -20)), 0, 0), left_ear=(-9 * min(n, 4), 0, 0), right_ear=(-9 * min(n, 4), 0, 0))) for n in range(1, 9)],
                      [(1809, dict(loc=cayo, pitch=0)), (1812, dict(tapa=(0, 0, 0)))], brinco(1809, 1818, cayo, QUIETO, .12, (104, 90)), [(1818, dict(loc=QUIETO, rz=90, pitch=0)), (1842, dict(rz=90, roll=0)), (1850, dict(rz=70, roll=12)), (1860, {})], clip("blub", "flapping", 1822, 1840, 1.4),
                          [(1861, dict(loc=QUIETO, rz=70, roll=12)), (1867, dict(roll=0)), (1886, dict(pitch=0)), (1891, dict(pitch=-8)), (1894, dict(roll=0)), (1899, dict(roll=-14)), (1906, dict(roll=-14)), (1909, dict(roll=0, pitch=0, tapa=(0, 0, 0)))], clip("blub", "flapping", 1868, 1884, 1.4), brinco(1910, 1922, QUIETO, come, .16, (70, 82)),
                          [(1918, dict(tapa=(-50, 0, 0))), (1920, dict(tapa=(-50, 0, 0))), (1923, dict(tapa=(0, 0, 0)))], [(1925 + 3 * i, dict(tapa=((-13, 0)[i % 2], 0, 0), roll=(4, 0, -4, 0)[i % 4])) for i in range(6)], [(1926, dict(rz=82)), (1936, dict(rz=64)), (1943, dict(tapa=(0, 0, 0), roll=0))], brinco(1947, 1960, come, mimo, .16, (64, 14)),
                          [(1965 + 5 * i, dict(pitch=(5, 0)[i % 2], roll=(5, -3)[i % 2])) for i in range(6)], [(1994, dict(pitch=0, roll=6)), (2000, {})]), ritmo(10, (1694, 1713), (1745, 1759), (1781, 1821), (1910, 1924), (1947, 1960)))
    cam = camera(10, [(1691, (-2.1, -7.4, 2.5), (-.8, 0, .85), 31), (1718, (-1.8, -7.2, 2.4), (-.15, 0, .7), 32), (1766, (-1.75, -7.0, 2.2), (.3, 0, .65), 33), (1784, (-.7, -6.6, 1.8), (.85, 0, .55), 36), (1860, (-1.2, -6.1, 1.7), (.4, 0, .5), 36), (2000, (-1.1, -5.3, 1.6), (.36, 0, .5), 40)])
    for n, z in enumerate((0, -.04, .016, -.007, 0)):
        cam.delta_location.z = z
        cam.keyframe_insert("delta_location", index=2, frame=1808 + n)
    gotas(10, (1.75, -.95, -.08), 1790, 7, .02, .06, 6, 16, talla=1.6)
    polvo = dict(mats=("#FBE3E0", "#F7C4C6", "#E88A90"), sprites=("generic_3", "generic_5", "generic_7"))
    for i in range(7):
        g = math.tau * i / 7
        burst(10, (.86 + .3 * math.cos(g), -1.02 + .26 * math.sin(g), .05), 1809, 2, .012, .03, seed=i, life=13, bias=(.05 * math.cos(g), .05 * math.sin(g), 0), **polvo)
    for at, f in (((.2, -1.3, .05), 1813), ((cayo[0], cayo[1] - .2, .04), 1807)):
        burst(10, at, f, 4, .04, .03, seed=f, life=11, **polvo)
    burst(10, (1.02, -.95, .28), 1796, 6, .04, .03, .1, 7, ("#3B4FA0", "#5468C0", "#2C3A80"), 12, sprites=("generic_2", "generic_3"))
    burst(10, m, 1922, 10, .035, .04, .1, 2, ("#C9414F", "#7FB7D8", "#8E2A3C"), 14, sprites=("generic_2", "generic_3"))
    for i, (x, h) in enumerate(((-.2, .85), (.14, 1.05), (-.04, 1.3), (.1, .9), (-.16, 1.15))):
        f, q = (1926 + 6 * i, come) if i < 3 else (1968 + 9 * (i - 3), Vector(mimo) - Vector((.25, .3, 0)))
        vis(move(particula(10, "heart", .22), [(f, dict(loc=(q.x + x, q.y - .3, h - .3))), (f + 28, dict(loc=(q.x + x, q.y - .3, h + .3)))]), (f, min(2000, f + 28)))


def c20():
    """Dejan atrás el charco hacia la derecha, al mismo paso; el último brinco lo dan juntos."""
    PRADO.pon(20, (-82, 103, -37), mira((-82, -37), (-82, -47)), claro=[(2 * i, y, 1.8) for i in range(-1, 5) for y in (0, -2.2, -4.4, -6.4)])
    p, b = steve(20, "feliz"), blub(20, "tamed_blub")
    paso = dict(rz=90, head=(6, 0, -36))
    alegre = lambda f0, f1, ciclo, a, b, amp: [(f, dict(k, pitch=(5, -3)[i % 2], lado=(6, 0, -6, 0)[i % 4], head=((8, -2)[i % 2], (8, 0, -8, 0)[i % 4], -36), al=(k["lr"][0] * 1.7 - 6, -16, 0), ar=(k["ll"][0] * 1.7 - 6, 16, 0)))
                                               for i, (f, k) in enumerate(walk(f0, f1, ciclo, a, b, amp=amp, bob=.09, arms=False, **paso))]
    actua(p, alegre(2001, 2045, 22, (.3, 0, 0), (2.95, 0, 0), 30) + [(2048, dict(paso, lado=0, loc=(3.08, 0, 0), ll=(-14, 0, 0), lr=(10, 0, 0), al=(40, -10, 0), ar=(40, 10, 0), pitch=11)), (2052, dict(loc=(3.45, 0, .36), pitch=-2, ll=(-28, 0, 0), lr=(26, 0, 0), al=(-84, -50, 0), ar=(-84, 50, 0))), (2056, dict(loc=(3.8, 0, .42), ll=(-20, 0, 0), lr=(6, 0, 0), al=(-124, -60, 0), ar=(-124, 60, 0))),
                 (2061, dict(loc=(4.15, 0, 0), pitch=7, ll=(-26, 0, 0), lr=(20, 0, 0), al=(-20, -16, 0), ar=(-20, 16, 0)))] + alegre(2063, 2070, 18, (4.25, 0, 0), (4.6, 0, 0), 28), ritmo(20, (2045, 2063)))
    c = [(-.75 + 1.32 * i, -1, 0) for i in range(4)]
    b.play(mezcla([(2001, dict(loc=c[0], rz=90))], *[brinco(2002 + 22 * i, 2020 + 22 * i, c[i], c[i + 1], (.28, .28, .42)[i]) for i in range(3)], clip("blub", "flapping", 2064, 2070, 1.8)), ritmo(20, (2001, 2070)))
    camera(20, [(2001, (1.0, -6, 3.7), (.05, 0, .75), 32), (2070, (5.2, -6, 3.9), (4.1, 0, .75), 32)], "LINEAR")


def c22():
    """General desde fuera: se paran al borde de la luz, miran la boca, se miran y entran a la sombra."""
    e = CUEVA.pon(22, (148, 113, -66), mira((148, -66), (148, -80)), claro=[(0, 0, 4), (1, 3, 3), (-3, -8, 4)])
    p, b = steve(22, "feliz"), blub(22, "tamed_blub")
    piso = lambda x, y, dz=0: (x, y, e.alto(x, y, 3) + dz)
    actua(p, walk(2071, 2092, 14, piso(-.7, -2.2), piso(0, -.4), amp=30, rz=159, head=(6, 0, 0)) + [(2095, dict(FIRME, loc=piso(0, -.4), al=(0, -6, 0), ar=(0, 6, 0))), (2103, dict(head=(-36, 0, 0), pitch=-7)), (2113, {}), (2120, dict(head=(24, 0, -48), rz=138, pitch=2)), (2127, {}), (2132, dict(rz=152, head=(0, 0, 0), pitch=3))]
                 + walk(2134, 2170, 13, piso(0, -.4), piso(2.6, 4.4), amp=42, rz=152, head=(-8, 0, 0)), ritmo(22, (2134, 2170)))
    q = [piso(.5, -2.25), piso(.7, -1.55), piso(1.0, -.8), piso(1.65, .45), piso(2.3, 1.7), piso(2.95, 2.95), piso(3.6, 4.2)]
    b.play(mezcla([(2071, dict(loc=q[0], rz=159))], brinco(2071, 2082, q[0], q[1], .26), brinco(2083, 2094, q[1], q[2], .26), [(2096, dict(pitch=0)), (2104, dict(pitch=-20)), (2112, {}), (2116, dict(pitch=0, rz=159)), (2120, dict(rz=230)), (2128, dict(rz=230)), (2132, dict(rz=152))],
                  *[brinco(2134 + 9 * i, 2143 + 9 * i, q[2 + i], q[3 + i], .3) for i in range(4)]), ritmo(22, (2071, 2096), (2132, 2170)))
    g = S.niebla().nodes
    S._clave(g["COLOR"].inputs["Color"], "default_value", S.lineal((26, 60, 78)), 2071)
    for k, v in zip(("From Min", "From Max", "To Max"), (26, 120, .92)):
        S._clave(g["TRAMO"].inputs[k], "default_value", v, 2071)
    camera(22, [(2071, (-10.5, -21, 12), (11, 18, 15), 15), (2170, (-5.2, -11, 4.8), (9.5, 18, 10), 15)], "LINEAR")
