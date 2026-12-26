"""Dentro de la montaña hueca, con la boca por la que entraron al fondo: las pisadas y, en una sola toma, el Sniffer, el trago y el eructo."""
from comun import *

S0, F0 = Vector((-.35, -.05, 0)), Vector((.55, -.1, 0))
S1, F1 = S0 + Vector((.81, 1.96, 0)), F0 + Vector((1.05, 1.8, 0))
CAMARA = ((.45, -5.2, 1.15), (.4, 0, 1.4), 27)
POLVO = dict(mats=("#C25A5E", "#E08A86", "#6E7F74"), sprites=("generic_3", "generic_5", "generic_7"))
ALERTA = dict(rz=34, head=(-22, 0, 44), al=(-14, -16, 0), ar=(-14, 16, 0))


def sitio(n):
    """Repisa junto a la boca oeste, con la cámara mirando al oeste: Steve y el Blub arriba; un bloque más abajo y a la derecha (norte), el claro del Sniffer."""
    CUEVA.pon(n, (228, 100, -190), mira((228, 0), (208, 0)), claro=[(0, 0, 3), (.5, -4, 4), (3, -9, 5), (8, 1, 5)])
    lamp(SH[n], "AREA", (4, 9, 6), (0, 0, 1), 900, (1, .62, .74), 5)
    lamp(SH[n], "AREA", (-5, 3, 5), (0, 1, 1.4), 260, (.42, .9, 1), 4)
    lamp(SH[n], "AREA", (.4, -4.6, 2.4), (.2, 0, 1.2), 60, (.82, .93, 1), 2)


def tirita(f0, f1, paso=4, g=3, **base):
    """Temblor de miedo: las piernas chocan en el sitio y, si se dan los brazos `al` y `ar`, tiemblan a destiempo."""
    tiembla_ = lambda v, d: (v[0] + d, *v[1:])
    return [(f, dict(base, ll=((g, -g)[i % 2], 0, 0), lr=((-g, g)[i % 2], 0, 0), **{b: tiembla_(base[b], (g, -g)[(i + j) % 2]) for j, b in enumerate(("al", "ar")) if b in base})) for i, f in enumerate(range(f0, f1, paso))]


def arco(a, b, t, z=0):
    """Pose a la fracción t de un camino curvo de a a b que acaba andando hacia la cámara."""
    d = a - b
    c = b + Vector((0, d.length_squared / (2 * d.y), 0))
    v = (c - a).lerp(b - c, t)
    return dict(loc=a.lerp(c, t).lerp(c.lerp(b, t), t) + Vector((0, 0, z)), rz=math.degrees(math.atan2(v.x, -v.y)))


def c13():
    """Una toma: entran por la repisa, en curva y sin rozar el escalón de sculk, comiendo una baya; tres pisadas los frenan, una sombra les cae desde la derecha y miran arriba; llega el Sniffer y ruge; Steve se planta con la pala y manda correr a Frijol; Frijol va hacia él, crece a tirones, se lo traga, se desinfla y vuelve a sentarse; Steve mira entre los dedos, eructo y mirada seca."""
    sitio(13)
    claro = lamp(SH[13], "AREA", (3, -8.5, 7), (5, .6, 1), 900, (.8, 1, .97), 3).data
    for f, e in ((2280, 0), (2304, 900)):
        claro.energy = e
        claro.keyframe_insert("energy", frame=f)
    p, b, s = steve(13, "feliz"), blub(13, "tamed_blub"), mob(13, "sniffer")
    u = Vector((.979, .205, 0))
    pie, c = Vector((2.3, -.1, -1)), Vector((9.13, 1.4, -1))
    guardia, tapado = Vector((1.3, .1, 0)), dict(al=(-138, -30, 0), ar=(-138, 30, 0))
    z = lambda v, h: v + Vector((0, 0, h))
    lejos = (2231, 2247, 2263)
    q = [arco(F1, F0, i / 4) for i in range(5)]
    entra = [brinco(2172 + 14 * i, 2185 + 14 * i, a["loc"], c["loc"], .24, (a["rz"], c["rz"])) for i, (a, c) in enumerate(zip(q, q[1:]))]

    pasos, pisadas = marcha(2281, 2353, c + u * 4.4, c, 36, 22)
    quieta = {f"{l}_{q}_leg": (0, 0, 0) for l in ("left", "right") for q in ("front", "mid", "hind")}
    s.play([(2281, dict(rz=-78, talla=2.3, mandibula=(4, 0, 0)))] + pasos + [(2359, dict(quieta, roll=0, loc=c, head=(12, 0, 0), mandibula=(0, 0, 0))), (2363, dict(head=(-16, 0, 0), mandibula=(44, 0, 0)))]
           + [(f, dict(head=(-16, 0, (5, -5)[i % 2]), mandibula=((46, 38)[i % 2], 0, 0))) for i, f in enumerate(range(2365, 2380, 3))]
           + [(2384 + 14 * i, dict(head=((-8, 0)[i % 2], 0, (0, 4, 0, -4)[i % 4]), mandibula=((18, 8)[i % 2], 0, 0))) for i in range(11)]
           + [(2538, dict(head=(16, 0, 0, 0, 0, .1), mandibula=(8, 0, 0))), (2548, dict(head=(24, 0, 0, 0, 0, .25))), (2556, dict(head=(20, 0, 0, 0, 0, .25), mandibula=(30, 0, 0))), (2566, {}), (2569, dict(head=(4, 0, 0), mandibula=(14, 0, 0))), (2573, {}),
              (2576, dict(loc=c + u * .3, head=(-16, 0, 0), mandibula=(6, 0, 0), left_ear=(0, -28, 0), right_ear=(0, 28, 0), left_front_leg=(-24, 0, 0), right_front_leg=(-24, 0, 0))), (2580, dict(loc=c + u * .45, head=(-22, 0, 0), mandibula=(40, 0, 0)))]
           + [(f, dict(loc=z(c + u * .9, (1.2, 3.2, 2.9, 3.1, 2.9)[i]), head=(-6, 0, (16, -16)[i % 2]), mandibula=((44, 26)[i % 2], 0, 0), left_front_leg=((-50, 10)[i % 2], 0, 0), right_front_leg=((10, -50)[i % 2], 0, 0))) for i, f in enumerate(range(2582, 2591, 2))], ritmo(13, (2359, 2380), (2566, 2590)))
    for o in s.meshes:
        vis(o, (2281, 2590))

    baja = [brinco(2508, 2521, F0, Vector((1.5, -1.22, -1)), .8, (10, 60)), brinco(2526, 2540, Vector((1.5, -1.22, -1)), pie, .34, (60, 102))]
    sube = [brinco(2638, 2650, Vector((2.6, .05, -1)), Vector((2.3, -.75, -1)), .34, (-40, -90)), brinco(2652, 2664, Vector((2.3, -.75, -1)), Vector((.95, -.1, 0)), .85, (-90, -8))]
    sentado = dict(body=(-3, 0, 0), front_left_leg=(8, 0, 0), front_right_leg=(8, 0, 0), back_left_leg=(-20, 0, 0), back_right_leg=(-20, 0, 0))
    grande = c - u * 1.3
    crece = [(2554, dict(s_head=(1, 1, 1), talla=1, tapa=(0, 0, 0), pitch=-10)), (2559, dict(s_head=(1.18, 1.18, .72), pitch=0)), (2562, dict(s_head=(.92, .92, 1.15), tapa=(-46, 0, 0))), (2567, dict(s_head=(1, 1, 1))),
             (2569, dict(talla=2.4, tapa=(-54, 0, 0), loc=Vector((2.8, -.42, -1)))), (2571, dict(talla=2, tapa=(-48, 0, 0))), (2574, {}), (2576, dict(talla=3.8, tapa=(-84, 0, 0), loc=Vector((3, -.95, -1)))), (2578, dict(talla=3.4, tapa=(-74, 0, 0))), (2581, dict(loc=Vector((2.88, -.95, -1)), pitch=-6)),
             (2583, dict(talla=14.6, tapa=(-80, 0, 0), loc=grande, pitch=0, s_head=(.62, 1, 1))), (2585, dict(talla=14, tapa=(-70, 0, 0))), (2588, dict(tapa=(-76, 0, 0))), (2590, dict(tapa=(-30, 0, 0))), (2591, dict(tapa=(0, 0, 0), s_head=(1.1, 1.1, .84))), (2594, dict(s_head=(.95, .95, 1.1))), (2597, dict(s_head=(1.03, 1.03, .97), rz=102)),
             (2601, dict(s_head=(1.12, .95, 1.02), talla=11.5, rz=70)), (2604, dict(s_head=(.96, 1.1, 1.04), talla=9, rz=38, loc=Vector((6.2, .7, -1)))), (2607, dict(s_head=(1.12, 1.05, .95), talla=7.8, rz=4, loc=Vector((5.4, .5, -1)))), (2610, dict(s_head=(1.12, 1.12, .98), tapa=(-9, 0, 0))), (2613, dict(tapa=(0, 0, 0))),
             (2616, dict(tapa=(-9, 0, 0))), (2619, dict(tapa=(0, 0, 0))), (2622, dict(s_head=(.88, .88, 1.2), pitch=-10)), (2625, dict(s_head=(1.2, 1.2, .78), pitch=3, talla=6.6)), (2627, dict(s_head=(.95, .95, 1.06), talla=3.9, loc=Vector((3.9, .2, -1)))), (2629, dict(s_head=(1.08, 1.08, .92), talla=4.2, pitch=0)),
             (2631, dict(talla=1.9, s_head=(1, 1, 1), loc=Vector((2.95, -.18, -1)))), (2633, dict(talla=2.1)), (2635, dict(talla=1, loc=Vector((2.6, .05, -1)), rz=-10)), (2637, dict(rz=-40))]
    b.play(mezcla([(2171, q[0])], *entra, [(2173 + 3 * i, dict(tapa=((-12, 0)[i % 2], 0, 0))) for i in range(19)], [(2230, dict(tapa=(0, 0, 0)))], clip("blub", "flapping", 2233, 2247, 1.8),
                  [(2250, dict(pitch=0, rz=0)), (2260, dict(pitch=-6, rz=0)), (2266, dict(pitch=-14, rz=34)), (2280, dict(pitch=-16, rz=38))],
                  [(2281, dict(loc=F0)), (2294, dict(rz=74, pitch=-10)), (2310, dict(roll=0)), (2318, dict(roll=11, pitch=-14)), (2338, dict(roll=11)), (2346, dict(roll=0)), (2360, dict(pitch=-10, left_ear=(0, 0, 0), right_ear=(0, 0, 0))), (2364, dict(pitch=-4, left_ear=(-52, 0, 0), right_ear=(-52, 0, 0)))],
                  [(2367 + 3 * i, dict(left_ear=((-58, -44)[i % 2], 0, 0), right_ear=((-44, -58)[i % 2], 0, 0))) for i in range(5)], [(2384, dict(left_ear=(0, 0, 0), right_ear=(0, 0, 0), rz=74, pitch=0)), (2394, dict(rz=20, pitch=-12)), (2410, {}), (2418, dict(rz=66, pitch=-14))], clip("blub", "flapping", 2424, 2444, 1.4),
                  [(2448, dict(rz=66)), (2456, dict(rz=48, pitch=-18, roll=0)), (2466, {}), (2472, dict(roll=15)), (2484, {}), (2489, dict(roll=-13)), (2498, {}), (2503, dict(roll=0, pitch=0, rz=10))], *baja, [(2542, dict(rz=102, pitch=0)), (2548, dict(pitch=-13))], crece, *sube,
                  [(2666, dict(rz=-8, roll=0, pitch=0, **sentado))], clip("blub", "flapping", 2670, 2682), [(2685, dict(rz=-8, tapa=(0, 0, 0))), (2692, dict(rz=-34)), (2703, {}), (2709, dict(rz=-8, s_head=(1.12, 1.12, 1))), (2713, {}), (2717, dict(tapa=(-42, 0, 0), pitch=-9, s_head=(1, 1, 1)))],
                  [(2720 + 3 * i, dict(tapa=((-34, -42)[i % 2], 0, 0))) for i in range(5)], [(2739, dict(tapa=(0, 0, 0), pitch=0)), (2760, {})], clip("blub", "flapping", 2742, 2759, 1.4)), ritmo(13, (2171, 2230), (2364, 2382), (2508, 2542), (2554, 2666), (2713, 2736)))

    atras = S0 + Vector((-.2, 0, 0))
    aparta, senala = dict(al=(-46, -34, 0), ar=(-46, 34, 0)), lambda f, abre: (f, dict(al=((-88, 6, 0), (-52, -12, 0))[abre], pitch=(10, 3)[abre], head=((26, 0, 10), (18, 0, 12))[abre]))
    carga = {2402: (-128, 6, 0), 2406: (-112, -6, 0), 2410: (-98, -2, 0), 2416: (-90, -4, 0), 2420: (-94, -4, 0)}
    con_pala = lambda ks: [(f, dict(k, pitch=6, ar=carga.get(f, (-96, -4, 0)))) for f, k in ks]
    actua(p, [(f, dict(k, **arco(S1, S0, i / 10, k["loc"].z), pitch=(4, 1)[i % 2], ar=(-116 if i % 4 < 2 else -94, -10, 0))) for i, (f, k) in enumerate(walk(2171, 2226, 22, S1, S0, amp=19, head=(4, 0, 0)))]
                 + [(2230, dict(loc=S0, pitch=2, ar=(-114, -10, 0), head=(0, 0, 0), **FIRME)), (2233, dict(ar=(-66, 6, 0), al=(-16, -18, 0), pitch=-6, head=(-4, 0, 0))), (2240, dict(head=(10, 0, 38), pitch=-2, ar=(-30, 8, 0), al=(-6, -8, 0))), (2246, {}), (2249, dict(loc=S0 + Vector((0, 0, .1)), pitch=-4, head=(-6, 0, 0), ar=(-40, 30, 0), al=(-40, -30, 0), ll=(-8, -5, 0), lr=(8, 5, 0))), (2252, dict(loc=S0, pitch=4, head=(4, 0, 14), **FIRME)),
                    (2260, dict(head=(-8, 0, 28), pitch=0, ar=(-14, 14, 0), al=(-14, -14, 0))), (2265, dict(loc=S0 + Vector((0, 0, .14)), rz=16, pitch=-6, head=(-14, 0, 40), ar=(-64, 44, 0), al=(-64, -44, 0), ll=(-10, -6, 0), lr=(10, 6, 0))), (2268, dict(ALERTA, loc=S0, pitch=3, **FIRME)), (2274, dict(pitch=-5, head=(-24, 0, 44))), (2280, dict(pitch=0, head=(-22, 0, 44)))]
                 + [(2281, {}), (2284, dict(loc=z(S0, .1), pitch=-6, al=(-62, -44, 0), ar=(-62, 44, 0), ll=(-10, -5, 0), lr=(10, 5, 0))), (2288, dict(FIRME, loc=S0, pitch=2, rz=42, head=(-14, 0, 34)))] + tirita(2292, 2316, 3, 3.5, pitch=-2, **aparta) + [(2318, dict(FIRME, loc=z(S0, .05), pitch=4, lr=(26, 0, 0))), (2323, dict(loc=atras, pitch=-6, head=(-18, 0, 32), **FIRME))] + tirita(2327, 2358, 3, 4, **aparta)
                 + [(2360, dict(FIRME, pitch=2)), (2364, dict(pitch=-17, al=(-136, -26, 0), ar=(-136, 26, 0), head=(10, 0, 0), ll=(-10, 0, 0), lr=(16, 0, 0)))] + [(f, dict(pitch=(-18, -12)[i % 2], al=((-122, -134)[i % 2], -24, 0), ar=((-134, -122)[i % 2], 24, 0), head=((12, 5)[i % 2], 0, 0))) for i, f in enumerate(range(2367, 2381, 3))]
                 + [(2384, dict(pitch=4, al=(-24, -22, 0), ar=(-24, 22, 0), head=(-8, 0, 14), **FIRME)), (2389, dict(pitch=0, head=(20, 0, -10), rz=62, ar=(10, 16, 0))), (2393, dict(rz=74, ar=(54, 14, 0), pitch=6, head=(18, 0, -24))), (2396, dict(ar=(62, 16, 0))), (2399, dict(ar=(-40, 24, 0), pitch=-4, head=(-4, 0, 0)))]
                 + con_pala(walk(2402, 2410, 16, atras, (.4, .68, 0), 42, .03, False, rz=100, head=(-10, 0, 0)) + [(f, dict(k, ll=k["lr"], lr=k["ll"])) for f, k in walk(2412, 2420, 16, (.55, .66, 0), guardia, 36, .03, False, rz=84)[1:]]) + [(2424, dict(loc=z(guardia, -.02), rz=60, pitch=11, al=(-10, -52, 0), ar=(-88, -4, 0), head=(-20, 0, 0), ll=(-27, 0, 0), lr=(5, 0, 0)))]
                 + [(f, dict(ar=(-90 + (5, -5)[i % 2], -4 + (3, -3)[i % 2], 0), al=(-12 + (4, -4)[i % 2], -50, 0))) for i, f in enumerate(range(2427, 2448, 3))]
                 + [(2450, dict(loc=guardia, pitch=0, head=(0, 0, -44), ar=(-70, 6, 0), al=(-14, -24, 0), **FIRME)), (2455, dict(rz=4, head=(10, 0, -44), ar=(-120, 12, 0))), (2460, dict(rz=-72, pitch=-4, head=(20, 0, 10), al=(-20, -14, 0), ar=(-166, 8, 0))), senala(2464, 0), senala(2468, 1), senala(2472, 0), senala(2476, 1), senala(2480, 0), (2485, dict(pitch=7)),
                    (2489, dict(al=(-40, 6, 0), pitch=2, head=(20, 0, 2))), (2493, dict(al=(-72, -66, 0), pitch=5, head=(20, 0, -14))), (2496, dict(al=(-56, -36, 0))), (2499, dict(al=(-74, -68, 0), head=(18, 0, -16))), (2503, dict(rz=0, pitch=0, head=(0, 0, 34), al=(-30, -26, 0), ar=(-146, 8, 0))), (2508, dict(loc=z(guardia, -.02), rz=60, pitch=11, head=(-20, 0, 0), al=(-10, -52, 0), ar=(-106, -4, 0), ll=(-27, 0, 0), lr=(5, 0, 0)))] + [(f, dict(ar=(-104 + (5, -5)[i % 2], -4, 0), al=(-12 + (4, -4)[i % 2], -50, 0))) for i, f in enumerate(range(2511, 2520, 3))]
                 + [(2522, dict(head=(20, 0, -24), pitch=6)), (2526, dict(FIRME, loc=z(guardia, .14), head=(18, 0, -10), pitch=-9, al=(-74, -58, 0), ar=(-50, 30, 0))), (2530, dict(loc=guardia, pitch=4, al=(-20, -24, 0), ar=(-72, 14, 0), head=(20, 0, 0))), (2536, dict(loc=z(guardia, -.03), al=(-104, 0, 0), pitch=17, head=(10, 0, 0), ll=(-34, 0, 0), lr=(10, 0, 0))), (2542, dict(al=(-90, 0, 0), pitch=13)), (2546, dict(al=(-98, 0, 0), ar=(-96, 0, 0), pitch=12, ll=(-12, 0, 0), lr=(-12, 0, 0), loc=guardia)), (2547, {}), (2550, dict(pitch=-3, rz=80, head=(4, 0, 20), al=(-60, -30, 0), ar=(-60, 30, 0), **FIRME))]
                 + [(f, dict(k, pitch=-5, **({} if f < 2558 else dict(al=(-124, -24, 0), ar=(-124, 24, 0))))) for f, k in walk(2551, 2561, 10, guardia, S0, -32, .05, False, rz=84)[1:]] + [(2565, dict(tapado, loc=S0, rz=30, pitch=9, head=(14, 0, 0), **FIRME))] + tirita(2568, 2588, 3, 4, pitch=6, **tapado) + [(2591, dict(tapado, loc=z(S0, .17), pitch=-5, ll=(-10, -6, 0), lr=(10, 6, 0))), (2595, dict(loc=S0, pitch=14, head=(20, 0, 0), **FIRME))] + tirita(2598, 2616, 3, 4, pitch=9, **tapado) + tirita(2616, 2642, 4, 2.5, pitch=6, **tapado)
                 + [(2646, dict(tapado, pitch=3, head=(12, 0, 0), **FIRME)), (2656, dict(pitch=0, head=(2, 0, 0))), (2661, {}), (2666, dict(al=(-122, -40, 0), head=(8, 0, 8), pitch=5)), (2671, {}), (2677, dict(al=(-54, -22, 0), ar=(-130, 25, 0), head=(-6, 0, -14), pitch=0)), (2683, dict(al=(-30, -12, 0), head=(-8, 0, -16))), (2690, dict(rz=38, pitch=8, lado=9, head=(-10, 6, 40))), (2697, {}), (2703, dict(rz=30, pitch=1, lado=0, head=(12, 4, 24))), (2713, {}),
                    (2716, dict(loc=z(S0, .12), pitch=-11, al=(-84, -40, 0), head=(0, 0, 24))), (2720, dict(loc=S0, pitch=2, al=(-40, -16, 0), head=(10, 0, 24))), (2724, dict(pitch=0)), (2734, dict(ar=(-116, 20, 0), head=(6, 0, 24))), (2742, dict(ar=(-8, 8, 0), al=(4, -8, 0), pitch=5, head=(10, 0, 20))), (2746, dict(pitch=0)), (2751, dict(head=(2, 9, -28))), (2760, {})], ritmo(13, (2246, 2254), (2263, 2270), (2281, 2288), (2360, 2424), (2450, 2510), (2522, 2566), (2590, 2596), (2674, 2694), (2713, 2723), (2736, 2752)), exacto=[(2545, 2547)], aire=[(2754, 2760, .3)], pausa=[(2756, 2761)])
    for f, e in ((2232, "sorpresa"), (2243, "parpadeo"), (2245, "sorpresa"), (2264, "asombro"), (2364, "golpe"), (2382, "asombro"), (2390, "enojado"), (2425, "asombro"), (2454, "enojado"), (2505, "asombro"), (2524, "sorpresa"), (2556, "golpe"), (2662, "sorpresa"), (2744, "aburrido"), (2754, "parpadeo"), (2757, "aburrido")):
        face(p, f, e)
    vis(mano(p, it(13, "blubby_berries", size=.42, rel=BAYA), (70, 0, 0), (0, -.02, -.14)), (2171, 2230))
    vis(mano(p, it(13, "diamond_shovel", size=1.0), (0, 135, 52), (0, -.02, -.4)), (2395, 2547))
    vis(arc(it(13, "diamond_shovel", size=1.0), 2548, 2558, (1.7, -.4, 1.3), (1.6, -2.1, -.96), .3, (9, 0, -4)), (2548, 2760))

    claves = [(2171, (.42, -5.75, 1.2), (.4, 0, 1.35), 27), (2281, *CAMARA), (2304, (.4, -5.5, 1.0), (.55, 0, 1.4), 27), (2346, (.6, -10.4, .3), (2.9, 0, 1.7), 23), (2362, (.6, -10.2, .3), (2.85, 0, 1.7), 23), (2386, (.2, -7.1, .2), (1.75, 0, 1.55), 23), (2420, (.5, -6.4, .4), (1.8, 0, 1.45), 24), (2506, (.6, -6.1, .4), (1.8, 0, 1.4), 24), (2560, (.7, -7.6, .5), (1.8, 0, 1.4), 24),
              (2582, (5.9, -12.4, 4.6), (4.75, 0, 2.7), 22), (2593, (5.7, -12.3, 4.2), (4.6, 0, 2.6), 22), (2622, (4.4, -11.2, 1.3), (3.6, 0, 2.2), 22), (2644, (1.2, -8.2, 1.1), (1.5, 0, 1.55), 23), (2669, (.4, -4.6, .95), (.35, .3, 1.45), 25), (2761, (.37, -4.2, .95), (.33, .3, 1.45), 25)]
    curva = lambda f, i, k=None: va(f, *[(q[0], q[i] if k is None else q[i][k]) for q in claves])
    keys = [(f, *[Vector([curva(f, i, k) for k in range(3)]) for i in (1, 2)], curva(f, 3)) for f in range(2171, 2761)]
    camera(13, tiembla(tiembla(tiembla(keys, lejos, .005, .014), pisadas, .008, .014), (2363, 2370, 2377, 2569, 2576, 2583, 2591, 2598, 2625), .008, .018), "LINEAR")

    for x, w, f in ((.9, 620, 2264), (-.5, 620, 2269)):
        l = lamp(SH[13], "SPOT", (x + 1.4, -5, 5.4), (x, 0, .8), w, (.9, .97, 1), 1, 36).data
        for g, e in ((f - 1, w), (f + 6, 0)):
            l.energy = e
            l.keyframe_insert("energy", frame=g)
    for i, f in enumerate(lejos):
        for x in (-.9, .4, 1.5):
            burst(13, (x, .6, 3.6), f + 1, 5 + 3 * i, .03, 0, .1, f + int(10 * x), ("#2E4A50", "#6E7F74", "#C25A5E"), 40, sprites=("generic_2", "generic_4", "generic_5"))
        burst(13, (3.2, .4, -.9), f, 6 + 4 * i, .05, .05, .1, f, life=18, **POLVO)
    for g in pisadas:
        burst(13, c + Vector((-2, -1.2, .1)) + u * 4.4 * (2353 - g) / 72, g, 10, .07, .06, .1, g, life=18, **POLVO)
    burst(13, (3.6, .2, .8), 2364, 26, .05, .01, .1, 3, ("#DDE8E4", "#9FB8B4"), 22, (-.09, -.03, .01), sprites=("generic_2", "generic_4", "generic_5"))
    burst(13, (1.6, -2.1, -.9), 2558, 8, .03, .03, .1, 5, life=14, **POLVO)
    for i, (f, r, q) in enumerate(((2568, .8, 10), (2575, 1.4, 16), (2583, 3.6, 30), (2591, 4, 60), (2628, 2, 24), (2634, .6, 12))):
        o = grande if f in (2583, 2591) else pie + u * .4
        for k in range(8):
            a = math.tau * k / 8
            burst(13, o + Vector((r * math.cos(a), r * math.sin(a), .15)), f, max(2, q // 8), .05, .07, .1, 10 * f + k, bias=(.05 * math.cos(a), .05 * math.sin(a), .01), life=22, **POLVO)
    for i, f in enumerate((2716, 2721, 2726)):
        burst(13, (.95, -.73, .34), f, 10, .06, .05, .09, 4 + i, ("#0B4A55", "#C6C79A", "#157A86"), 26, (0, -.012, 0), sprites=("ichor_splash_0", "ichor_splash_1", "ichor_splash_3"))
    pelo = vis(it(13, "glow_lichen", size=.3, rel="block/glow_lichen"), (2717, 2760))
    move(pelo, [(f, dict(loc=(.89 - .5 * min(1, k / 14) + .1 * math.sin(k / 5), -.9, max(.02, .34 + .055 * k - .0021 * k * k)), rot=(-90 * min(1, k / 34), 24 * math.sin(k / 5), 0))) for k, f in enumerate(range(2717, 2761))])
