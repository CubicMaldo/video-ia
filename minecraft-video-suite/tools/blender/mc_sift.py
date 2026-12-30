"""The Sift en Blender: cielo y niebla de cada marea, ichor, portal y escenarios sacados de un save real.

    import mc_sift as S
    S.niebla_en_materiales()                      antes de begin()
    begin(PLANOS); S.mareas({1: "thrive", ...})   cielo, niebla y luz por plano
    prado = S.Lugar("PRADERA", AQUI / "terreno/pradera.npz", y0=92)
    e = prado.pon(3, (x, y, z), giro=90, claro=[(0, 0, 2)])    ese bloque del juego queda en (0, 0, 0) del plano 3
    e.alto(1.5, -2)                               altura del suelo en ese punto del plano

Los colores del cielo son las fórmulas de SiftProceduralSkyRenderer; los de la niebla, los de data/the_sift/timeline/sift_tides.json.
"""
import functools
import hashlib
import inspect
import math
import os
import tempfile
from pathlib import Path

import bpy
import numpy as np
from mathutils import Matrix, Vector

import mc_lib as L
import mc_world as M

TAU = 2 * math.pi
PLANTAS = ("bush", "wildflowers", "sprouts", "chard", "stalks", "short_grass", "tall_grass", "fern", "flower", "bluette", "fronds")
SIN_MODELO = ("sift_portal",)
MAREAS = {  # niebla (RGB 0-255), inicio, fin, máximo; luz ambiente; sol: color, energía
    "thrive": dict(niebla=(158, 213, 192), tramo=(45, 210, .9), ambiente=((1, .96, .94), .62), sol=((1, .96, .88), 2.0), cielo=1),
    "flow": dict(niebla=(201, 239, 241), tramo=(45, 210, .9), ambiente=((1, .95, .98), .66), sol=((1, .95, .92), 2.0), cielo=1),
    "endure": dict(niebla=(13, 61, 120), tramo=(30, 170, .9), ambiente=((.3, .5, 1), .75), sol=((.45, .65, 1), 1.1), cielo=1),
    "cueva": dict(niebla=(20, 62, 78), tramo=(22, 120, .75), ambiente=((.55, .8, .9), 1.5), sol=((1, .7, .75), 0), cielo=1),
    "ciudad": dict(niebla=(6, 14, 24), tramo=(16, 60, .8), ambiente=((.34, .5, .75), .42), sol=((.4, .6, 1), 0), cielo=0),
    "noche": dict(niebla=(10, 16, 34), tramo=(40, 300, .6), ambiente=((.3, .42, .85), .3), sol=((.45, .6, 1), .5), cielo=.02),
}


def _s(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


@functools.lru_cache(None)
def _inversa():
    """Tabla de AgX al revés: color en pantalla -> luz que hay que emitir para verlo así."""
    from mathutils.kdtree import KDTree
    sc = bpy.context.scene
    sc.view_settings.view_transform, sc.view_settings.look = "AgX", "AgX - Medium High Contrast"
    e = np.concatenate([[0], np.geomspace(.004, 9, 39)])
    luz = np.stack(np.meshgrid(e, e, e, indexing="ij"), -1).reshape(-1, 3)
    im = bpy.data.images.new("agx", 320, 200, float_buffer=True)
    im.colorspace_settings.name = "Linear Rec.709"
    im.pixels.foreach_set(np.concatenate([luz, np.ones((64000, 1))], 1).astype(np.float32).ravel())
    f, fmt = os.path.join(tempfile.gettempdir(), "agx_tabla.png"), sc.render.image_settings.file_format
    sc.render.image_settings.file_format = "PNG"
    im.save_render(f, scene=sc)
    sc.render.image_settings.file_format = fmt
    ve = bpy.data.images.load(f)
    ve.colorspace_settings.name = "Non-Color"
    vis = np.array(ve.pixels[:]).reshape(-1, 4)[:, :3]
    bpy.data.images.remove(im)
    bpy.data.images.remove(ve)
    kd = KDTree(len(vis))
    for i, v in enumerate(vis):
        kd.insert(v, i)
    kd.balance()
    return kd, luz


def emite(rgb):
    """Luz lineal que en pantalla se ve como `rgb` (0 a 1, forma (..., 3)) con el color aprobado de la suite.
    Las imágenes se guardan en .cache/emite/ con la huella de sus colores, de Blender y de este cálculo; borrar esa carpeta solo obliga a repetirlo."""
    a = np.asarray(rgb, float)
    if a.size < 3000:
        return _emite(a)
    clave = repr((a.shape, bpy.app.version_string, bpy.app.build_hash, *map(inspect.getsource, (_inversa, _emite)))).encode()
    f = M.RAIZ / ".cache/emite" / f"{hashlib.md5(a.tobytes() + clave).hexdigest()}.npy"
    if f.exists():
        return np.load(f)
    out = _emite(a)
    f.parent.mkdir(parents=True, exist_ok=True)
    nuevo = f.with_suffix(f".{os.getpid()}.npy")
    np.save(nuevo, out)
    nuevo.replace(f)
    return out


def _emite(a):
    kd, luz = _inversa()
    out = []
    for c in a.reshape(-1, 3):
        v = kd.find_n(c, 14)
        w = np.array([1 / (d + .02) ** 3 for *_, d in v])
        out.append((luz[[i for _, i, _ in v]] * w[:, None]).sum(0) / w.sum())
    return np.array(out).reshape(a.shape)


def lineal(rgb):
    """Color de pantalla 0-255 como RGBA para un nodo de emisión."""
    return (*emite(np.array(rgb) / 255), 1)


def cielo(marea, w=384):
    """Imagen equirectangular del cielo de esa marea y su intensidad; "cueva" usa el de flow y "noche" el de endure."""
    marea = dict(cueva="flow", noche="endure").get(marea, marea)
    if (n := f"cielo_{marea}") in bpy.data.images:
        return bpy.data.images[n], bpy.data.images[n]["fuerza"]
    h = w // 2
    el = (90 - (np.arange(h) + .5) / h * 180)[:, None] * np.ones((1, w))
    a = ((np.arange(w) + .5) / w - .5) * TAU
    dx, dy = -np.cos(a), np.sin(a)
    u = (np.arctan2(dx, -dy) / TAU % 1)[None, :] * np.ones((h, 1))
    mix = lambda t, p, q: np.array(p) * (1 - t[..., None]) + np.array(q) * t[..., None]
    t = (el + 14) / 104
    if marea == "thrive":
        x = TAU * u
        c = (.18 + .12 * np.sin(2 * x + .6) + .035 * np.sin(4 * x - .8), .105), (.5 + .16 * np.sin(x - 1.2) + .035 * np.sin(3 * x + .4), .095)
        m = np.maximum(*[_s(1 - np.abs(t - k) / q) for k, q in c])
        rgb = mix(.72 * m * _s((90 - el) / 25) * _s((el + 70) / 45), (96 / 255, 213 / 255, 200 / 255), (190 / 255, 222 / 255, 150 / 255))
    else:
        noche, t, low = marea == "endure", np.clip(t, 0, 1), _s((-14 - el) / 68)
        k, z = 1 - _s((t - .05) / .82), _s((t - .68) / .27)
        lerp = lambda a, b: b + (a - b) * k
        if noche:
            q = .5 + .5 * np.sin(TAU * (2 * u + .08))
            rgb = np.stack([lerp(.025, .055) + .015 * q, lerp(.145, .43) + .035 * q, lerp(.31, .64) + .055 * q], -1)
            rgb = mix(z, (0, 0, 0), (.035, .19, .43)) + rgb * (1 - z[..., None])
            rgb = rgb * (1 - low[..., None]) + mix(low, (0, 0, 0), (.055, .36, .58))
        else:
            q = (.5 + .5 * np.sin(TAU * (3 * u - .21))) * (1 - .35 * k)
            rgb = np.stack([lerp(.98, .47) - .07 * q, lerp(.76, .82) + .05 * q, lerp(.88, .93)], -1)
            rgb = mix(z, (0, 0, 0), (.43, .87, .94)) + rgb * (1 - z[..., None])
            rgb = rgb * (1 - low[..., None]) + mix(low, (0, 0, 0), (.94, .78, .88))
        pal = np.array([(.22, .76, 1), (.13, .96, 1), (.36, .47, 1), (.72, .35, 1), (.92, .38, .88)] if noche else [(1, .61, .76), (.3, .94, .97), (.52, 1, .8), (.91, .73, 1), (1, .82, .64)])
        for capa, fuerza in enumerate((.48, .37) if noche else (.42, .3)):
            suma, tot, libre = 0, 0, 1
            for i in range(5):
                f, ph = 1 + i % 3, .173 * i + .271 * capa
                c = .13 + .17 * i + (.115 - .018 * capa) * np.sin(TAU * (u * f + ph)) + .038 * np.sin(TAU * (u * (f + 2) - ph))
                a = _s(1 - np.abs(t - c) / ((.085 if capa else .135) + .018 * (i % 2))) * (.78 + .22 * np.sin(TAU * (2 * u + ph)) ** 2) * (1 - _s((t - .7) / .22))
                suma, tot, libre = suma + a[..., None] * pal[i], tot + a, libre * (1 - .58 * a)
            al = ((1 - libre) * fuerza * (1 - _s((-14 - el) / 16)))[..., None]
            rgb = rgb * (1 - al) + suma / np.maximum(tot, 1e-6)[..., None] * al
    luz = emite(np.clip(rgb, 0, 1))
    k = float(luz.max())
    luz /= k
    im = L.save_img(n, np.concatenate([np.where(luz <= .0031308, luz * 12.92, 1.055 * luz ** (1 / 2.4) - .055), np.ones((h, w, 1))], -1))
    im["fuerza"] = k
    return im, k


def niebla():
    """Grupo de nodos que mezcla cualquier material con la niebla de la marea según la distancia a la cámara."""
    g = bpy.data.node_groups.get("NIEBLA")
    if g:
        return g
    g = bpy.data.node_groups.new("NIEBLA", "ShaderNodeTree")
    g.interface.new_socket("Shader", in_out="INPUT", socket_type="NodeSocketShader")
    g.interface.new_socket("Alpha", in_out="INPUT", socket_type="NodeSocketFloat").default_value = 1
    g.interface.new_socket("Shader", in_out="OUTPUT", socket_type="NodeSocketShader")
    i, o, cam, rng, k, em, mx = (g.nodes.new(t) for t in ("NodeGroupInput", "NodeGroupOutput", "ShaderNodeCameraData", "ShaderNodeMapRange", "ShaderNodeMath", "ShaderNodeEmission", "ShaderNodeMixShader"))
    rng.name, em.name, k.operation = "TRAMO", "COLOR", "MULTIPLY"
    for a, b in ((cam.outputs["View Distance"], rng.inputs["Value"]), (rng.outputs["Result"], k.inputs[0]), (i.outputs["Alpha"], k.inputs[1]), (k.outputs[0], mx.inputs[0]),
                 (i.outputs["Shader"], mx.inputs[1]), (em.outputs[0], mx.inputs[2]), (mx.outputs[0], o.inputs[0])):
        g.links.new(a, b)
    return g


def con_niebla(nt, shader):
    n = nt.nodes.new("ShaderNodeGroup")
    n.node_tree = niebla()
    nt.links.new(shader.outputs[0], n.inputs["Shader"])
    a = shader.inputs.get("Alpha")
    if a and a.links:
        nt.links.new(a.links[0].from_socket, n.inputs["Alpha"])
    nt.links.new(n.outputs[0], next(x for x in nt.nodes if x.type == "OUTPUT_MATERIAL").inputs["Surface"])


def niebla_en_materiales():
    """La librería crea sus materiales con esta niebla en vez de con su bruma fija."""
    L.haze = con_niebla


def _clave(x, campo, valor, f, i=-1):
    if hasattr(valor, "__len__"):
        setattr(x, campo, valor)
    elif i >= 0:
        getattr(x, campo)[i] = valor
    else:
        setattr(x, campo, valor)
    x.keyframe_insert(campo, frame=f)


def mareas(planos, shots, ajustes={}):
    """Cielo, niebla, luz ambiente y sol de cada plano: {plano: marea}. ajustes: {plano: {campo de MAREAS: valor, "desde": hacia dónde está el sol}}."""
    sc = bpy.context.scene
    bpy.data.objects.remove(bpy.data.objects["nubes"])
    sol = bpy.data.objects["SUN"]
    sol.animation_data_clear()
    sol.hide_render = sol.hide_viewport = False
    sol.data.angle = math.radians(3)
    w = sc.world = bpy.data.worlds.new("SIFT")
    w.use_nodes = True
    nt = w.node_tree
    nt.nodes.clear()
    nuevo = lambda k: nt.nodes.new("ShaderNode" + k)
    luz, path, mx, out, visto = nuevo("Background"), nuevo("LightPath"), nuevo("MixShader"), nuevo("OutputWorld"), None
    g = niebla()
    rng, em = g.nodes["TRAMO"], g.nodes["COLOR"]
    usadas = sorted(set(planos.values()))
    fondos, fuerza = {}, {}
    for m in usadas:
        env, bg = nuevo("TexEnvironment"), nuevo("Background")
        env.image, k = cielo(m)
        fuerza[m] = k
        nt.links.new(env.outputs[0], bg.inputs[0])
        if visto:
            s = nuevo("AddShader")
            nt.links.new(visto, s.inputs[0])
            nt.links.new(bg.outputs[0], s.inputs[1])
            visto = s.outputs[0]
        else:
            visto = bg.outputs[0]
        fondos[m] = bg
    for a, b in ((path.outputs["Is Camera Ray"], mx.inputs[0]), (luz.outputs[0], mx.inputs[1]), (visto, mx.inputs[2]), (mx.outputs[0], out.inputs[0])):
        nt.links.new(a, b)
    eco = nuevo("RGB")
    for n, m in planos.items():
        f, c = shots[n][0], dict(MAREAS[m], **ajustes.get(n, {}))
        for k, bg in fondos.items():
            _clave(bg.inputs["Strength"], "default_value", c["cielo"] * fuerza[m] if k == m else 0, f)
        _clave(luz.inputs["Color"], "default_value", (*c["ambiente"][0], 1), f)
        _clave(luz.inputs["Strength"], "default_value", c["ambiente"][1], f)
        nb = lineal(c["niebla"])
        _clave(em.inputs["Color"], "default_value", nb, f)
        for k, v in zip(("From Min", "From Max", "To Max"), c["tramo"]):
            _clave(rng.inputs[k], "default_value", v, f)
        _clave(eco.outputs[0], "default_value", (*c["tramo"][:2], sum(nb), c["tramo"][2]), f)
        _clave(sol.data, "color", c["sol"][0], f)
        _clave(sol.data, "energy", c["sol"][1], f)
        _clave(sol, "rotation_euler", Vector(c.get("desde", (-.45, -.55, .75))).to_track_quat("Z", "Y").to_euler(), f)
    for t in (nt, g, sol, sol.data):
        for c in t.animation_data.action.fcurves:
            for k in c.keyframe_points:
                k.interpolation = "CONSTANT"


BRILLAN = {"soul_fire": 5, "soul_lantern": 4, "candle_lit": 1.6, "sea_lantern": 3, "glowstone": 4, "sculk_catalyst": .5, "sculk_shrieker": .4, "blubby_berries": .6, "reinforced_deepslate": 0,
           "ash_willow_log": 12, "ash_willow_foliage": .3, "ash_willow_vines": .3}


def material(t, im, hueco):
    """Solo se dibuja la cara que mira a la cámara, como en el juego: las plantas traen dos caras en el mismo plano y sin esto parpadean."""
    m = L.material("m_" + im.name, im, alpha=hueco, emit=next((v for k, v in BRILLAN.items() if k in t), 0))
    m.use_backface_culling = True
    return m


def _emision(nombre, color, fuerza):
    """Material que solo emite; color(nt) devuelve la salida de color."""
    m = bpy.data.materials.get(nombre)
    if m:
        return m
    m = bpy.data.materials.new(nombre)
    m.use_nodes = True
    nt = m.node_tree
    for n in [n for n in nt.nodes if n.type != "OUTPUT_MATERIAL"]:
        nt.nodes.remove(n)
    e = nt.nodes.new("ShaderNodeEmission")
    e.inputs["Strength"].default_value = fuerza
    nt.links.new(color(nt), e.inputs["Color"])
    con_niebla(nt, e)
    return m


def _anima(sock, vel, i=-1):
    """Valor que avanza `vel` por segundo de 30 cuadros."""
    for f, v in ((1, 0), (3001, vel * 100)):
        if i >= 0:
            sock.default_value[i] = v
        else:
            sock.default_value = v
        sock.keyframe_insert("default_value", index=i, frame=f)
    for c in sock.id_data.animation_data.action.fcurves:
        for k in c.keyframe_points:
            k.interpolation = "LINEAR"


def _tira(nombre, cuadros):
    """Imagen con los cuadros apilados hacia abajo, en luz lineal para que en pantalla salga el color de la textura."""
    if nombre in bpy.data.images:
        return bpy.data.images[nombre]
    a = np.concatenate(cuadros).copy()
    u, i = np.unique((a[..., :3].reshape(-1, 3) * 51).round() @ (1 << 20, 1 << 10, 1), return_inverse=True)
    a[..., :3] = emite(np.stack([u // (1 << 20), u // (1 << 10) % (1 << 10), u % (1 << 10)], 1).astype(a.dtype) / 51)[i.ravel()].reshape(a[..., :3].shape)
    h, w = a.shape[:2]
    im = bpy.data.images.new(nombre, w, h, alpha=True, float_buffer=True, is_data=True)
    im.alpha_mode = "CHANNEL_PACKED"
    im.pixels.foreach_set(a[::-1].astype(np.float32).ravel())
    im.pack()
    return im


def _mate(nt, op, *v):
    """Nodo matemático; cada entrada es un número o una salida."""
    n = nt.nodes.new("ShaderNodeMath")
    n.operation = op
    for k, x in zip(n.inputs, v):
        if isinstance(x, (int, float)):
            k.default_value = x
        else:
            nt.links.new(x, k)
    return n.outputs[0]


def _reloj(nt, vel):
    n = nt.nodes.new("ShaderNodeValue")
    _anima(n.outputs[0], vel)
    return n.outputs[0]


def _traslucido(m, opaco):
    """Mezcla el material con transparencia; opaco: número o función(nt) que devuelve la salida."""
    nt = m.node_tree
    if m.get("traslucido"):
        return m
    m["traslucido"], m.surface_render_method = True, "BLENDED"
    sal = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL").inputs["Surface"]
    mix, tr = nt.nodes.new("ShaderNodeMixShader"), nt.nodes.new("ShaderNodeBsdfTransparent")
    antes = sal.links[0].from_socket
    nt.links.new(tr.outputs[0], mix.inputs[1])
    nt.links.new(antes, mix.inputs[2])
    if callable(opaco):
        nt.links.new(opaco(nt), mix.inputs[0])
    else:
        mix.inputs[0].default_value = opaco
    nt.links.new(mix.outputs[0], sal)
    return m


def _lee(t):
    """Todos los cuadros de una textura animada: (h, w, 4), de arriba abajo."""
    f = Path(tempfile.gettempdir()) / ("tira_" + t.replace(":", "_").replace("/", "_") + ".png")
    f.write_bytes(M.lee(M.ruta(t, "textures", "png")))
    a = L.pixels(str(f))
    bpy.data.images.remove(bpy.data.images.load(str(f), check_existing=True))
    return a


FASE_ICHOR = 15  # cuadro de la textura en el fotograma 1; con 15 los charcos de ep04-sift llevan magenta y cian


def ichor_material():
    """El ichor del juego: textura animada del pack, una repetición cada 16 bloques fija al mundo (IchorQuadUv), 10 ticks por cuadro con
    interpolación, sin tinte. El juego mezcla el alfa (.72) en espacio de pantalla y Blender en luz lineal: se eleva para que el fondo pese igual."""
    a = _lee("the_sift:block/ichor_still")
    n = a.shape[0] // a.shape[1]

    def color(nt):
        uv, esc, fr, sep = (nt.nodes.new("ShaderNode" + k) for k in ("TexCoord", "VectorMath", "VectorMath", "SeparateXYZ"))
        esc.operation, fr.operation = "SCALE", "FRACTION"
        esc.inputs["Scale"].default_value = 1 / 16
        for p, q in ((uv.outputs["UV"], esc.inputs[0]), (esc.outputs[0], fr.inputs[0]), (fr.outputs[0], sep.inputs[0])):
            nt.links.new(p, q)
        t, mix = _mate(nt, "ADD", _reloj(nt, 2), FASE_ICHOR), nt.nodes.new("ShaderNodeMix")
        mix.data_type = "RGBA"
        nt.links.new(_mate(nt, "FRACT", t), mix.inputs[0])
        for d, q in zip((0, 1), [x for x in mix.inputs if x.type == "RGBA"]):
            k = _mate(nt, "FLOORED_MODULO", _mate(nt, "FLOOR", _mate(nt, "ADD", t, d)), n)
            v = _mate(nt, "DIVIDE", _mate(nt, "ADD", _mate(nt, "SUBTRACT", n - 1, k), sep.outputs[1]), n)
            xy, im = nt.nodes.new("ShaderNodeCombineXYZ"), nt.nodes.new("ShaderNodeTexImage")
            im.image, im.interpolation = _tira("ichor_tira", [a]), "Closest"
            nt.links.new(sep.outputs[0], xy.inputs[0])
            nt.links.new(v, xy.inputs[1])
            nt.links.new(xy.outputs[0], im.inputs[0])
            nt.links.new(im.outputs[0], q)
        return next(x for x in mix.outputs if x.type == "RGBA")
    return _traslucido(_emision("ichor", color, 1), 1 - (1 - float(a[..., 3].mean())) ** 2)


def copos_material():
    """Copos que flotan sobre el ichor (IchorSurfaceParticle): sprites glitter 7 a 0 según la edad, blancos y con alfa .55 como mucho.
    El primer canal UV recorre el sprite; el segundo lleva la fase de cada copo."""
    g = np.concatenate([L.pixels(f"{L.TX}particle/glitter_{k}.png") for k in range(7, -1, -1)])

    def edad(nt):
        f, s = nt.nodes.new("ShaderNodeUVMap"), nt.nodes.new("ShaderNodeSeparateXYZ")
        f.uv_map = "fase"
        nt.links.new(f.outputs[0], s.inputs[0])
        return _mate(nt, "FRACT", _mate(nt, "ADD", _reloj(nt, .36), s.outputs[0]))

    def opaco(nt):
        uv, s, xy, im = (nt.nodes.new("ShaderNode" + k) for k in ("UVMap", "SeparateXYZ", "CombineXYZ", "TexImage"))
        uv.uv_map = "UVMap"
        nt.links.new(uv.outputs[0], s.inputs[0])
        e = edad(nt)
        k = _mate(nt, "FLOOR", _mate(nt, "MULTIPLY", e, 8))
        nt.links.new(s.outputs[0], xy.inputs[0])
        nt.links.new(_mate(nt, "DIVIDE", _mate(nt, "ADD", _mate(nt, "SUBTRACT", 7, k), s.outputs[1]), 8), xy.inputs[1])
        im.image, im.interpolation = _tira("copos_tira", [g]), "Closest"
        nt.links.new(xy.outputs[0], im.inputs[0])
        return _mate(nt, "MULTIPLY", im.outputs["Alpha"], _mate(nt, "MULTIPLY", _mate(nt, "SINE", _mate(nt, "MULTIPLY", e, math.pi)), .6))
    m = liso("copos", (240, 250, 255), 1)
    return _traslucido(m, opaco)


def portal_material():
    """Superficie del portal: cuadros de medio bloque entre cian y blanco que titilan, como en el mod."""
    def color(nt):
        N = lambda k: nt.nodes.new("ShaderNode" + k)
        uv, snap, gr, fino, suma, r = N("TexCoord"), N("VectorMath"), N("TexNoise"), N("TexNoise"), N("Math"), N("ValToRGB")
        snap.operation = "SNAP"
        snap.inputs[1].default_value = (.4, .4, .4)
        for x, s, v in ((gr, .35, .35), (fino, 6.1, .9)):
            x.noise_dimensions = "4D"
            x.inputs["Scale"].default_value = s
            _anima(x.inputs["W"], v)
            nt.links.new(snap.outputs[0], x.inputs["Vector"])
        suma.operation = "ADD"
        e = r.color_ramp.elements
        e.new(.5)
        for x, (p, c) in zip(e, ((.78, (28, 158, 172)), (1.0, (82, 214, 218)), (1.0, (82, 214, 218)))):
            x.position, x.color = p, lineal(c)
        e[2].position, e[2].color = 1.0, lineal((190, 246, 248))
        e[1].position = .93
        medio = N("Math")
        medio.operation, medio.inputs[1].default_value = "MULTIPLY", .85
        for p, q in ((uv.outputs["UV"], snap.inputs[0]), (gr.outputs["Fac"], suma.inputs[0]), (fino.outputs["Fac"], suma.inputs[1]), (suma.outputs[0], medio.inputs[0]), (medio.outputs[0], r.inputs[0])):
            nt.links.new(p, q)
        return r.outputs[0]
    return _emision("portal", color, 1)


NOTAS = ((115, 237, 250), (133, 194, 255), (199, 148, 255), (255, 148, 219), (255, 189, 117), (247, 240, 120), (133, 245, 168))


def liso(nombre, rgb, fuerza):
    """Color plano que emite (bordes, rayos)."""
    def color(nt):
        n = nt.nodes.new("ShaderNodeRGB")
        n.outputs[0].default_value = lineal(rgb)
        return n.outputs[0]
    return _emision(nombre, color, fuerza)


def plano(col, nombre, quads, mat):
    """Malla de rectángulos [(4 puntos)] con uv en bloques según los dos ejes que ocupan."""
    me = bpy.data.meshes.new(nombre)
    me.from_pydata([p for q in quads for p in q], [], [tuple(range(i * 4, i * 4 + 4)) for i in range(len(quads))])
    ej = [k for k in range(3) if np.ptp(np.array(quads)[0, :, k]) > 1e-6]
    for d, p in zip(me.uv_layers.new(name="UVMap").data, [p for q in quads for p in q]):
        d.uv = p[ej[0]], p[ej[1]]
    me.materials.append(mat)
    o = bpy.data.objects.new(nombre, me)
    col.objects.link(o)
    return o


class Lugar:
    """Recorte de un save; su terreno se construye una vez y cada plano lo coloca donde le conviene."""

    def __init__(self, nombre, npz, y0=None, sin=()):
        d = np.load(npz)
        self.nombre, self.npz, self.A, self.esq = nombre, npz, d["bloques"], np.array(d["esquina"])
        self.ids = [str(n) for n in d["nombres"]]
        self.piso = np.array([not any(s in n for s in (*PLANTAS, ":air", "cave_air", "void_air", "ichor", "vine", "roots", "candle", "vein", "torch", "portal", "water")) or "ichor_snow" in n for n in (q.split("[")[0] for q in self.ids)])
        x, y, z = self.esq
        a, b, c = self.A.shape
        self.caja = (x, x + a, max(y, y0 or y), y + b, z, z + c)
        self.col = bpy.data.collections.new(nombre)
        self.fijo = self._malla("terreno", sin=(*PLANTAS, *SIN_MODELO, *sin)).data
        self.extra = [m for m in (self._ichor(), self._copos(), self._portal()) if m]

    def _malla(self, que, **k):
        return M.terreno(self.col, self.npz, (0, 0, 0), k.pop("caja", self.caja), nombre=f"{self.nombre}.{que}", material=material, **k)

    def _celdas(self, texto):
        i = [k for k, n in enumerate(self.ids) if n.split("[")[0] == texto]
        return {tuple(p) for p in np.argwhere(np.isin(self.A, i)) + self.esq} if i else set()

    def _ichor(self):
        c = self._celdas("the_sift:ichor")
        q = [[(x, -z - 1, y + .875), (x + 1, -z - 1, y + .875), (x + 1, -z, y + .875), (x, -z, y + .875)] for x, y, z in c if (x, y + 1, z) not in c and y >= self.caja[2]]
        return plano(self.col, f"{self.nombre}.ichor", q, ichor_material()).data if q else None

    def _copos(self):
        """Un copo plano por cada dos bloques de superficie, acostado, de .24 a .48 de lado."""
        c, rnd = self._celdas("the_sift:ichor"), np.random.default_rng(4)
        c = [p for p in sorted(c) if (p[0], p[1] + 1, p[2]) not in c and p[1] >= self.caja[2] and rnd.random() < .5]
        if not c:
            return None
        V, F = [], []
        for x, y, z in c:
            (a, b), g, t = rnd.uniform(.2, .8, 2), rnd.uniform(0, TAU), rnd.uniform(.12, .24)
            V += [(x + a + t * 2 ** .5 * math.cos(g + k * TAU / 4), -z - b + t * 2 ** .5 * math.sin(g + k * TAU / 4), y + .885) for k in range(4)]
            F.append(rnd.random())
        me = bpy.data.meshes.new(f"{self.nombre}.copos")
        me.from_pydata(V, [], [tuple(range(i * 4, i * 4 + 4)) for i in range(len(c))])
        me.uv_layers.new(name="UVMap").data.foreach_set("uv", [0., 0, 1, 0, 1, 1, 0, 1] * len(c))
        me.uv_layers.new(name="fase").data.foreach_set("uv", np.repeat(np.array([(f, 0) for f in F]), 4, 0).ravel())
        me.materials.append(copos_material())
        return me

    def _portal(self):
        c = self._celdas("the_sift:sift_portal")
        self.portal = np.array(sorted(c)) if c else None
        q = [[(x + .5, -z - 1, y), (x + .5, -z, y), (x + .5, -z, y + 1), (x + .5, -z - 1, y + 1)] for x, y, z in c]
        return plano(self.col, f"{self.nombre}.portal", q, portal_material()).data if q else None

    def pon(self, n, punto, giro=0, claro=(), radio=60, portal=True, sin=()):
        """Coloca el terreno en el plano n con el bloque `punto` del juego en el origen, girado `giro` grados (múltiplo de 90).
        claro: zonas sin plantas [(x, y, radio)] en coordenadas del plano."""
        import mc_episode as E
        e = Escena(self, punto, giro)
        px, _, pz = punto
        z = [(*e.juego(a, b)[::2], r) for a, b, r in claro]
        quita = lambda p: np.any([(p[:, 0] + .5 - a) ** 2 + (p[:, 2] + .5 - b) ** 2 < r * r for a, b, r in z], 0) if z else np.zeros(len(p), bool)
        x0, x1, y0, y1, z0, z1 = self.caja
        plantas = M.terreno(self.col, self.npz, (0, 0, 0), (max(x0, px - radio), min(x1, px + radio), y0, y1, max(z0, pz - radio), min(z1, pz + radio)),
                            solo=PLANTAS, sin=sin, quita=quita, nombre=f"{self.nombre}.plantas{n}", material=material).data if radio else None
        e.objetos = {}
        for me in (self.fijo, plantas, *self.extra):
            if me and (portal or not me.name.endswith(".portal")):
                o = bpy.data.objects.new(f"C{n:02d}.{me.name}", me)
                o.matrix_world = e.matriz
                o.visible_shadow = not me.name.endswith((".ichor", ".copos"))
                E.SH[n].objects.link(o)
                e.objetos[me.name.split(".")[1].rstrip("0123456789")] = o
        return e


class Escena:
    def __init__(self, lugar, punto, giro):
        x, y, z = punto
        self.lugar, self.y = lugar, y
        self.matriz = Matrix.Rotation(math.radians(giro), 4, "Z") @ Matrix.Translation((-x - .5, z + .5, -y))
        self.inversa = self.matriz.inverted()

    def juego(self, x, y, z=0):
        p = self.inversa @ Vector((x, y, z))
        return p.x, p.z, -p.y

    def aqui(self, x, y, z):
        """Punto del juego (con decimales) en coordenadas del plano."""
        return self.matriz @ Vector((x, -z, y))

    def alto(self, x, y, desde=6):
        """Altura del suelo en (x, y) del plano, buscando hacia abajo desde `desde` bloques sobre el origen."""
        gx, _, gz = self.juego(x, y)
        i, j, k = math.floor(gx) - self.lugar.esq[0], self.y + desde - self.lugar.esq[1], math.floor(gz) - self.lugar.esq[2]
        col = self.lugar.piso[self.lugar.A[i, :j, k]]
        return int(np.flatnonzero(col)[-1]) + 1 + int(self.lugar.esq[1]) - self.y
