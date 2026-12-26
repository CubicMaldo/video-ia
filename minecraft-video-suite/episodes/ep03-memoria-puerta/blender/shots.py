"""Planos de «¿A qué iba yo?». Construir y revisar: python tools/mc_shots.py episodes/ep03-memoria-puerta construir | lamina | borrador"""
import hashlib, sys
from pathlib import Path
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools/blender"))
from mc_moves import *
from mc_faces import face
import mc_sets

HAZE.update(start=40, end=300, most=.6)
L.SKY = [(0, (1.1, 2.2, 3.0)), (.05, (.5, 1.65, 2.75)), (.1, (.1, 1.05, 2.3)), (.18, (0, .6, 1.75)), (.3, (0, .42, 1.25)), (.55, (0, .3, .92))]
PLANOS = {1: (1, 36, 7), 2: (37, 168, 69), 3: (169, 228, 189), 4: (229, 276, 270)}
ANCHO_DENTRO, ANCHO_FUERA = 2.75, 3.5
CAE = dict(al=(0, -5, 0), ar=(0, 5, 0))
QUIETO = dict(ll=(0, 0, 0), lr=(0, 0, 0))


HOJA = (0x80, 0xA7, 0x55)
TINTE = dict({n: GRASS for n in ("grass_block_top", "short_grass", "fern", "tall_grass_bottom", "tall_grass_top")},
             oak_leaves=LEAF, vine=LEAF, birch_leaves=HOJA, spruce_leaves=(0x61, 0x99, 0x61), water_still=(0x3F, 0x76, 0xE4), water_flow=(0x3F, 0x76, 0xE4))


def barebones(m):
    """Cambia la textura vanilla de un material del mundo por la de Bare Bones, teñida como en el juego.
    Camas, cofres, carteles y cojines siguen en vanilla: el paquete no los trae por bloque y no salen en cámara."""
    n = m.name.split(".")[0]
    f = Path(f"{L.TX}block/{'chain' if n == 'iron_chain' else n}.png")
    if not f.exists():
        return
    im = bpy.data.images.get("bb_" + n)
    if not im:
        a = pixels(str(f))
        a = a[:a.shape[1]]
        if n == "grass_block_side":
            a = over(a, tint(pixels(f"{L.TX}block/{n}_overlay.png"), GRASS))
        im = save_img("bb_" + n, tint(a, TINTE[n]) if n in TINTE else a)
    for t in m.node_tree.nodes:
        if t.type == "TEX_IMAGE":
            t.image = im


def bruma(m):
    """haze() de la librería, sin pintar los huecos transparentes de hojas y pasto."""
    nt = m.node_tree
    p = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    haze(nt, p)
    if p.inputs["Alpha"].links:
        mix = next(n for n in nt.nodes if n.type == "MIX_SHADER")
        k = nt.nodes.new("ShaderNodeMath")
        k.operation = "MULTIPLY"
        nt.links.new(mix.inputs[0].links[0].from_socket, k.inputs[0])
        nt.links.new(p.inputs["Alpha"].links[0].from_socket, k.inputs[1])
        nt.links.new(k.outputs[0], mix.inputs[0])


def puerta(casa, col):
    """Saca de la casa la puerta del cerco (el bloque central, de x=0 a x=1) en dos hojas con bisagra en su poste, como en el juego.
    Las cercas de los lados se quedan fijas en la casa. Devuelve {-1: hoja izquierda, 1: hoja derecha}, cerradas."""
    import bmesh
    roble = {i for i, m in enumerate(casa.data.materials) if m.name.startswith("dark_oak_planks")}
    bm = bmesh.new()
    bm.from_mesh(casa.data)
    uv = bm.loops.layers.uv.active
    caras = [f for f in bm.faces if f.material_index in roble and all(-.01 < v.co.x < 1.01 and -5.58 < v.co.y < -5.42 and .3 < v.co.z < 1.01 for v in f.verts)]
    hojas = {-1: [], 1: []}
    for f in caras:
        x = f.calc_center_median().x
        hojas[1 if x > .501 or (x > .499 and f.normal.x < 0) else -1].append([(v.vert.co.copy(), v[uv].uv.copy()) for v in f.loops])
    bmesh.ops.delete(bm, geom=caras, context="FACES")
    bm.to_mesh(casa.data)
    bm.free()
    out = {}
    for s, fs in hojas.items():
        eje = Vector((.5 + .4375 * s, -5.5, 0))
        me = bpy.data.meshes.new("puerta")
        me.from_pydata([c - eje for f in fs for c, _ in f], [], [tuple(range(i * 4, i * 4 + 4)) for i in range(len(fs))])
        for d, (_, t) in zip(me.uv_layers.new(name="UVMap").data, [q for f in fs for q in f]):
            d.uv = t
        me.materials.append(bpy.data.materials["dark_oak_planks"])
        o = out[s] = bpy.data.objects.new("set_puerta_" + ("der" if s > 0 else "izq"), me)
        o.location = eje
        col.objects.link(o)
    print("I| puerta: caras por hoja", {k: len(v) for k, v in hojas.items()})
    return out


def mundo(col):
    with bpy.data.libraries.load(str(AQUI / "house_world_optimized.blend")) as (a, b):
        b.objects = ["House_Hero", "Mountains_BG"]
    casa, lejos = b.objects
    casa.name, lejos.name = "set_casa", "montes"
    for o in (casa, lejos):
        col.objects.link(o)
    for m in {m for o in (casa, lejos) for m in o.data.materials}:
        barebones(m)
        bruma(m)
    bpy.context.view_layer.update()
    x, y = -4, 31
    z = max(p.z for ok, p, *_ in (o.ray_cast(Vector((x + .5, y + .5, 90)), Vector((0, 0, -1))) for o in (casa, lejos)) if ok)
    print("I| roble en", x, y, round(z, 2))
    b = Build("roble")
    mc_sets.tree(b, x, y, round(z), 5)
    b.done(col)
    return puerta(casa, col)


def texto(n, nombre, y, ancho, abajo, hacia_fuera):
    """Texto desenfocado de la escena, de `ancho` bloques; se lee desde dentro, o desde fuera si hacia_fuera."""
    im = bpy.data.images.load(str(AQUI / f"texturas/texto-{nombre}.png"))
    im.pack()
    im.name = f"{nombre}_{hashlib.md5(im.packed_file.data).hexdigest()[:8]}"
    w, h = im.size
    m = bpy.data.materials.get(im.name) or bpy.data.materials.new(im.name)
    m.use_nodes, m.surface_render_method = True, "BLENDED"
    nt = m.node_tree
    nt.nodes.clear()
    t, k, e, tr, mx, out = (nt.nodes.new("ShaderNode" + q) for q in ("TexImage", "Math", "Emission", "BsdfTransparent", "MixShader", "OutputMaterial"))
    t.image, k.operation = im, "MULTIPLY"
    k.inputs[1].default_value, e.inputs["Strength"].default_value = OPACO, BRILLO
    for a, b in ((t.outputs["Color"], e.inputs["Color"]), (t.outputs["Alpha"], k.inputs[0]), (k.outputs[0], mx.inputs[0]), (tr.outputs[0], mx.inputs[1]), (e.outputs[0], mx.inputs[2]), (mx.outputs[0], out.inputs[0])):
        nt.links.new(a, b)
    s = ancho / (w - 128) * w / 2
    alto = 2 * s * h / w
    me = bpy.data.meshes.new("texto")
    me.from_pydata([(-s, 0, 0), (s, 0, 0), (s, 0, alto), (-s, 0, alto)], [], [(0, 1, 2, 3)])
    for d, q in zip(me.uv_layers.new(name="UVMap").data, ((0, 0), (1, 0), (1, 1), (0, 1))):
        d.uv = q
    me.materials.append(m)
    o = bpy.data.objects.new(f"texto_{nombre}_{n}", me)
    o.location, o.rotation_euler = (.5, y, abajo), (0, 0, math.pi if hacia_fuera else 0)
    o.visible_shadow = False
    SH[n].objects.link(o)


OPACO, BRILLO, ABRE = .85, 1.7, 35


def toma(n, desde, hasta, sube, lente):
    """Avance lineal hasta el corte, siempre de frente a la casa o al camino."""
    a, b = SHOTS[n]
    lado = 1 if desde[1] < 0 else -1
    mira = lambda p: (p[0], p[1] + 10 * lado, p[2] + 10 * math.tan(math.radians(sube)))
    c = camera(n, [(a, desde, mira(desde), lente), (b, hasta, mira(hasta), lente)], "LINEAR")
    c.data.clip_end = 900


def giro(x, propio, y=0):
    """Brazo levantado x grados y girado sobre su propio eje, para enseñar el hacha de lado."""
    r = Matrix.Rotation(math.radians(y), 3, "Y") @ Matrix.Rotation(math.radians(x), 3, "X") @ Matrix.Rotation(math.radians(propio), 3, "Z")
    return tuple(math.degrees(v) for v in r.to_euler("XYZ"))


def nubes():
    """Dos nubes planas de bloques a la vista por el arco, en lugar de las de la librería."""
    viejas = bpy.data.objects["nubes"]
    m = viejas.data.materials[0].copy()
    m.name = "nubes_ep03"
    next(n for n in m.node_tree.nodes if n.type == "MIX_SHADER").inputs[0].default_value = .9
    e = next(n for n in m.node_tree.nodes if n.type == "EMISSION")
    e.inputs["Color"].default_value, e.inputs["Strength"].default_value = (.8, .93, 1, 1), 2.4
    bpy.data.objects.remove(viejas)
    for n in (1, 3):
        b = Build("nubes_ep03")
        for x, y, w, d in ((-30, 180, 30, 14), (-22, 170, 14, 10), (8, 215, 34, 14), (18, 205, 14, 10)):
            b.box((x, y, 34 if x < 0 else 62), (x + w, y + d, 37 if x < 0 else 65), "#FFFFFF")
        o = b.done(SH[n])
        o.data.materials[0] = m
        o.visible_shadow = False


def luces():
    """Sol de frente a la fachada en las tomas de fuera y de lado sobre la colina en las de dentro; salón cálido."""
    sol = bpy.data.objects["SUN"]
    for n, desde in ((1, (.8, -.1, .6)), (2, (.42, .62, .62)), (3, (.8, -.1, .6)), (4, (.42, .62, .62))):
        sol.rotation_euler = Vector(desde).to_track_quat("Z", "Y").to_euler()
        sol.keyframe_insert("rotation_euler", frame=SHOTS[n][0])
    for c in sol.animation_data.action.fcurves:
        for k in c.keyframe_points:
            k.interpolation = "CONSTANT"
    for n in (2, 4):
        for x in (-2.4, 3.4):
            lamp(SH[n], "POINT", (x, -9.5, 2.2), (x, -9.5, 0), 150, (1, .78, .5))
        lamp(SH[n], "AREA", (.5, -3.3, 2.9), (0, -.2, 1.5), 170, (1, .74, .42), 1.4)
    for n in (1, 3):
        lamp(SH[n], "AREA", (.9, -9, 2.5), (.4, -5.3, 1.2), 70 if n == 3 else 34, (1, .84, .64), 1)
        lamp(SH[n], "AREA", (.5, -13.8, 3.2), (.5, -7, .6), 90, (1, .86, .68), 3)
        lamp(SH[n], "POINT", (.5, -6.1, 2.8), (.5, -6, 0), 60, (1, .74, .42))


def steve(n):
    """Steve con el hacha en la derecha: mango hacia delante y filo hacia abajo con el brazo caído."""
    p = ch(n, "player")
    h = it(n, "iron_axe", size=.8)
    a = math.radians(25)
    mango, filo = Vector((0, -math.cos(a), -math.sin(a))), Vector((0, math.sin(a), -math.cos(a)))
    en = lambda u, v: Matrix((u, v, u.cross(v))).transposed()
    r = Matrix.Rotation(math.radians(-ABRE), 3, "Z") @ en(mango, filo) @ en(Vector((1, 0, 1)).normalized(), Vector((-1, 0, 1)).normalized()).transposed()
    agarre = Vector((0, 0, -.06)) - r @ Vector((-.27, 0, -.27)) * .8
    p.hold(h, "Arm:Right:Lower", agarre, [math.degrees(v) for v in r.to_euler("XYZ")])
    return p


def piso(loc):
    """Alto del suelo bajo los dos pies: el camino es 1/16 más bajo que el pasto."""
    casa = bpy.data.objects["set_casa"]
    return max(casa.ray_cast(Vector((loc[0] + d, loc[1] + e, 1.2)), Vector((0, 0, -1)))[1].z for d in (-.2, .2) for e in (-.2, .2)) + .01


def actua(p, keys, cad):
    """play() con los pies en el suelo real: la z de cada pose se suma a la del bloque que pisa. Un hueco de uno o dos pasos no lo hunde."""
    z = {f: piso(k["loc"]) for f, k in keys if "loc" in k}
    fs = sorted(z)
    lleno = {f: max(z[f], min(max(z[g] for g in fs[max(0, i - 2):i + 1]), max(z[g] for g in fs[i:i + 3]))) for i, f in enumerate(fs)}
    p.play([(f, dict(k, loc=Vector(k["loc"]) + Vector((0, 0, lleno[f]))) if "loc" in k else k) for f, k in keys], cad)


def ruta(keys, x):
    """Cambia la x de una caminata: x(t) con t de 0 a 1."""
    a, b = keys[0][0], keys[-1][0]
    for f, k in keys:
        k["loc"].x = x((f - a) / (b - a))
    return keys


def c01(hojas):
    p = steve(1)
    corre = ruta(walk(1, 37, 12, (0, -8.5, 0), (0, -4.3, 0), amp=36, bob=.07, rz=186, pitch=8, head=(-6, 0, 0)), lambda t: 1.12 - .62 * smooth(t, 0, .55))
    for i, (f, k) in enumerate(corre):
        if f < 19:
            k["ar"] = giro(-168 + 8 * (i % 2), 90 + ABRE, 3)
        elif f < 33:
            k.update(rz=180, ar=(-88, 0, 0), al=(-88, 0, 0))
        else:
            k["rz"] = 180
    actua(p, corre, [(1, 37, 2)])
    face(p, 1, "neutral")
    for lado, o in hojas.items():
        move(o, [(1, dict(rot=(0, 0, 0)))] + [(19 + i, dict(rot=(0, 0, -lado * a))) for i, a in enumerate((0, 40, 80, 106, 118, 113, 103, 96, 93, 97, 102, 98, 94, 91, 89, 88, 89, 90))])
    toma(1, (.5, -13.4, .95), (.5, -13.0, .95), 3, 35)


def c02():
    texto(2, "completo", -6.75, ANCHO_DENTRO, .93, False)
    p, A = steve(2), dict(loc=(.02, -.2, 0))
    entra = [k for k in ruta(walk(29, 53, 12, (0, -4.3, 0), (0, -.35, 0), amp=40, bob=.06, rz=192, pitch=6, head=(-4, 0, 0)), lambda t: .5 - .48 * smooth(t, .2, 1)) if k[0] >= 35]
    actua(p, entra + [
        (55, dict(A, **CAE, rz=180, pitch=-4, head=(-2, 0, 0), ll=(-10, 0, 0), lr=(8, 0, 0))), (57, dict(pitch=0, head=(2, 0, 0), **QUIETO)), (60, {}),
        (63, dict(al=(-8, -30, 0), ar=(-8, 30, 0), head=(0, 0, -30))), (69, dict(head=(2, 0, -33))), (73, dict(head=(0, 0, 32))), (77, dict(head=(2, 0, 34))), (79, dict(head=(0, 0, 0))), (81, {}),
        (85, dict(rz=184, al=(-90, -10, 0), ar=(0, 8, 0))), (87, dict(rz=188, al=(-150, -8, 0), pitch=3, head=(10, 0, 10))), (93, dict(rz=190, pitch=4, head=(10, 0, 16))), (99, dict(head=(10, 0, 6))), (105, {}),
        (108, dict(rz=178, al=(-30, -8, 0), pitch=0, ar=giro(-10, -30, 60), head=(4, 0, -8))), (111, dict(rz=168, al=(0, -5, 0), ar=giro(0, ABRE - 90, 122), head=(-6, 0, -26))), (114, dict(ar=giro(0, ABRE - 90, 130))),
        (117, dict(head=(-8, 12, -28))), (120, {}), (123, dict(head=(-8, -10, -28))), (128, {}),
        (129, dict(rz=180, pitch=-3, al=(-172, -6, 0), ar=(-170, 8, 0), head=(4, 0, 0))), (135, dict(pitch=0, head=(8, 0, 0))), (141, {}),
        (144, dict(head=(8, 0, -16))), (147, dict(head=(8, 0, 16))), (150, dict(head=(10, 0, 0))), (152, {}),
        (153, dict(al=(-40, -14, 0), ar=(-40, 14, 0), head=(24, 0, 0))), (156, dict(al=(4, -4, 0), ar=(4, 4, 0), head=(32, 0, 0), pitch=5)),
        (159, dict(rz=250, ll=(-12, 0, 0), lr=(12, 0, 0))), (162, dict(rz=338, loc=(.06, -.32, .02), **QUIETO)), (165, dict(rz=362, loc=(.12, -.7, 0), ll=(-24, 0, 0), lr=(24, 0, 0))), (168, dict(loc=(.18, -1.05, .03), **QUIETO))],
        [(37, 105, 2), (105, 129, 3), (129, 141, 6), (141, 168, 3)])
    for f, e in ((37, "neutral"), (57, "parpadeo"), (60, "neutral"), (63, "mirar_izq"), (73, "mirar_der"), (79, "aburrido"), (87, "mirar_der"), (105, "neutral"), (111, "mirar_izq"), (120, "parpadeo"), (123, "mirar_izq"), (129, "asombro"), (153, "triste")):
        face(p, f, e)
    toma(2, (.5, 8.1, 1.3), (.5, 7.6, 1.3), .7, 63)


def c03():
    texto(3, "corto", -2.0, ANCHO_FUERA, 1.1, True)
    sale = ruta(walk(219, 231, 12, (0, -6.5, 0), (0, -4.8, 0), amp=38, bob=.07, rz=180, pitch=9, head=(-6, 0, 0)), lambda t: .5)
    for i, (f, k) in enumerate(sale):
        k.update(ar=giro(-168 + 8 * (i % 2), 90 + ABRE, 3), al=(-78, 0, 0))
    p, B = steve(3), dict(loc=(.5, -6.75, 0))
    actua(p, ruta(walk(169, 187, 12, (0, -5.95, 0), (0, -6.75, 0), amp=18, bob=.03, rz=0, pitch=4, head=(32, 0, 0)), lambda t: .5) + [
        (188, dict(B, rz=0, pitch=5, **QUIETO, **CAE)), (189, {}), (191, dict(pitch=-3, head=(-12, 0, 0), al=(-14, -22, 0), ar=(-14, 22, 0))), (195, dict(pitch=0, head=(-6, 0, 0))), (199, {}),
        (201, dict(ar=(-60, 10, 0), al=(-10, -10, 0), pitch=4)), (203, dict(ar=giro(-172, 90 + ABRE, 3), pitch=-3, head=(-10, 0, 0))), (205, dict(ar=giro(-166, 90 + ABRE, 3), pitch=0)), (213, {}),
        (215, dict(rz=60)), (217, dict(rz=125, ll=(-16, 0, 0), lr=(16, 0, 0)))] + sale,
        [(169, 187, 3), (187, 229, 2)])
    for f, e in ((169, "triste"), (189, "sorpresa"), (201, "feliz")):
        face(p, f, e)
    toma(3, (.5, -13.4, .95), (.5, -13.0, .95), 3, 35)


def c04():
    texto(4, "completo", -6.75, ANCHO_DENTRO, .93, False)
    p, C = steve(4), dict(loc=(.06, -.2, 0))
    alto = giro(-172, 90 + ABRE, 4)
    entra = [k for k in ruta(walk(223, 247, 12, (0, -4.0, 0), (0, -.3, 0), amp=40, bob=.07, rz=188, pitch=8, head=(-6, 0, 0)), lambda t: .5 - .44 * smooth(t, .2, 1)) if k[0] >= 229]
    actua(p, entra + [
        (249, dict(C, rz=180, pitch=4, al=(-20, -10, 0), ar=(-70, 8, 0), ll=(-14, 0, 0), lr=(10, 0, 0))), (251, dict(ar=alto, pitch=-6, al=(-34, -14, 0), head=(-4, 0, 0))), (253, {}),
        (259, dict(pitch=-3, head=(-2, 0, 4))), (265, {}),
        (267, dict(ar=(-60, 34, 0), al=(-28, -36, 0), pitch=0, head=(0, 0, 0), **QUIETO)), (269, dict(al=(-20, -42, 0), ar=(-14, 38, 0), head=(0, 14, 0))), (273, dict(al=(-16, -39, 0), ar=(-10, 35, 0), head=(0, 16, 0))), (276, {})],
        [(229, 253, 2), (253, 265, 6), (265, 277, 2)])
    for f, e in ((229, "feliz"), (253, "mirar_der"), (267, "aburrido")):
        face(p, f, e)
    toma(4, (.5, 8.1, 1.3), (.5, 7.9, 1.3), .7, 63)


begin(PLANOS, exterior=(1, 276))
c01(mundo(coll("MUNDO")))
c02()
c03()
c04()
luces()
nubes()
finish(__file__)
