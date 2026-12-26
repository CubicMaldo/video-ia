"""La despedida en el portal y la casa."""
from comun import *


def c16():
    """16 y 17 en una toma: Steve le explica que no puede venir, lo acaricia, se despide desde el umbral y cruza primero. Frijol se queda solo, se sienta, mira a cámara y salta detrás."""
    e = PRADO.pon(16, (-82, 108, 0), mira((-72, 0), (-84, 0)), claro=[(0, 0, 3), (-2, -2, 3), (-3.6, -3, 2.4), (2.6, .6, 1.6)])
    p, b, z = steve(16), blub(16, "tamed_blub"), e.alto(.1, .4)
    S, U, Q = (.12, .45), (.1, 1.68), (-1.05, .35, z)
    de = lambda rz=-82, **k: dict(FIRME, loc=(*S, z), rz=rz, pitch=0, **k)
    baja = lambda g, **k: dict(cuclillas(*S, z, -84, g), **k)
    actua(p, [(2761, de(al=(0, -5, 0), ar=(0, 5, 0), head=(16, 0, 8))), (2766, dict(ar=(14, 8, 0), pitch=-2)), (2772, dict(ar=(-104, -6, 0), pitch=6, al=(8, -10, 0))), (2776, dict(ar=(-92, -6, 0), pitch=3, lado=4))] + [(2780 + 4 * i, dict(ar=(-92, (-30, 18)[i % 2] * (1 - .15 * i), 0), head=(16, (7, -3)[i % 2], 8 + (12, -12)[i % 2]), pitch=(4, 2)[i % 2])) for i in range(4)] + [(2796, dict(ar=(-40, 10, 0), head=(16, 0, 8), pitch=0, lado=0)),
                  (2802, dict(ar=(-20, 98, 0), rz=-64, lado=9, pitch=-4, head=(-4, 0, -48))), (2805, dict(ar=(-24, 84, 0), pitch=-1))] + [(2808, dict(ar=(-16, 98, 0), pitch=-4, head=(-2, 0, -48))), (2812, dict(ar=(-20, 88, 0), pitch=-2, head=(6, 0, -20))), (2818, dict(ar=(0, 14, 0), al=(-72, 36, 0), rz=-80, pitch=-3, lado=-4, head=(16, -9, 8))), (2821, dict(al=(-50, 26, 0))), (2824, dict(al=(-66, 36, 0), head=(20, -11, 8))), (2827, {}),
                  (2832, dict(al=(4, -8, 0), pitch=5, lado=0, head=(22, 0, 8))), (2839, baja(22, ar=(-34, 4, 0), al=(-14, -10, 0), head=(4, 0, 14))), (2843, dict(baja(20), ar=(-96, 0, 0)))] + [(2847 + 5 * i, dict(baja((21, 18)[i % 2]), ar=((-76, -84)[i % 2], (-10, 10)[i % 2], 0), head=((6, 2)[i % 2], (0, 5)[i % 2], 14))) for i in range(4)]
                 + [(2867, dict(baja(16), ar=(-70, 0, 0), head=(6, 0, 14))), (2873, de(rz=-90, ar=(-10, 7, 0), al=(0, -7, 0), head=(20, 0, 2))), (2876, dict(rz=-122, head=(10, 0, 34)))]
                 + walk(2878, 2886, 16, (*S, z), (.1, .98, z), amp=20, rz=-176, pitch=4, head=(6, 0, 0)) + [(2888, dict(FIRME, loc=(.1, 1, z), pitch=15, al=(34, -12, 0), ar=(34, 12, 0), head=(-4, 0, 0))), (2890, dict(loc=(.1, 1.1, z + .62), pitch=3, ll=(-20, 0, 0), lr=(12, 0, 0), al=(-70, -26, 0), ar=(-70, 26, 0), head=(6, 0, 0))), (2892, dict(loc=(.1, 1.34, z + 1.14), ll=(-44, 0, 0), lr=(4, 0, 0))), (2895, dict(FIRME, loc=(*U, z + 1), pitch=5, al=(-6, -10, 0), ar=(-6, 10, 0))),
                  (2902, dict(rz=-84, pitch=0, head=(14, 0, 40))), (2907, dict(rz=-74, head=(18, 0, 30), al=(6, -12, 0), ar=(8, 16, 0)))] + [(2911 + 3 * i, dict(al=(-8, (-122, -156)[i % 2], 0), ar=(4, (30, 24)[i % 2], 0), lado=(-10, -7)[i % 2], pitch=(-3, 0)[i % 2], head=(16, (12, 5)[i % 2], 30))) for i in range(4)] + [(2925, dict(al=(0, -14, 0), ar=(0, 12, 0), lado=0, pitch=4, head=(24, -9, 28))), (2929, dict(rz=-130, pitch=2, head=(22, 0, 58))), (2932, dict(rz=-178, head=(12, 0, 8), ll=(-26, 0, 0), lr=(20, 0, 0), loc=(U[0], 1.8, z + 1))), (2938, dict(FIRME, loc=(U[0], 2.7, z + 1)))], ritmo(16, (2878, 2896), (2909, 2940)), exacto=[(2847, 2863)])
    vis(p, (2761, 2937))
    for f, c in ((2816, "aburrido"), (2828, "triste"), (2848, "feliz"), (2866, "triste"), (2910, "feliz"), (2923, "triste")):
        face(p, f, c)
    sentado = dict(body=(-3, 0, 0), s_head=(1.08, 1.08, .86), front_left_leg=(8, 0, 0), front_right_leg=(8, 0, 0), back_left_leg=(-20, 0, 0), back_right_leg=(-20, 0, 0))
    orejas = lambda g: dict(left_ear=(0, g, 0), right_ear=(0, -g, 0))
    ladea = lambda g, **k: dict(k, roll=g, loc=Vector(Q) + Vector((0, 0, .31 * abs(math.sin(math.radians(g))))))
    b.play(mezcla([(2761, dict(loc=(-1.75, .7, z), rz=60, tapa=(0, 0, 0), roll=0, pitch=0))], brinco(2761, 2773, (-1.75, .7, z), Q, .26), [(2778, ladea(0, rz=60)), (2785, ladea(14)), (2796, {}), (2801, ladea(0, rz=60)), (2807, dict(rz=140)), (2812, {}), (2817, dict(rz=60, tapa=(0, 0, 0))), (2821, dict(tapa=(-34, 0, 0))), (2828, dict(tapa=(-30, 0, 0))), (2832, dict(tapa=(0, 0, 0)))],
                  [(2842, dict(pitch=0, s_head=(1, 1, 1)))] + [(2847 + 5 * i, dict(s_head=((1.05, 1.05, .9), (1, 1, 1))[i % 2])) for i in range(4)], clip("blub", "flapping", 2854, 2866, 1.7),
                  [(2876, dict(rz=60)), (2888, dict(rz=138)), (2910, ladea(0)), (2915, ladea(10)), (2922, {}), (2926, ladea(0)), (2934, dict(rz=138, **orejas(0))), (2941, dict(rz=165)), (2945, {}), (2951, dict(orejas(98), pitch=5)), (2954, dict(orejas(86), pitch=0, s_head=(1, 1, 1))), (2957, dict(sentado, **orejas(92))), (2959, {}), (2965, dict(rz=-46)),
                   (2969, {}), (2973, ladea(8)), (2980, dict(orejas(100))), (2983, ladea(0, rz=-46, **orejas(92))), (2989, dict(rz=-186, s_head=(1.08, 1.08, .86), **orejas(0)))],
                  brinco(2989, 3001, Q, (-.45, 2.75, z + 1), .8)), ritmo(16, (2761, 2773), (2986, 3001)))
    for o in b.meshes:
        vis(o, (2761, 3000))
    lamp(SH[16], "AREA", (-2.4, -4, 2.8), (-.4, .5, 1), 60, (1, .95, .95), 2)
    camera(16, [(2761, (-4.0, -3.5, 1.95), (.35, .75, 1.15), 34), (2870, (-3.9, -3.4, 1.9), (.35, .75, 1.12), 34), (2925, (-3.75, -3.3, 1.8), (.1, .85, 1.2), 34), (2965, (-3.4, -2.6, 1.5), (-.75, .65, .75), 35), (3030, (-3.3, -2.4, 1.5), (-.64, 1.0, 1.0), 34)])
    for q, f, dura in (((U[0], 1.92, z + 1.9), 2932, 20), ((-.62, 1.92, z + 1.4), 2996, 25)):
        burst(16, q, f, 34, .07, .03, .1, f, ("#FFFFFF", "#BEF6F8", "#F7C4F2"), dura, (0, -.02, 0))


def casa(n):
    """Cuarto del segundo piso de la casa de ep03, traído de una copia en memoria con texturas Bare Bones y sin las tres trampillas al pie de la cama; ese episodio no se toca."""
    with bpy.data.libraries.load(str(CASA)) as (a, b):
        b.objects = ["House_Hero"]
    o = b.objects[0]
    o.name = "casa_ep03"
    tinte = dict({k: GRASS for k in ("grass_block_top", "short_grass", "fern", "tall_grass_bottom", "tall_grass_top")}, oak_leaves=LEAF, vine=LEAF, birch_leaves=(128, 167, 85), spruce_leaves=(97, 153, 97))
    for m in {m for m in o.data.materials if m}:
        k = m.name.split(".")[0]
        if (Path(L.TX) / f"block/{k}.png").exists():
            for t in m.node_tree.nodes:
                if t.type == "TEX_IMAGE":
                    t.image = M.textura("minecraft:block/" + k, tinte.get(k))
        S.con_niebla(m.node_tree, next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED"))
    SH[n].objects.link(o)
    bm = bmesh.new()
    bm.from_mesh(o.data)
    pie = [c for c in bm.faces if o.data.materials[c.material_index].name.startswith("spruce_trapdoor") and -10.05 < (q := o.matrix_basis @ c.calc_center_median()).x < -9.8 and -12.05 < q.y < -8.95 and 5.95 < q.z < 7.05]
    assert len(pie) == 18, len(pie)
    bmesh.ops.delete(bm, geom=pie, context="FACES")
    bm.to_mesh(o.data)
    bm.free()
    return o


def c18():
    """Steve en el suelo, quieto dos tercios de segundo; no puede dormir: se voltea a un lado, al otro, y se rinde boca arriba. El Blub ronca."""
    casa(18)
    p, b = steve(18, "aburrido"), blub(18, "tamed_blub")
    lado = lambda g: dict(loc=(-7.75, -10.5, 6.05 + .15 * math.cos(math.radians(g)) + .42 * abs(math.sin(math.radians(g)))))
    quieto = dict(al=(0, -4, 0), ar=(0, 4, 0), ll=(0, 0, 0), lr=(0, 0, 0), head=(0, 0, 0))
    p.play([(3031, dict(lado(0), rz=90, pitch=-90, **quieto)), (3051, {}), (3059, dict(lado(64), ar=(-50, 0, 0), al=(-24, -6, 0), ll=(-26, 0, 0), lr=(6, 0, 0), head=(10, 0, 0))), (3073, {}), (3081, dict(lado(-64), al=(-50, 0, 0), ar=(-24, 6, 0), lr=(-26, 0, 0), ll=(6, 0, 0))), (3095, {}),
            (3103, dict(lado(0), **quieto)), (3109, dict(al=(0, -26, 0), ar=(0, 26, 0))), (3135, {})], [(3031, 3136, 2)])
    for f, g in ((3031, 0), (3051, 0), (3059, 64), (3073, 64), (3081, -64), (3095, -64), (3103, 0), (3109, 0), (3135, 0)):
        p.root.rotation_euler.y = math.radians(g)
        p.root.keyframe_insert("rotation_euler", index=1, frame=f)
    for f, c in ((3031, "aburrido"), (3059, "parpadeo"), (3073, "triste"), (3081, "parpadeo"), (3097, "aburrido"), (3117, "parpadeo"), (3120, "aburrido")):
        face(p, f, c)
    ronca = lambda f: (1 - math.cos(2 * math.pi * (f - 3031) / 40)) / 2
    b.play([(f, dict(loc=(-10.45, -10.5, 6.93 + .05 * ronca(f)), rz=90, pitch=-90, talla=1 + .07 * ronca(f), tapa=(-7 * ronca(f), 0, 0))) for f in range(3031, 3136, 2)], [(3031, 3136, 2)])
    lamp(SH[18], "POINT", (-9.6, -9.0, 8.0), (-9.6, -10.5, 6), 110, (1, .7, .42))
    lamp(SH[18], "AREA", (-8, -12.6, 9), (-9.6, -10.5, 6.2), 150, (.5, .68, 1), 2)
    c = camera(18, [(3031, (-6.35, -12.35, 8.75), (-9.7, -10.3, 6.5), 18.9), (3135, (-6.35, -12.35, 8.75), (-9.7, -10.3, 6.5), 18.9)])
    c.data.shift_x, c.data.shift_y = .053, .08
