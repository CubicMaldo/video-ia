"""Andamio de un episodio en Blender: planos, visibilidad, render y huella por plano.

El episodio solo escribe episodes/<ep>/blender/shots.py. Se construye y se revisa con:
    python tools/mc_shots.py episodes/<ep> construir | lamina | borrador | limpio
Plantilla: episodes/_template/blender/shots.py. Ejemplo completo: episodes/test-1.0-mc/blender/shots.py.
"""
import ast, functools, hashlib, json, sys
from pathlib import Path

import mc_lib as L
from mc_lib import *

SHOTS, KEY, SH, VIS = {}, {}, {}, {}
_count = {}


def coll(name):
    c = bpy.data.collections.new(name)
    bpy.context.scene.collection.children.link(c)
    return c


def begin(planos, exterior=(1, 10 ** 6), lugares=()):
    """planos: {número: (primer cuadro, último, cuadro clave)}; exterior: tramo con cielo; lugares: (función de mc_sets, nombre, tramo)."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    for n, (a, b, k) in planos.items():
        SHOTS[n], KEY[n], SH[n] = (a, b), k, coll(f"C{n:02d}")
    world(bpy.context.scene, outdoor=exterior)
    for f, name, tramo in lugares:
        only(f(coll(name)), tramo)


def vis(x, *ranges):
    """Limita a esos tramos lo que por defecto se ve en todo su plano."""
    for o in x.meshes if isinstance(x, Char) else [x]:
        VIS[o.name] = ranges
    return x


def chips(n, *a, **k):
    for o, r in L.chips(SH[n], *a, last=SHOTS[n][1], **k):
        vis(o, r)


def crack(n, *a):
    for o, r in L.crack(SH[n], *a):
        vis(o, r)


def camera(n, keys, interp="BEZIER"):
    return L.camera(n, SHOTS[n][0], keys, interp)


def burst(n, at, f, count=16, speed=.06, up=.05, size=.07, seed=1, mats=("#F7F3E3", "#F2B632"), life=18, bias=(0, 0, 0)):
    """Salpicadura de cubitos (huevo, pelo) en todos los fotogramas; se encogen al final. Para bloques rotos, chips."""
    rnd = random.Random(seed)
    for i in range(count):
        t = mats[i % len(mats)]
        me = bpy.data.meshes.get("bit_" + t)
        if not me:
            b = Build("bit_" + t)
            b.box((-.5, -.5, -.5), (.5, .5, .5), t)
            o = b.done(SH[n])
            o.data.name = "bit_" + t
        else:
            o = bpy.data.objects.new("bit", me)
            SH[n].objects.link(o)
        v = Vector((rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(0, 1))).normalized() * speed * rnd.uniform(.4, 1) + Vector(bias) + Vector((0, 0, up * rnd.uniform(.4, 1)))
        sz, w, end = size * rnd.uniform(.5, 1.2), [rnd.uniform(-20, 20) for _ in range(3)], life - rnd.randrange(5)
        move(o, [(f + k, dict(loc=Vector(at) + v * k - Vector((0, 0, .0045 * k * k)), rot=[a * k for a in w], scale=sz * min(1, (end - k) / 5))) for k in range(end + 1)])
        vis(o, (f, min(f + end, SHOTS[n][1])))


def ch(n, kind, variant=None, loc=(0, 0, 0), rz=0, pitch=0, **pose):
    """Personaje del plano n: player, villager, golem, pig, sheep o chicken."""
    _count[n] = _count.get(n, 0) + 1
    c = Char(kind, f"C{n:02d}.{kind}{_count[n]}", SH[n], variant)
    c.pose(KEY[n], loc, rz, pitch, **pose)
    return c


def it(n, name, loc=(0, 0, 0), size=.4, rot=(0, 0, 0), rel=None):
    o = item(name, SH[n], size, rel)
    o.location, o.rotation_euler = loc, [math.radians(a) for a in rot]
    return o


def cube(n, lo, hi, t, name="cubo"):
    b = Build(name)
    b.cube(0, 0, 0, t)
    o = b.done(SH[n], origin=(.5, .5, .5))
    o.location, o.scale = (Vector(lo) + Vector(hi)) / 2, Vector(hi) - Vector(lo)
    return o


def look(sc, fps=30):
    """Render y color aprobados (30 fps por defecto desde calibración SkitlessQ)."""
    r = sc.render
    r.engine = "BLENDER_EEVEE_NEXT"
    r.resolution_x, r.resolution_y, r.fps = 1080, 1920, fps
    r.use_motion_blur = False
    e = sc.eevee
    e.taa_render_samples, e.use_raytracing, e.use_shadows = 48, True, True
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look = "AgX - Medium High Contrast"
    sc.use_nodes = True
    t = sc.node_tree
    t.nodes.clear()
    N = lambda k, **v: [n := t.nodes.new(k), [setattr(n, a, b) for a, b in v.items()]][0]
    rl, hs, cb, gl, out = N("CompositorNodeRLayers"), N("CompositorNodeHueSat"), N("CompositorNodeColorBalance", correction_method="LIFT_GAMMA_GAIN"), N("CompositorNodeGlare", glare_type="BLOOM"), N("CompositorNodeComposite")
    hs.inputs["Saturation"].default_value = 1.0
    cb.lift, cb.gamma, cb.gain = (1.0, 1.0, 1.02), (1.03, 1.02, 1.0), (1.05, 1.02, .98)
    gl.inputs["Threshold"].default_value, gl.inputs["Strength"].default_value, gl.inputs["Size"].default_value = 1.0, .15, .5
    for a, b in ((rl, hs), (hs, cb), (cb, gl), (gl, out)):
        t.links.new(a.outputs["Image"], b.inputs["Image"])


def prints(sc):
    """Huella de cada plano: cambia si cambia algo que se ve en él. mc_shots.py la usa para volver a renderizar solo eso."""
    num = lambda v: [round(x, 5) for x in v] if hasattr(v, "__len__") and not isinstance(v, str) else round(v, 5) if isinstance(v, float) else str(v)
    curves = lambda x: [(c.data_path, c.array_index, [(num(k.co), k.interpolation) for k in c.keyframe_points], [(m.type, m.frame_step, m.frame_offset, m.frame_start, m.frame_end) for m in c.modifiers if m.type == "STEPPED"]) for c in x.animation_data.action.fcurves] if x and x.animation_data and x.animation_data.action else 0
    tree = lambda t: [curves(t), [(n.type, [num(i.default_value) for i in n.inputs if hasattr(i, "default_value")], n.image.name if getattr(n, "image", None) else 0) for n in t.nodes]] if t else 0

    @functools.lru_cache(None)
    def mat(m):
        return repr((m.name, tree(m.node_tree)))

    @functools.lru_cache(None)
    def mesh(me):
        uv = np.zeros(len(me.loops) * 2, np.float32)
        if me.uv_layers:
            me.uv_layers[0].data.foreach_get("uv", uv)
        co = np.zeros(len(me.vertices) * 3, np.float32)
        me.vertices.foreach_get("co", co)
        return hashlib.md5(co.round(5).tobytes() + uv.round(5).tobytes()).hexdigest()

    @functools.lru_cache(None)
    def rep(o):
        d = o.data
        own = [o.name, [num(r) for r in o.matrix_basis], [num(r) for r in o.matrix_parent_inverse], curves(o), curves(d), [mat(s.material) for s in o.material_slots if s.material]]
        if o.type == "MESH":
            own.append(mesh(d))
        elif o.type == "LIGHT":
            own.append([d.type, d.energy, num(d.color), getattr(d, "size", 0), getattr(d, "spot_size", 0)])
        elif o.type == "CAMERA":
            own.append([d.lens, d.clip_start])
        own += [rep(x) for x in [o.parent] + [m.object for m in o.modifiers if getattr(m, "object", None)] if x]
        if o.instance_collection:
            own += [rep(x) for x in o.instance_collection.objects]
        return hashlib.md5(repr(own).encode()).hexdigest()

    def seen(o, a, b):
        ad = o.animation_data
        c = next((c for c in ad.action.fcurves if c.data_path == "hide_render"), None) if ad and ad.action else None
        return any(c.evaluate(f) < .5 for f in range(a, b + 1)) if c else not o.hide_render

    def code(p):
        """Código de la librería sin comentarios ni docstrings: documentarla no obliga a repetir planos."""
        t = ast.parse((Path(__file__).parent / p).read_text(encoding="utf-8"))
        for x in ast.walk(t):
            if isinstance(x, (ast.Module, ast.FunctionDef, ast.ClassDef)) and x.body and isinstance(x.body[0], ast.Expr) and isinstance(x.body[0].value, ast.Constant):
                x.body = x.body[1:]
        return ast.dump(t)

    common = hashlib.md5(repr((code("mc_lib.py"), code("mc_episode.py"), tree(sc.world.node_tree), tree(sc.node_tree))).encode()).hexdigest()
    cams = {m.camera: m.name for m in sc.timeline_markers}
    out = {}
    for n, (a, b) in SHOTS.items():
        rs = sorted(rep(o) for o in sc.objects if (cams.get(o) == f"{n:02d}" if o.type == "CAMERA" else o.type in ("MESH", "LIGHT") or o.instance_collection) and seen(o, a, b))
        out[n] = hashlib.md5((common + repr((a, b, rs))).encode()).hexdigest()
    return out


def finish(script):
    """Cierra la escena: visibilidad por plano, render, archivo empacado y planos.json."""
    sc = bpy.context.scene
    for n, r in SHOTS.items():
        for o in list(SH[n].objects):
            if o.type != "EMPTY" or o.instance_type == "COLLECTION":
                only(o, *VIS.get(o.name, [r]))
    look(sc)
    sc.frame_start, sc.frame_end = 1, max(b for a, b in SHOTS.values())
    for l in list(bpy.data.libraries):
        if not l.users_id:
            bpy.data.libraries.remove(l)
    here = Path(script).resolve().parent
    out = Path(sys.argv[sys.argv.index("--") + 1]) if "--" in sys.argv else here / f"{here.parent.name}.blend"
    huella = prints(sc)
    out.with_name("planos.json").write_text(json.dumps({n: [*SHOTS[n], KEY[n], huella[n]] for n in SHOTS}), encoding="utf-8")
    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=str(out), compress=True)
    loose = [i.name for i in bpy.data.images if i.source == "FILE" and not i.packed_file]
    print("I| guardado", out.name, len(bpy.data.objects), "objetos", f"SIN EMPACAR {loose}" if loose or bpy.data.libraries else "")
