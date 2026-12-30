"""El charco: el gancho (plano 1) y la caída en la guarida (plano 8), con el mismo encuadre; después, la carrera por el bosque (plano 9)."""
import bmesh

from comun import *

CAM = ((-1.3, -5.2, 3.1), (.3, 0, .35), 37)
HONDO = -.95
FIRME = dict(ll=(0, 0, 0), lr=(0, 0, 0))
CRUZADOS = dict(al=(-62, 40, 0), ar=(-70, -40, 0))


def c01():
    """Cuadros 1 a 3: entra confiado, cada golpe le quita vida sin que la netherite sirva, muere y quedan sus piezas."""
    charco(1, (2.6, 0, 2.5))
    p, ropa = steve(1, ("casco", "pechera", "pantalon", "botas"), "feliz")
    encanta(ropa)
    actua(p, [(1, dict(loc=(.95, 0, -.25), rz=-90, pitch=4, lado=0, head=(-4, 0, 24), ll=(45, 0, 0), lr=(-15, 0, 0), al=(-34, -30, 0), ar=(26, 30, 0))), (4, dict(loc=(.7, 0, -.62), ll=(38, 0, 0), lr=(-22, 0, 0), al=(-70, -48, 0), ar=(-50, 48, 0))),
              (7, dict(FIRME, loc=(.45, 0, HONDO), rz=-80, pitch=12, head=(10, 0, 20))), (12, dict(loc=(.2, 0, HONDO), rz=-50, pitch=-7, head=(-10, 0, 20), al=(-6, -62, 0), ar=(-6, 62, 0))), (19, dict(loc=(.05, 0, HONDO), rz=-26, pitch=-8, head=(-8, 0, 6))),
              (22, dict(pitch=13, head=(20, 0, 0), al=(-44, -34, 0), ar=(-44, 34, 0))), (28, dict(pitch=5, head=(34, 0, -8), al=(-52, -14, 0), ar=(-52, 14, 0))), (33, {}),
              (36, dict(pitch=-10, lado=-7, head=(-6, 0, 10), al=(-60, -50, 0), ar=(-30, 40, 0))), (39, dict(pitch=4, lado=0, head=(26, 0, 0), ar=(-74, -30, 0), al=(-10, -24, 0))), (41, dict(ar=(-56, -22, 0))), (43, dict(ar=(-76, -30, 0))), (46, dict(ar=(-56, -22, 0), head=(2, 0, 0))),
              (49, dict(pitch=15, lado=6, head=(18, 0, 0), al=(-70, -40, 0), ar=(-70, 40, 0))), (53, dict(loc=(.1, -.05, HONDO), rz=38, pitch=8, lado=0, head=(-10, 0, 18), al=(-128, -20, 0), ar=(-96, 20, 0))), (59, dict(loc=(.32, -.05, HONDO), rz=56, pitch=14, al=(-92, -20, 0), ar=(-136, 20, 0))),
              (62, dict(loc=(.26, 0, HONDO), pitch=-12, head=(-16, 0, 0), al=(-60, -60, 0), ar=(-60, 60, 0))), (67, dict(loc=(.3, 0, HONDO), rz=34, pitch=12, head=(-8, 0, -14), al=(-118, 8, 0), ar=(-20, 24, 0))), (71, dict(al=(-104, 8, 0))),
              (74, dict(pitch=-8, lado=-14, head=(-22, 0, 0), al=(-70, -40, 0), ar=(-40, 40, 0))), (78, dict(loc=(.24, 0, -1.05), rz=26, lado=-44, head=(-8, 20, 0))), (84, dict(loc=(.1, 0, -1.5), lado=-86, head=(0, 10, 0), al=(-40, -20, 0), ar=(-40, 30, 0)))], ritmo(1, (1, 55), (60, 85)))
    for f, c in ((19, "parpadeo"), (21, "golpe"), (27, "sorpresa"), (34, "golpe"), (39, "asombro"), (48, "golpe"), (52, "asombro"), (61, "golpe"), (66, "triste"), (72, "golpe")):
        face(p, f, c)
    rojo(p, (21, 26), (34, 39), (48, 52), (61, 66), (72, 84))
    vis(p, (1, 84))
    camera(1, [(1, (-.9, -4.5, 2.6), (1.0, 0, .5), 37), (113, *CAM)])
    for i, (x, y, k) in enumerate(((-.6, .1, "helmet"), (.35, -.5, "chestplate"), (.75, .4, "leggings"), (-.05, .8, "boots"))):
        o = it(1, f"netherite_{k}", size=.5)
        flota = lambda f: .1 + .045 * math.sin(f * .16 + i)
        move(o, [(f, dict(loc=(-.1 + (x + .1) * t, y * t, -.1 + (flota(f) + .1) * t + 4 * (.6 + .08 * i) * t * (1 - t)), rot=(0, 0, 40 * i + 3 * (f - 85)))) for f in range(85, 114) for t in [min(1, (f - 85) / (11 + i))]])
        vis(o, (85, 113))
        gotas(1, (x, y, -.05), 96 + i, 4, .025, .06, 40 + i, 13, talla=1.6)
    humo(1, (-.1, 0, -.05), 85, 1.1)
    gotas(1, (.6, 0, -.08), 1, 26, .06, .12, 1, 18)
    gotas(1, (.5, 0, -.05), 5, 60, .08, .17, 2, 26)
    for f, x, y in ((22, .05, -.3), (35, 0, -.3), (49, .1, -.3), (62, .3, -.3)):
        gotas(1, (x, y, -.05), f, 14, .06, .09, f, 18, talla=1.8)
    gotas(1, (-.3, -.1, -.05), 78, 44, .07, .13, 9, 22)


def pocion(n, at, f0, f1):
    """Remolinos de poción de regeneración del juego: nacen alrededor del cuerpo, suben y pasan de effect_7 a effect_0."""
    pasos, dura = (7, 5, 3, 1), 6
    for i, f in enumerate(range(f0, f1, 2)):
        a, r = i * 2.4, .42 + .16 * (i * .618 % 1)
        p = Vector(at) + Vector((r * math.cos(a), r * math.sin(a), .1 + .85 * (i * .382 % 1)))
        for k, s in enumerate(pasos):
            o = bpy.data.objects.new("pocion", K._laminas("pocion", [(0, 0, 0, f"effect_{s}", (255, 128, 214))]))
            SH[n].objects.link(o)
            K.P._de_frente(n, o)
            g = f + k * dura
            move(o, [(g + j, dict(loc=p + Vector((0, 0, .5 * (1 - (1 - (k * dura + j) / (len(pasos) * dura)) ** 2))))) for j in range(dura)])
            vis(o, (g, g + dura - 1))


def c08():
    """Cuadros 20 a 23: lo persiguen por la guarida, cae en el charco de los chorros, espera morirse, se cura y sale detrás de Frijol."""
    e = GUARIDA.pon(8, (-564, 39, 1541), 180)
    e.techo = 2
    caidas(8, e)
    p, ropa = steve(8, cara="sorpresa")
    encanta(ropa[1:])
    corre_ = carrera(2013, 2039, (1, 8.3), (.42, 3.1), e, panico=1, head=(0, 0, 74))
    cae = [(2041, dict(loc=(.4, 2.72, 0), rz=2, pitch=22, lado=0, head=(-8, 0, 30), ll=(34, 0, 0), lr=(-22, 0, 0), al=(-120, -30, 0), ar=(-96, 30, 0))), (2044, dict(loc=(.38, 2.5, .04), rz=0, pitch=44, head=(-20, 0, 0), ll=(14, 0, 0), lr=(-6, 0, 0), al=(-150, -46, 0), ar=(-138, 46, 0))),
           (2047, dict(loc=(.34, 2.1, .1), pitch=68, head=(-30, 0, 0))), (2050, dict(FIRME, loc=(.28, 1.55, -.02), pitch=89, head=(-24, 0, 0), al=(-168, -40, 0), ar=(-160, 40, 0))), (2053, dict(loc=(.22, 1.2, -.36), pitch=95, head=(-10, 0, 0))), (2059, dict(loc=(.15, 1.0, -.72), pitch=91)), (2090, dict(loc=(.1, 1.0, -.72)))]
    sube = [(2096, dict(loc=(.05, .8, -2.2))), (2097, {}), (2106, dict(QUIETO, loc=(0, 0, -2.8), rz=0)), (2117, dict(loc=(0, 0, -1.95))), (2129, dict(loc=(0, 0, -1.02))), (2136, dict(loc=(0, 0, HONDO))), (2161, {})]
    adios = [(2169, dict(rz=-16, head=(4, 0, -26), pitch=2)), (2176, dict(rz=-24, head=(-4, 6, -40), ar=(-70, 60, 0)))] + [(2182 + 6 * i, dict(ar=(-150, (-30, -62)[i % 2], 0), lado=(4, 0)[i % 2], head=(-4, (8, 3)[i % 2], -40))) for i in range(6)] + [
        (2223, dict(ar=(-40, 12, 0), lado=0, head=(12, 0, -20))), (2231, dict(rz=-8, ar=(0, 5, 0), head=(16, 0, 0), pitch=3)), (2238, dict(rz=0, head=(-10, 0, 0), pitch=-3, **CRUZADOS)), (2275, {})]
    cura = [(2281, dict(head=(-4, 12, 0))), (2291, {}), (2295, dict(pitch=-8, head=(-8, 0, 0), al=(-40, -30, 0), ar=(-40, 30, 0))), (2303, dict(pitch=5, head=(28, 0, 0), al=(-58, -8, 0), ar=(-58, 8, 0))), (2315, dict(head=(24, 0, 22), al=(-82, -10, 0))), (2326, dict(head=(24, 0, -22), al=(-58, -8, 0), ar=(-82, 10, 0))), (2337, dict(head=(22, 0, 0), ar=(-58, 8, 0))),
            (2345, dict(ar=(-76, -34, 0), al=(-6, -10, 0), head=(32, 0, 0), pitch=7))] + [(2349 + 4 * i, dict(ar=(-(58, 78)[i % 2], -(26, 34)[i % 2], 0))) for i in range(4)] + [(2372, dict(head=(4, 0, 0), pitch=0)),
            (2379, dict(pitch=9, head=(12, 0, 0), al=(16, -20, 0), ar=(16, 20, 0))), (2385, dict(loc=(0, 0, HONDO + .32), pitch=-9, head=(-14, 0, 0), al=(-158, -34, 0), ar=(-158, 34, 0))), (2391, dict(loc=(0, 0, HONDO), pitch=4, head=(0, 0, 0), al=(-140, -44, 0), ar=(-140, 44, 0))), (2398, dict(pitch=-6))]
    ola = lambda f, tarde=0: math.sin((f - 2412) * .15 - tarde)
    boya = lambda f: (.12 * math.sin((f - 2412) * .075), -1 + .1 * ola(f, 2), -.13 + .1 * ola(f))
    rey = lambda f: dict(loc=boya(f), pitch=-79 + 9 * ola(f, .9), lado=9 * ola(f, 1.6), rz=11 * math.sin((f - 2415) * .075), head=(-8 + 9 * ola(f, 1.8), 0, 0), al=(-162 + 15 * ola(f, 2.4), 24, 0), ar=(-162 + 15 * ola(f, 2.9), -24, 0), ll=(-5 - 14 * ola(f, 2.2), -10, 0), lr=(-5 - 14 * ola(f, 3.6), 10, 0))
    flota = [(2405, dict(loc=(0, -.5, -.62), pitch=-42, head=(8, 0, 0), al=(-150, -60, 0), ar=(-150, 60, 0), ll=(-10, 0, 0), lr=(-4, 0, 0)))] + [(f, rey(f)) for f in range(2416, 2481, 4)]
    sale_ = [(2485, dict(head=(34, 0, 0), lado=0, al=(-120, -50, 0), ar=(-120, 50, 0))), (2492, dict(loc=(0, -.62, -.4), pitch=-48, head=(26, 0, 40), al=(-70, -70, 0), ar=(-90, 70, 0), ll=(-24, 0, 0), lr=(10, 0, 0))), (2500, dict(FIRME, loc=(0, -.28, HONDO), rz=60, pitch=6, head=(0, 0, 50), al=(-50, -50, 0), ar=(-50, 50, 0))), *carrera(2507, 2518, (.01, .1), (.08, 1.25), e, rz=173), (2523, dict(loc=(.13, 1.7, .12), pitch=8, al=(-120, -24, 0), ar=(-120, 24, 0), ll=(-46, 0, 0), lr=(20, 0, 0))), (2527, dict(loc=(.18, 2.2, .2), ll=(-30, 0, 0), lr=(4, 0, 0))),
             (2531, dict(loc=(.22, 2.62, 0), pitch=2, ll=(-16, 0, 0), lr=(12, 0, 0), al=(-60, -40, 0), ar=(-60, 40, 0))), (2536, dict(loc=(.25, 2.95, .02), pitch=-26, head=(20, 0, 0), ll=(-34, 0, 0), lr=(22, 0, 0), al=(-150, -50, 0), ar=(-100, 60, 0))), (2541, dict(loc=(.26, 3.0, .02), pitch=-14, al=(-90, -70, 0), ar=(-160, 50, 0), ll=(-12, 0, 0), lr=(10, 0, 0))), (2548, dict(FIRME, loc=(.27, 3.02, 0), pitch=20, head=(-14, 0, 0), al=(-40, -30, 0), ar=(-50, 30, 0)))]
    actua(p, corre_ + cae + sube + adios + cura + flota + sale_ + carrera(2552, 2585, (.28, 3.12), (1, 8.7), e, rz=173), ritmo(8, (2013, 2060), (2370, 2410), (2480, 2586)), aire=[(2132, 2162, .15), (2238, 2275, .5)])
    clava(p, 2502, 2518, [("Right", 2504, 2508), ("Left", 2508, 2512), ("Right", 2512, 2516)], HONDO)
    vis(p, (2013, 2096), (2107, 2585))
    for f, c in ((2040, "asombro"), (2045, "golpe"), (2094, "parpadeo"), (2280, "un_ojo"), (2292, "asombro"), (2319, "sorpresa"), (2370, "feliz"), (2412, "parpadeo"), (2481, "sorpresa")):
        face(p, f, c)
    b, O = blub(8), (-.75, 2.75, 0)
    quieto = lambda f, rz, **k: (f, dict(k, loc=O, rz=rz))
    oye = lambda f0, f1: [(f, dict(left_ear=((-30, -44)[i % 2], 0, 0), right_ear=((-44, -30)[i % 2], 0, 0))) for i, f in enumerate(range(f0, f1, 3))] + [(f1, dict(left_ear=(0, 0, 0), right_ear=(0, 0, 0)))]
    b.play(mezcla(brincos(2013, 10, (.2, 6.5, 0), (-.05, 5.3, 0), (-.5, 4.1, 0), O, rz=-6), [quieto(2044, -34, pitch=0), quieto(2048, 10), quieto(2051, 4, pitch=-9), quieto(2056, 0, pitch=0), quieto(2068, 0), quieto(2073, 96), quieto(2078, 96), quieto(2084, 12), quieto(2114, 12), quieto(2121, 100), quieto(2132, 100), quieto(2140, 12)],
                  [quieto(2177, 12), quieto(2182, 20, roll=0), quieto(2188, 20, roll=12), quieto(2209, 20), quieto(2214, 20, roll=0), quieto(2257, 20)], [quieto(2261, 20, tapa=(0, 0, 0)), quieto(2264, 20, tapa=(-14, 0, 0)), quieto(2268, 150, tapa=(0, 0, 0))], oye(2264, 2281), [quieto(2283, 150), quieto(2292, 20), quieto(2422, 20)],
                  [quieto(2427, 20, tapa=(-14, 0, 0)), quieto(2432, 158, tapa=(0, 0, 0))], oye(2427, 2441), brinco(2434, 2445, O, O, .2, (158, 158)),
                  brincos(2452, 9, O, (-.3, 4.5, 0), (.4, 6.3, 0), (.9, 8.1, 0), (1, 9.9, 0), (1, 11.7, 0), (1.1, 13.5, 0), (1.4, 15.3, 0), (1.5, 17.4, 1), (1.5, 19.4, 2), (1.5, 21, 3), (1.5, 22.8, 3), (1.5, 24.5, 4), (1.5, 25.6, 5), rz=158, h=.42)), ritmo(8, (2013, 2058), (2068, 2086), (2259, 2293), (2422, 2585)))
    s = mob(8, "stalker")
    para = [(2067, dict(pitch=0)), (2075, dict(pitch=-10)), (2077, dict(RightLeg=(16, 0, 0), LeftLeg=(-16, 0, 0))), (2082, dict(pitch=0, RightLeg=(0, 0, 0), LeftLeg=(0, 0, 0)))]
    asoma = [(2083, dict(rz=0, pitch=0, Head=(0, 0, 0))), (2089, dict(pitch=14, Head=(20, 0, 0))), (2095, dict(Head=(20, 0, 26))), (2101, dict(Head=(20, 0, -26))), (2107, dict(pitch=0, Head=(0, 0, 0)))]
    fuga = ((1, 13, 0), (3, 16, 0), (8, 16.5, 0))
    s.play(mezcla(ruta(2013, 2082, (.6, 12.6, 0), (.1, 8, 0), (0, 4.5, 0), frena=14), clip("stalker", "run", 2013, 2073, 1.1), para, clip("stalker", "idle", 2083, 2108), asoma, [(f, dict(rz=va(f, (2108, 0), (2130, 175)))) for f in range(2108, 2131)], ruta(2128, 2260, (0, 4.5, 0), (.5, 8, 0), *fuga, arranca=16), clip("stalker", "walk", 2118, 2260, 1.2, .25)), ritmo(8, (2013, 2083), (2108, 2261)))
    g = mob(8, "scavenger")
    alto = lambda f: .8 + .06 * math.sin(f * .16)
    vuela = lambda f0, f1, *q, **m: [(f, dict(k, loc=(k["loc"].x, k["loc"].y, alto(f)))) for f, k in ruta(f0, f1, *q, **m)]
    g.play(mezcla(vuela(2013, 2044, (1.7, 13, 0), (1.5, 9.2, 0)), vuela(2045, 2078, (1.5, 9.2, 0), (1.5, 7.6, 0), frena=12), [(f, dict(loc=(1.5, 7.6, alto(f)), rz=va(f, (2110, 0), (2134, 180)))) for f in range(2079, 2135)], vuela(2135, 2245, (1.5, 7.6, 0), (1.5, 11, 0), *fuga, arranca=18), clip("scavenger", "move", 2013, 2245), clip("scavenger", "shoot", 2034, 2047)), ritmo(8, (2013, 2078), (2110, 2246)))
    vis_mob(s, (2013, 2260))
    vis_mob(g, (2013, 2245))
    camera(8, [(2013, *CAM), (2102, *CAM), (2162, (-.7, -3.4, 1.7), (.05, 0, .55), 32), (2279, (-.7, -3.4, 1.7), (-.1, 0, .55), 32), (2316, (-.7, -3.9, 1.9), (-.3, .3, .65), 29), (2410, (-.9, -4.7, 3), (0, .35, .2), 31), (2489, (-1.1, -4.4, 2.8), (.1, 1, .35), 28), (2538, (-.7, -2.4, 2.5), (.4, 3, .7), 25), (2585, (.1, .3, 2.3), (.9, 7, 1), 25)])
    a = it(8, "alma_scavenger", size=.6, rel=MOD + "entity/scavenger/scavenger_projectile")
    move(a, [(2040, dict(loc=(1.45, 8.7, 1.75))), (2060, dict(loc=(-.6, -4.2, 1.95)))])
    vis(a, (2040, 2060))
    gotas(8, (.25, .6, -.05), 2050, 80, .1, .2, 3, 30, (0, -.02, 0))
    gotas(8, (.2, 0, -.05), 2052, 40, .07, .13, 4, 24)
    for f, x, y in ((2069, .1, .2), (2080, -.05, .3), (2094, .1, .25)):
        gotas(8, (x, y, -.08), f, 4, .02, .05, f, 12, talla=1.5)
    gotas(8, (0, -.05, -.05), 2121, 10, .035, .05, 6, 16, talla=1.7)
    pocion(8, (0, -.05, -.1), 2281, 2376)
    gotas(8, (0, 0, -.05), 2385, 14, .06, .1, 7, 20)
    gotas(8, (0, -.2, -.05), 2408, 22, .07, .1, 8, 22)
    gotas(8, (0, .1, -.05), 2494, 20, .06, .1, 9, 20)
    gotas(8, (.1, 1.5, -.05), 2520, 16, .05, .11, 10, 20)
    for f, y in ((2528, 2.3), (2538, 3), (2545, 3), (2554, 3.4), (2560, 4.4), (2566, 5.4), (2572, 6.4)):
        gotas(8, (.3 + (y - 2.3) * .1, y, .7), f, 5, .035, .03, f, 13, talla=1.5)


def poda(e, x0, x1, y0, y1, z1):
    """Quita solo en este plano las lianas que cuelgan por debajo de z1 y tapan la carrera; los demás planos conservan su malla."""
    o = e.objetos["terreno"]
    o.data = o.data.copy()
    b = bmesh.new()
    b.from_mesh(o.data)
    lianas = {i for i, m in enumerate(o.data.materials) if "vines" in m.name}
    dentro = lambda c: x0 < c.x < x1 and y0 < c.y < y1 and c.z < z1
    bmesh.ops.delete(b, geom=[c for c in b.faces if c.material_index in lianas and dentro(o.matrix_world @ c.calc_center_median())], context="FACES")
    b.to_mesh(o.data)
    b.free()


def c09():
    """Cuadro 24: ya afuera, Steve corre empapado detrás de Frijol entre los troncos, lo llama y se le escapa."""
    e = charco(9, (2.6, 0, 2.5), (5, 1.5, 2.5), (8, 3, 2.5), (11, 4, 2.5), (14, 4, 2.2), (17, 3.8, 2), (20, 3.9, 2))
    poda(e, 0, 23, -4, 7, 8)
    p, ropa = steve(9, cara="sorpresa")
    encanta(ropa[1:])
    P, Q, R = (4.4, 1.2), (9, 3.2), (13.4, 5)
    giro = hacia(P, Q)
    actua(p, carrera(2586, 2619, P, Q, e) + [(2624, dict(FIRME, loc=sobre(e, 9.08, 3.24), rz=giro, pitch=-12, head=(8, 0, 0), al=(-40, -50, 0), ar=(-40, 50, 0), ll=(-26, 0, 0), lr=(4, 0, 0))), (2629, dict(FIRME, loc=sobre(e, 9.1, 3.25), pitch=4, al=(-10, -20, 0), ar=(-10, 20, 0))),
              (2635, dict(pitch=-9, head=(-6, 0, 0), al=(-148, 26, 0), ar=(-148, -26, 0))), (2639, dict(pitch=11, head=(-16, 0, 0))), (2647, dict(pitch=9)), (2651, dict(pitch=-4, head=(-4, 0, 0))), (2655, dict(pitch=12, head=(-14, 0, 0))), (2661, dict(pitch=8, al=(-40, -16, 0), ar=(-50, 16, 0)))]
          + carrera(2665, 2699, (9.18, 3.28), R, e), ritmo(9, (2586, 2630), (2632, 2642), (2649, 2700)))
    for f, c in ((2610, "parpadeo"), (2613, "sorpresa"), (2636, "asombro"), (2661, "triste")):
        face(p, f, c)
    en = lambda x, y: sobre(e, x, y)
    blub(9).play(brincos(2586, 14, en(6.9, 1.7), en(8.9, 2.6), en(10.7, 3.6), en(12.6, 3.8), en(14.5, 3.8), en(16.9, 3.8), en(18.5, 3.9), en(21, 4), en(22.8, 4.1), h=.4), ritmo(9, (2586, 2699)))
    camera(9, [(2586, (.6, -1.5, 3.4), (6.4, 2, 2.6), 29), (2620, (4, .5, 4.1), (10.2, 3, 3.4), 29), (2664, (5, 1.3, 4.7), (12, 3.8, 3.9), 29), (2699, (7.4, 2.7, 5.4), (15, 4.5, 4.3), 29)])
    for f, x, y in ((2588, 4.7, 1.3), (2595, 5.6, 1.7), (2602, 6.6, 2.2), (2610, 7.7, 2.7), (2621, 9.2, 3.3)):
        gotas(9, (*sobre(e, x, y)[:2], sobre(e, x, y)[2] + .7), f, 4, .035, .03, f, 13, talla=1.5)
