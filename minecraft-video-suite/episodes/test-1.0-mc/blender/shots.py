"""Planos de «Mundo al revés». Construir y revisar: python tools/mc_shots.py episodes/test-1.0-mc borrador"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools/blender"))
from mc_moves import *
import mc_sets

PLANOS = {1: (1, 84, 12), 3: (85, 127, 115), 4: (128, 170, 140), 5: (171, 223, 205), 6: (224, 319, 250), 8: (320, 362, 350), 9: (363, 412, 395),
          10: (413, 453, 432), 11: (454, 504, 480), 12: (505, 569, 555), 13: (570, 613, 600), 14: (614, 702, 678), 15: (703, 748, 730),
          16: (749, 796, 775), 17: (797, 850, 848), 18: (851, 904, 902), 19: (905, 960, 940)}


def pradera():
    # 1 y 2, una sola toma: huevo en la nuca, se da la vuelta y al fondo el pollo disimula
    ch(1, "player").play(walk(1, 9, 12, (0, .62, 0), (0, .08, 0), pitch=0, head=(0, 0, 0), rz=0) + gesto("golpe_nuca", 12) + gesto("busca_culpable", 52) + [
        (71, dict(ar=(-6, 8, 0), al=(-6, -8, 0), loc=(0, 0, 0), rz=204, head=(0, 0, 36))), (74, dict(rz=256, head=(0, 0, 40), loc=(0, 0, .03), ll=(16, 0, 0), lr=(-16, 0, 0))),
        (77, dict(rz=316, head=(0, 0, 24), loc=(0, -.03, 0), ll=(0, 0, 0), lr=(0, 0, 0)))] + walk(80, 89, 12, (0, -.1, 0), (-.06, -1.1, 0), amp=30, rz=360, pitch=2, head=(0, 0, 0)),
        [(1, 12, 2), (12, 24, 6), (24, 90, 2)])
    lanza(1, "egg", 1, 12, (1.0, 4.7, 1.0), (.02, .34, 1.7), 1.6, (31, 17, 0))
    burst(1, (.02, .34, 1.8), 12, 30, .055, .075, .1, 3)
    ch(1, "chicken").play([(1, dict(loc=(1.1, 5, 0), rz=-10, pitch=10, wr=(-60, 60, 0))), (7, dict(pitch=0, wr=(0, 0, 0))), (18, {}), (24, dict(rz=60, pitch=20, head=(20, 0, 0)))]
                          + picotea((29, 37, 45, 55, 62, 73, 80)))
    zoom = []
    for f in range(1, 85):
        t = smooth(f, 26, 56)
        a, b, k = Vector((0, -4.45 - .008 * f, .8)), Vector((.52, -3.62 + .0015 * f, 1.75)), Vector((0, 0, 1.55)).lerp(Vector((.44, 3.1, 1.05)), t)
        u = max(0, min(1, (f - 68) / 16))
        u = u * u * (3 - 2 * u)
        zoom.append((f, a.lerp(b, t) + Vector((-.16, -.55, 0)) * u, k + Vector((-.2, 0, .1)) * u, 35 + 15 * t))
    camera(1, zoom, "LINEAR")

    # 3: apunta, con dolly zoom continuo
    c = ch(3, "chicken")
    c.play(gesto("gallina_apunta", 85), [(85, 128, 1)])
    c.hold(it(3, "egg", size=.3), "WingRB", (0, -.05, .05))
    b = Build("pasto")
    b.cross(.72, .2, 0, "short_grass", .8)
    b.done(SH[3])
    dolly(3, 5.4, 1.5, (14.5, 25), (.26, .36), (.7, .84), (.19, -.1))

    # 4: huevo en la cara y caída
    ch(4, "player").play([
        (128, dict(loc=(0, 0, 0), rz=100, al=(0, -5, 0), ar=(0, 5, 0), head=(0, 0, -40))), (134, dict(rz=12, head=(0, 0, 0))), (136, dict(rz=0))] + gesto("huevazo_cara", 137), [(128, 137, 1), (137, 149, 6), (149, 171, 2)])
    for a, b, src, dst, k in ((129, 137, (.35, -4.5, 1.5), (0, -.27, 1.68), 7), (141, 149, (.7, -4.5, 1.6), (.12, -.2, 1.35), 8), (147, 154, (-.6, -4.5, 1.7), (-.1, -.05, 1.2), 9)):
        lanza(4, "egg", a, b, src, dst, .12, (23, 31, 0), .3)
        burst(4, dst, b, 26 if k == 7 else 10, .05, .05, .085 if k == 7 else .06, k, bias=(0, -.015, 0))
    camera(4, [(128, (0, -4.6, 1.35), (0, 0, 1.42), 70)])

    # 5: el cerdo jinete
    g, h, pg = rider(5)
    h.play([(f, dict(k, rz=-90, head=(12, 0, 0))) for f, k in walk(171, 216, 12, (0, 0, 0), (0, 0, 0), amp=34, bob=0)] + [
        (220, dict(ll=(0, 0, 0), lr=(0, 0, 0), al=(0, -4, 0), ar=(0, 4, 0))), (223, {})])
    pg.play([(171, dict(loc=seat(-90), rz=-90, head=(-6, 0, 0)))] + [(171 + 6 * i, dict(head=(-10 if i % 2 else -2, 0, 0))) for i in range(1, 9)])
    move(g, [(171 + 3 * i, dict(loc=(3.1 - 2.55 * min(1, i * 3 / 46), 1.0, .05 * (i % 2) * (i < 15)))) for i in range(18)])
    set_cadence(g.animation_data.action, [(171, 224, 2)])
    ch(5, "player").play([(171, dict(loc=(-.9, -.5, -.62), rz=62, al=(35, -14, 0), ar=(35, 14, 0), head=(16, 0, -20), **SIT)), (188, {}), (195, dict(head=(-20, 0, 22))), (223, {})], [(171, 225, 6)])
    camera(5, [(171, (.1, -5.0, .5), (.1, 0, 1.4), 28), (223, (-.05, -5.0, .5), (-.05, 0, 1.4), 28)], "LINEAR")

    # 6 y 7, una sola toma: saludo, la pareja pasa de largo, él la sigue con la mirada y llega la oveja
    g, h, pg = rider(6)
    h.play([
        (224, dict(loc=(0, 0, 0), rz=-70, al=(-4, 0, 0), ar=(4, 0, 0), head=(20, 0, 0))), (228, {}), (233, dict(al=(-58, 0, 0), head=(8, 0, 0))), (236, dict(al=(-46, 0, 0))), (239, dict(al=(-62, 0, 0))),
        (242, dict(al=(-46, 0, 0))), (246, dict(al=(-6, 0, 0), head=(14, 0, 0), rz=-80))] + walk(248, 284, 12, (0, 0, 0), (0, 0, 0), amp=34, bob=0, rz=-90, head=(14, 0, 0)))
    pg.play([(224, dict(loc=seat(-70), rz=-70, head=(-6, 0, 0))), (238, {}), (241, dict(head=(-26, 0, 0))), (244, dict(head=(8, 0, 0))), (246, dict(loc=seat(-80), rz=-80, head=(4, 0, 0))), (248, dict(loc=seat(-90), rz=-90, head=(-6, 0, 0)))] + [
        (248 + 6 * i, dict(head=(-10 if i % 2 else -2, 0, 0))) for i in range(1, 7)])
    move(g, [(224, dict(loc=(.5, .25, 0))), (246, dict(loc=(.5, .25, 0)))] + [
        (248 + 3 * i, dict(loc=(.46 - .39 * i, .25 + .8 * min(1, i / 3), .05 * (i % 2)))) for i in range(13)])
    set_cadence(g.animation_data.action, [(224, 320, 2)])
    seen = dict(loc=(-.62, 0, 0), rz=270, head=(4, 0, 0), al=(0, -3, 0), ar=(0, 3, 0), ll=(0, 0, 0), lr=(0, 0, 0))
    vis(ch(6, "player").play(gesto("saludo_ignorado", 224, (-.72, -.25, 0)) + [
        (254, dict(al=(-110, 18, 0), head=(-6, 0, 46), rz=74)), (258, dict(al=(-45, 4, 0), rz=122, head=(-6, 0, 44), ll=(-18, 0, 0), lr=(14, 0, 0), loc=(-.7, -.19, .03))), (262, dict(al=(-14, -3, 0), rz=180, head=(-5, 0, 42), ll=(0, 0, 0), lr=(0, 0, 0), loc=(-.67, -.12, 0))),
        (266, dict(rz=228, head=(-3, 0, 32), ll=(14, 0, 0), lr=(-16, 0, 0), loc=(-.64, -.05, .03))), (270, dict(rz=264, head=(0, 0, 10), ll=(0, 0, 0), lr=(0, 0, 0), loc=(-.62, 0, 0))), (274, seen),
        (284, dict(head=(2, 0, 4))), (288, dict(head=(8, 0, 4))), (291, dict(head=(3, 0, 2))), (299, {})]), (224, 299))
    vis(ch(6, "player", "bald").play([(269, seen), (300, dict(head=(12, 0, 0), pitch=3)), (306, dict(head=(2, 0, 0), pitch=0)), (319, dict(head=(0, 0, 0)))], [(269, 300, 2), (300, 312, 6), (312, 320, 2)]), (300, 319))
    s = ch(6, "sheep")
    s.play([
        (224, dict(loc=(3, 0, .42), rz=-90, pitch=-34, head=(20, 0, 0)))] + gesto("oveja_esquila", 268))
    k = it(6, "shears", size=.5)
    k.scale.x *= -1
    s.hold(k, "Bone.009", (0, -.42, -.02), (0, 0, 90))
    vis(arc(cube(6, (-.72, -.2, 2.1), (-.32, .2, 2.5), "brown_wool"), 300, 319, (-.6, 0, 1.98), (.25, -.55, .25), .62, (5, 8, 4)), (300, 319))
    hair = ("brown_wool", "#4B2F1B")
    burst(6, (-.45, 0, 1.85), 288, 6, .03, .03, .05, 4, hair)
    burst(6, (-.45, 0, 1.95), 300, 16, .04, .05, .055, 5, hair)
    camera(6, [(224, (.05, -6.1, 1.45), (.05, 0, 1.5), 50), (280, (.12, -6.2, 1.35), (.12, 0, 1.4), 50)])

    # 8: se palpa la calva
    ch(8, "player", "bald").play(gesto("palpa_calva", 320), [(320, 363, 3)])
    s = ch(8, "sheep")
    a, b = Vector((.72, 3.7, 0)), Vector((1.35, 4.8, 0))
    s.play([(320 + 6 * i, dict(loc=a.lerp(b, i / 7) + Vector((0, 0, .05 * (i % 2))), rz=150, head=(4 * (i % 2), 0, 0))) for i in range(8)])
    cube(8, (-.27, .1, 1.0), (.27, .64, 1.54), "brown_wool").parent = s.root
    camera(8, [(320, (0, -5.5, 1.42), (0, 0, 1.45), 70), (362, (0, -5.25, 1.42), (0, 0, 1.47), 70)], "LINEAR")


def aldea():
    # 9: encuentra una aldea
    run = corre(363, 399, (.1, -9.9, 0), (.1, -6.7, 0), rz=180, pitch=5, head=(0, 0, 0))
    ch(9, "player", "bald").play(run + [
        (403, dict(loc=(.1, -6.35, 0), pitch=-9, ll=(-30, 0, 0), lr=(6, 0, 0), al=(-168, 50, 0), ar=(-168, -50, 0))),] + gesto("decepcion", 408, (.1, -6.3, 0)), [(363, 381, 3), (381, 413, 2)])
    for i, (x, y, r, v) in enumerate([(-3.2, 6.6, 40, None), (2.7, 10, -60, "armorer"), (.8, 17, 10, None), (-1.2, 24, 90, None)]):
        t = math.degrees(math.atan2(x - .1, y + 7))
        ch(9, "villager", v).play([(363, dict(loc=(x, y, 0), rz=r)), (384 + 4 * i, {}), (392 + 4 * i, dict(head=(0, 0, max(-60, min(60, -t - r))))), (412, {})])
    camera(9, [(363, (0, -12.5, 2.6), (0, 6, 2.8), 28), (412, (0, -12.5, 2.95), (0, 6, 3.0), 28)], "LINEAR")

    # 10: lo recibe la proa
    r, oars = boat(SH[10], "bote10")
    rowing(r, oars, ch(10, "villager"), (405, 421, 437, 453), 16, [(413, 454, 2)])
    move(r, [(413, dict(loc=(3.4, 4.4, 0), rot=(0, 0, 0))), (437, dict(loc=(.56, 4.4, 0), rot=(0, 0, 0))), (439, dict(loc=(.5, 4.4, 0))), (441, dict(loc=(.24, 4.4, 0))), (443, dict(loc=(.06, 4.4, 0), rot=(0, 0, 0))), (445, dict(loc=(-.02, 4.4, 0), rot=(0, -4, 0))),
             (447, dict(rot=(0, 2, 0))), (449, dict(loc=(-.1, 4.4, 0), rot=(0, 0, 0))), (453, dict(loc=(-.2, 4.4, 0)))])
    ch(10, "player", "bald").play([
        (413, dict(loc=(-.5, 4.4, 0), rz=90, al=(-60, -50, 0), ar=(-60, 50, 0), head=(-6, 0, 0))), (419, dict(al=(-70, -46, 0), ar=(-70, 46, 0))), (423, {})] + gesto("sube_al_bote", 425, (-.5, 4.4, 0)),
        [(413, 437, 2), (437, 440, 3), (440, 454, 1)])
    chips(10, (-.3, 4.0, .35), 437, ("oak_planks",), 9, .15, .03, .09, 6, 14)
    camera(10, [(413, (.16, -1.9, 1.25), (.16, 4.4, 1.2), 35)])

    # 11: reman en seco
    r, oars = boat(SH[11], "bote11")
    S = (454, 471, 488, 505)
    rowing(r, oars, ch(11, "villager"), S, 17, [(454, 505, 4)])
    x, mv, k = .7, [], [(454, dict(loc=(-.45, 0, -.42), rz=-90, al=(-20, 0, 0), ar=(-20, 0, 0), **SIT))]
    for f in S[:3]:
        mv += [(f, dict(loc=(x, 4.2, 0), rot=(0, 0, 0))), (f + 4, dict(loc=(x - .22, 4.2, .015), rot=(0, 2, 0))), (f + 9, dict(loc=(x - .4, 4.2, 0), rot=(0, 0, 0)))]
        x -= .4
        for y, c in ((3.2, 9), (5.2, 5)):
            chips(11, (x + 1.0, y, .15), f + 2, ("dirt_path_top", "dirt"), c, .14, .03, .09, f + c, 15, (.025, 0, 0))
        k += [(f + 1, dict(pitch=0)), (f + 5, dict(pitch=-7)), (f + 11, dict(pitch=0))]
    move(r, mv + [(504, dict(loc=(x, 4.2, 0), rot=(0, 0, 0)))], "BEZIER")
    p = ch(11, "player", "bald")
    p.root.parent = r
    p.play(k)
    v = ch(11, "villager", "armorer")
    v.cross_arms()
    v.play([(454, dict(loc=(1.15, 6.6, 0), rz=-20, head=(0, 0, 14))), (466, {}), (484, dict(head=(0, 0, -22))), (504, dict(head=(4, 0, -44)))])
    camera(11, [(454, (0, -1.6, .42), (0, 4.4, 1.12), 35)])


def neighbour(n, yaw, y=.02):
    p = ch(n, "player", "bald", loc=(-2, y, 0), rz=yaw)
    b = Build(f"lana{n}")
    for lo, hi in [((-.42, -.2, 0), (.42, .34, .55)), ((-.46, -.26, .5), (.46, .36, 1.05)), ((-.44, .1, 1.0), (.44, .4, 1.5)), ((-.47, -.22, 1.0), (-.2, .3, 1.38)), ((.2, -.22, 1.0), (.47, .3, 1.38))]:
        b.box(lo, hi, "brown_wool")
    o = b.done(SH[n])
    o.location, o.rotation_euler = (-2, y, 0), (0, 0, math.radians(yaw))
    h = Build(f"pelo{n}")
    for lo, hi in [((-.31, -.3, .16), (.31, .33, .62)), ((-.33, -.1, -.3), (-.2, .33, .2)), ((.2, -.1, -.3), (.33, .33, .2)), ((-.3, .2, -.4), (.3, .36, .2)), ((-.22, -.24, .6), (.2, .22, .82))]:
        h.box(lo, hi, "brown_wool")
    p.hold(h.done(SH[n]), "Head", (0, 0, -.42))
    w = Build(f"telarana{n}")
    w.quad([(-2.48, -.42, 1.95), (-1.75, -.42, 1.95), (-1.75, -.42, 2.68), (-2.48, -.42, 2.68)], "cobweb")
    w.quad([(-2.49, -.5, 0), (-2.49, .5, 0), (-2.49, .5, 1), (-2.49, -.5, 1)], "vine")
    w.quad([(-2.5, -.47, 0), (-1.5, -.47, 0), (-1.5, -.47, .9), (-2.5, -.47, .9)], "vine")
    if n == 18:
        w.quad([(-2.2, .0, 2.0), (-2.2, .5, 2.0), (-2.2, .5, 2.5), (-2.2, .0, 2.5)], "cobweb")
    w.done(SH[n])
    return p


def sala():
    c = coll("LUCES")
    warm, cool = (1, .82, .6), (.72, .84, 1)
    L = [lamp(c, "SPOT", (-2, -17, 7), (.1, -.6, 1.1), 16000, (1, .95, .84), spot=9),
         lamp(c, "AREA", (-2.2, -5, 3.2), (0, 0, 1.2), 330, warm, 2.4),
         lamp(c, "AREA", (0, -20, 10), (0, 0, 2), 3200, cool, 9)]
    L += [lamp(c, "POINT", (x, -.9, z + 2.1), (0, 0, 0), 60, (1, .68, .34)) for z in (-4, 0, 4, 8) for x in (-7, -3, 5)]
    for f, w in ((797, 330), (835, 35), (850, 35), (851, 330)):
        L[1].data.energy = w
        L[1].data.keyframe_insert("energy", frame=f)
    for l in L:
        only(l, (505, 960))

    # 12: entre cuatro paredes
    b = Build("celda")
    for x, y in [(0, 1), (-1, 1), (1, 1), (-1, -1), (1, -1)]:
        b.fill(x, x, y, y, 0, 1, "stone_bricks")
    b.fill(-6, 6, -6, 6, -1, -1, "spruce_planks")
    b.done(SH[12], loc=(-.5, -.5, 0))
    for x, f in ((-1, 540), (1, 550)):
        b = Build("muro")
        b.fill(0, 0, 0, 0, 0, 1, "stone_bricks")
        o = b.done(SH[12], origin=(.5, .5, 1))
        o.location = (x, 0, 1)
        vis(o, (f, 569))
    last = cube(12, (-.42, -1.62, .72), (.42, -.78, 1.56), "stone_bricks")
    vis(move(last, [(552, dict(loc=(0, -1.5, 1.14), scale=.84)), (554, dict(loc=(0, -1.3, 1.14), scale=.84)), (556, dict(loc=(0, -1.2, 1.2), scale=.84)), (557, dict(loc=(0, -1, 1.5), scale=1))]), (552, 569))
    r, oars = boat(SH[12], "bote12")
    r.location, r.rotation_euler = (0, -1.0, 0), (0, 0, math.radians(90))
    for o, s in zip(oars, (-1, 1)):
        o.rotation_euler = (-s * .25, 0, s * .9)
    for o in r.children:
        vis(o, (505, 521))
    chips(12, (0, -1.0, .4), 522, ("oak_planks",), 44, .5, .05, .15, 12, 18, facing=(0, 0, 0))
    ch(12, "player", "bald").play([
        (505, dict(loc=(0, -.75, -.42), rz=0, al=(-16, 0, 0), ar=(-16, 0, 0), head=(-20, 0, 0), **SIT)), (520, {}), (524, dict(loc=(0, -.35, .35), ll=(-20, 0, 0), lr=(-20, 0, 0), al=(-40, -25, 0), ar=(-40, 25, 0))),] + gesto("mira_paredes", 529, (0, .02, 0)), [(505, 520, 3), (520, 529, 1), (529, 570, 3)])
    ch(12, "villager").play([
        (505, dict(loc=(0, -2.75, 0), rz=180, al=(0, 0, 0), ar=(0, 0, 0))), (515, dict(ar=(-125, 0, 0))), (519, dict(ar=(-140, 0, 0))), (522, dict(ar=(-60, 0, 0), pitch=12)), (528, dict(ar=(0, 0, 0), pitch=0)),
        (535, dict(loc=(-.6, -2.4, 0), rz=170, ar=(-110, 0, 0))), (540, dict(ar=(-80, 0, 0), pitch=10)), (544, dict(ar=(-20, 0, 0), pitch=0)), (548, dict(loc=(.6, -2.4, 0), rz=190, al=(-110, 0, 0))), (550, dict(al=(-80, 0, 0), pitch=10)),
        (553, dict(loc=(0, -2.5, 0), rz=180, al=(-84, 0, 0), ar=(-84, 0, 0), pitch=0)), (557, dict(loc=(0, -2.3, 0), al=(-96, 0, 0), ar=(-96, 0, 0), pitch=9)), (563, dict(al=(0, 0, 0), ar=(0, 0, 0), pitch=0, loc=(0, -2.45, 0))), (569, {})])
    lamp(SH[12], "SPOT", (1.5, 3.5, 7), (0, 0, 1.5), 700, (.8, .9, 1), spot=40)
    lamp(SH[12], "SPOT", (-2.5, -3, 8), (0, -.4, 1), 1500, (1, .95, .84), spot=48)
    camera(12, [(505, (0, -.75, 8.2), (0, -.73, 0), 50)])

    only(table(bpy.context.scene.collection), (570, 628), (641, 660), (671, 690), (699, 960))
    HOME = dict(loc=(.84, -1.85, 0), rz=164)
    ME = dict(loc=(0, .02, 0), rz=0)
    FRONT = ((.24, -6.3, 1.5), (.24, 0, 1.15), 50)
    dirt = lambda n: cube(n, (-.15, -.15, -.15), (.15, .15, .15), "dirt")

    # 13: la oferta
    p = ch(13, "player", "bald")
    p.play(gesto("ofrece", 570, ME["loc"]), [(570, 614, 3)])
    p.hold(dirt(13), "Arm:Right:Lower", (0, -.1, -.16), (78, 0, 0))
    ch(13, "villager").play([(570, dict(HOME))] + gesto("aldeano_evalua", 582))
    camera(13, [(570, *FRONT)])

    # 14: rompe y pone tres veces, con las grietas del juego
    p = ch(14, "player", "bald")
    p.play([
        (614, dict(ME, ar=(-84, 0, 0), pitch=3, head=(0, 0, -6))), (628, {}), (631, dict(ar=(-18, 0, 0), pitch=-5, head=(24, 0, 0))), (640, {}), (643, dict(pitch=0, head=(0, 0, 0))), (646, dict(ar=(-82, 0, 0), head=(4, 0, -8))), (660, {}),
        (663, dict(ar=(-18, 0, 0), pitch=-5, head=(24, 0, 0))), (671, {}), (674, dict(ar=(-82, 0, 0), pitch=0, head=(22, 0, -16))), (690, {}), (692, dict(ar=(-18, 0, 0), pitch=-5, head=(20, 0, 0))), (702, {})],
        [(614, 644, 3), (644, 662, 6), (662, 674, 3), (674, 686, 6), (686, 703, 2)])
    for nm, a, b in (("dirt", 614, 629), ("stick", 646, 661), ("egg", 674, 691)):
        o = dirt(14) if nm == "dirt" else it(14, nm, size=.36)
        p.hold(o, "Arm:Right:Lower", (0, -.08, -.15), (82, 0, 0))
        vis(o, (a, b))
    dig = ((617, 621, 625, 629), (653, 657, 661), (683, 687, 691))
    ch(14, "villager").play([(613, dict(HOME, al=(0, 0, 0)))] + mine(*dig[0]) + [(633, dict(al=(0, 0, 0), pitch=0, head=(0, 0, 0)))] + put(641, 5) + [(648, dict(pitch=8, head=(14, 0, 0)))] + mine(*dig[1]) + put(671, 4) + [
        (677, dict(pitch=12, head=(18, 0, 0))), (680, {})] + mine(*dig[2]) + put(699, 4)[:2] + [(702, dict(al=(-20, 0, 0)))])
    for hits in dig:
        rompe(14, hits)
    camera(14, [(614, *FRONT)])

    # 15: diamante
    p = ch(15, "player", "bald")
    p.play([(703, dict(ME, ar=(-50, 0, 0), head=(14, 0, -10))), (710, {}), (715, dict(ar=(-114, -6, 0), head=(2, 0, -14))), (719, dict(ar=(-108, -6, 0))), (732, dict(head=(4, 14, -20))), (748, dict(head=(6, 18, -24)))])
    d = it(15, "diamond", size=.4)
    p.hold(d, "Arm:Right:Lower", (0, -.04, -.2), (108, 0, 0))
    vis(d, (710, 748))
    ch(15, "villager").play([(703, dict(loc=(.84, -1.6, 0), rz=210))] + gesto("aldeano_celebra", 714, (.84, -1.6, 0)), [(703, 749, 1)])
    camera(15, [(703, (.2, -6.3, 1.75), (.2, 0, 1.62), 70)])

    # 16: esmeralda y palmadas
    p = ch(16, "player", "bald")
    p.play([(749, dict(ME, ar=(0, 0, 0), head=(16, 0, 0)))] + gesto("recibe_y_mira", 755) + gesto("recibe_palmada", 777))
    vis(move(it(16, "emerald", size=.38), [(749, dict(loc=(-.3, -.95, 1.2))), (762, dict(loc=(-.3, -.95, 1.24))), (766, dict(loc=(-.33, -.72, 1.6)))]), (749, 766))
    e = it(16, "emerald", size=.38)
    p.hold(e, "Arm:Right:Lower", (0, 0, -.18), (150, 0, 0))
    vis(e, (767, 796))
    PAT = dict(loc=(.88, -.62, 0), rz=-122)
    ch(16, "villager").play([
        (749, dict(loc=(.84, -1.5, 0), rz=-160, al=(-60, 0, 0))), (753, dict(al=(-50, 0, 0), pitch=6)), (758, dict(al=(0, 0, 0), pitch=0))] + gesto("palmada", 764))
    PULL = ((.24, -6.8, 1.5), (.24, 0, 1.25), 50)
    camera(16, [(749, (.24, -6.3, 1.5), (.24, 0, 1.2), 50), (796, *PULL)])

    # 17: la sala
    p = ch(17, "player", "bald")
    p.play([(797, dict(ME, ar=(-160, 2, 0), head=(-6, 0, 0))), (827, {}), (833, dict(ar=(-125, 0, 0), head=(6, 0, 0))), (850, {})], [(797, 851, 6)])
    p.hold(it(17, "emerald", size=.38), "Arm:Right:Lower", (0, 0, -.18), (150, 0, 0))
    ch(17, "villager").play([(797, dict(PAT, al=(-152, 16, 0), pitch=6)), (803, dict(al=(-20, 0, 0), pitch=0)), (810, dict(loc=(.9, -1.3, .04), rz=-160)), (817, dict(loc=(.84, -1.85, 0), rz=-196, al=(0, 0, 0))), (850, {})])
    src = []
    for i in range(6):
        g = bpy.data.collections.new(f"celda_{i}")
        a, w, t0 = Char("player", f"g{i}.p", g, "bald"), Char("villager", f"g{i}.v", g, ("armorer", None, None)[i % 3]), 790 - i * 4
        ak, wk, tk = [(760, dict(ME))], [(760, dict(HOME))], [(760, dict(scale=1))]
        for f in range(t0, t0 + 96, 24):
            wk += hit(f, 4) + [(f + 5, dict(al=(0, 0, 0), pitch=0))] + put(f + 12, 4)
            ak += [(f - 1, dict(ar=(-80, 0, 0), head=(0, 0, -6))), (f + 2, dict(ar=(-10, 0, 0), head=(20, 0, 0))), (f + 14, {}), (f + 18, dict(ar=(-80, 0, 0), head=(0, 0, -6)))]
            tk += [(f, dict(scale=0)), (f + 12, dict(scale=1))]
        a.play(ak)
        w.play(wk)
        move(table(g), tk, "CONSTANT")
        src.append(g)
    for i, (x, z) in enumerate(mc_sets.CELLS):
        if (x, z) in ((0, 0), (-2, 0)):
            continue
        e = bpy.data.objects.new(f"celda_{x}_{z}", None)
        e.instance_type, e.instance_collection = "COLLECTION", src[(i * 5 + z // 4) % 6]
        e.location = (x, 0, z)
        SH[17].objects.link(e)
    neighbour(17, 0)
    camera(17, [(797, *PULL), (842, (.2, -17.3, 2.6), (0, 0, 3.0), 28), (850, (.2, -17.6, 2.6), (0, 0, 3.0), 28)])

    # 18: el vecino
    neighbour(18, 40, .12).play([(851, dict(loc=(-2, .12, 0), rz=40, head=(12, 0, -28))), (889, {}), (901, dict(head=(4, 0, 46))), (904, {})], [(851, 905, 4)])
    ch(18, "player", "bald").play([(851, dict(loc=(0, -.34, 0), rz=-90, head=(0, 0, 6))), (904, {})])
    lamp(SH[18], "AREA", (-.9, -1.9, 2.3), (-2, 0, 1.5), 200, warm, .8)
    lamp(SH[18], "AREA", (-.62, .05, 2.75), (-2, .12, 1.6), 22, warm, .5)
    camera(18, [(851, (1.95, .08, 1.86), (-2, .1, 1.5), 45), (904, (1.95, .08, 1.86), (-2, .1, 1.5), 48)], "LINEAR").data.clip_start = 1.52

    # 19: el huevo vuelve; el vecino lo ve primero, la cámara se cierra y corta antes del golpe del cuadro 1
    neighbour(19, 0).play([(905, dict(loc=(-2, .02, 0), rz=0, head=(4, 0, 58))), (911, {}), (917, dict(head=(-34, 0, 40))), (960, {})], [(905, 961, 3)])
    p = ch(19, "player", "bald")
    p.play([
        (905, dict(ME, ar=(-14, 0, 0), head=(4, 0, -58))), (911, {}), (917, dict(head=(4, 0, 0))), (923, dict(ar=(-84, 0, 0))), (926, dict(ar=(-78, 0, 0)))] + gesto("mira_arriba", 941), [(905, 947, 3), (947, 961, 6)])
    p.hold(dirt(19), "Arm:Right:Lower", (0, -.1, -.16), (78, 0, 0))
    fall = []
    for f in range(934, 961):
        a = f - 934
        z = 3.02 - .0052 * a * a if a <= 10 else 2.5 - .025 * (a - 10)
        turn = a if a <= 10 else 10 + (a - 10) * .3
        fall.append((f, dict(loc=(.02, -.12, z), rot=(0, 35 + 14 * turn, 0))))
    vis(move(it(19, "egg", size=.48), fall), (934, 960))
    zoom = []
    for f in range(905, 961):
        t = smooth(f, 919, 937)
        d, high = 8.2 - 3.0 * t - .012 * max(0, f - 937), 5.47 + (1.95 - 5.47) * t
        x = -1 + 1.02 * t
        zoom.append((f, (x, -d, 1.5 + .4 * t), (x, 0, 1.3 + .62 * t), (8.2 - 3.0 * t) * 36 / high))
    camera(19, zoom, "LINEAR")


begin(PLANOS, exterior=(1, 504), lugares=((mc_sets.meadow, "PRADERA", (1, 362)), (mc_sets.village, "ALDEA", (363, 504)), (mc_sets.hall, "SALA", (570, 960))))
pradera()
aldea()
sala()
finish(__file__)
