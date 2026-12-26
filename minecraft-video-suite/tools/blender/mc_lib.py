"""Piezas de Blender para episodios de Minecraft: bloques, personajes rígidos, cielo, bruma, grietas y partículas.

Los episodios la usan a través de mc_moves y mc_episode. Catálogo: docs/PIEZAS.md.
"""
import bpy, os, math, random
from mathutils import Vector, Matrix, Euler
import numpy as np

W = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))).replace("\\", "/") + "/"
TX = W + "assets/texturepacks/BareBones/assets/minecraft/textures/"
RIGS = os.environ["APPDATA"] + "/Blender Foundation/Blender/4.5/scripts/addons/MCprep_addon/MCprep_resources/rigs/"
PLAYER = W + "assets/rigs/Simple Rig - Boxscape-TheDuckCow.blend"
CIELO = W + "assets/worlds/cielo.blend"
GRASS, LEAF = (0x7F, 0xC2, 0x45), (0x5F, 0xA8, 0x2C)


def pixels(path):
    im = bpy.data.images.load(path, check_existing=True)
    w, h = im.size
    a = np.array(im.pixels[:], dtype=np.float32).reshape(h, w, 4)
    return a[::-1].copy()


def save_img(name, a):
    old = bpy.data.images.get(name)
    if old:
        bpy.data.images.remove(old)
    h, w = a.shape[:2]
    im = bpy.data.images.new(name, w, h, alpha=True)
    im.pixels = a[::-1].astype(np.float32).ravel().tolist()
    im.pack()
    return im


def over(a, b):
    k = b[..., 3:4]
    out = a.copy()
    out[..., :3] = a[..., :3] * (1 - k) + b[..., :3] * k
    out[..., 3:4] = np.maximum(a[..., 3:4], k)
    return out


def tint(a, rgb):
    a = a.copy()
    a[..., :3] *= np.array(rgb, dtype=np.float32) / 255
    return a


def material(name, image, alpha=False, emit=0.0):
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    p = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    p.inputs["Roughness"].default_value = 1
    p.inputs["Specular IOR Level"].default_value = 0
    t = nt.nodes.new("ShaderNodeTexImage")
    t.image = image
    t.interpolation = "Closest"
    nt.links.new(t.outputs["Color"], p.inputs["Base Color"])
    if alpha:
        nt.links.new(t.outputs["Alpha"], p.inputs["Alpha"])
        m.surface_render_method = "DITHERED"
    if emit:
        nt.links.new(t.outputs["Color"], p.inputs["Emission Color"])
        p.inputs["Emission Strength"].default_value = emit
    haze(nt, p)
    return m


HAZE = dict(start=24, end=110, most=.6, color=(.5, 1.25, 1.75, 1))


def haze(nt, shader):
    """Bruma de distancia; empieza a 24 m, así que no toca personajes ni la sala."""
    cam, rng, em, mix = (nt.nodes.new("ShaderNode" + k) for k in ("CameraData", "MapRange", "Emission", "MixShader"))
    for k, v in (("From Min", HAZE["start"]), ("From Max", HAZE["end"]), ("To Max", HAZE["most"])):
        rng.inputs[k].default_value = v
    em.inputs["Color"].default_value = HAZE["color"]
    out = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL")
    nt.links.new(cam.outputs["View Distance"], rng.inputs["Value"])
    nt.links.new(rng.outputs["Result"], mix.inputs[0])
    nt.links.new(shader.outputs[0], mix.inputs[1])
    nt.links.new(em.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs["Surface"])


def tex(rel):
    im = bpy.data.images.load(TX + rel + ".png", check_existing=True)
    if not im.packed_file:
        im.pack()
    return im


def block_mat(rel):
    n = "b_" + rel.split("/")[-1]
    if n in bpy.data.materials:
        return bpy.data.materials[n]
    if rel[0] == "#":
        c = np.ones((1, 1, 4), np.float32)
        c[0, 0, :3] = [int(rel[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        return material(n, save_img(n, c))
    if rel == "grass_top":
        return material(n, save_img("grass_top", tint(pixels(TX + "block/grass_block_top.png"), GRASS)))
    if rel == "grass_side":
        s = pixels(TX + "block/grass_block_side.png")
        return material(n, save_img("grass_side", over(s, tint(pixels(TX + "block/grass_block_side_overlay.png"), GRASS))))
    if rel in ("oak_leaves", "vine", "short_grass"):
        return material(n, save_img(rel, tint(pixels(TX + f"block/{rel}.png"), LEAF if rel != "short_grass" else GRASS)), alpha=rel != "oak_leaves")
    if rel == "glass_lit":
        a = pixels(TX + "block/glass.png")
        bg = np.ones_like(a)
        bg[..., :3] = (.55, .72, .86)
        return material(n, save_img(n, over(bg, a)))
    if rel == "water":
        return block_mat("#3F76E4")
    alpha = rel in ("cobweb", "iron_bars", "poppy", "dandelion", "wheat_stage7", "torch", "glass", "spruce_door_top", "spruce_door_bottom")
    return material(n, tex("block/" + rel), alpha=alpha, emit=6 if rel in ("glowstone", "sea_lantern", "shroomlight") else 0)


FACES = {
    "grass": ("grass_top", "grass_side", "dirt"), "path": ("dirt_path_top", "dirt_path_side", "dirt"),
    "log": ("oak_log_top", "oak_log", "oak_log_top"), "slog": ("spruce_log_top", "spruce_log", "spruce_log_top"),
    "leaves": ("oak_leaves",) * 3, "hay": ("hay_block_top", "hay_block_side", "hay_block_top"),
    "farmland": ("farmland", "dirt", "dirt"),
    "table": ("crafting_table_top", "crafting_table_front", "oak_planks"),
}
DIRS = [((0, 0, 1), 0), ((0, 0, -1), 2), ((1, 0, 0), 1), ((-1, 0, 0), 1), ((0, 1, 0), 1), ((0, -1, 0), 1)]


class Build:
    """Malla única de bloques: cubos con caras ocultas eliminadas y cajas libres."""

    def __init__(self, name):
        self.name, self.c, self.v, self.f = name, {}, [], []

    def cube(self, x, y, z, t):
        self.c[(x, y, z)] = t

    def fill(self, x0, x1, y0, y1, z0, z1, t):
        for x in range(x0, x1 + 1):
            for y in range(y0, y1 + 1):
                for z in range(z0, z1 + 1):
                    self.c[(x, y, z)] = t

    def _face(self, lo, hi, d, tname):
        ax = next(i for i in range(3) if d[i])
        p = hi[ax] if d[ax] > 0 else lo[ax]
        u, w = [(1, 2), (0, 2), (0, 1)][ax]
        pts = [(lo[u], lo[w]), (hi[u], lo[w]), (hi[u], hi[w]), (lo[u], hi[w])]
        co = []
        for a, b in pts:
            q = [0, 0, 0]
            q[ax], q[u], q[w] = p, a, b
            co.append(tuple(q))
        flip = (d[ax] > 0) == (ax == 1)
        uv = [(a, b) for a, b in pts]
        if flip:
            co, uv = co[::-1], uv[::-1]
        i = len(self.v)
        self.v += co
        self.f.append(((i, i + 1, i + 2, i + 3), uv, tname))

    def box(self, lo, hi, t):
        n = FACES.get(t, (t,) * 3)
        for d, k in DIRS:
            self._face(lo, hi, d, n[k])

    def cross(self, x, y, z, rel, s=0.85):
        for dx, dy in ((.35, .35), (.35, -.35)):
            i = len(self.v)
            self.v += [(x - dx * s, y - dy * s, z), (x + dx * s, y + dy * s, z), (x + dx * s, y + dy * s, z + s), (x - dx * s, y - dy * s, z + s)]
            self.f.append(((i, i + 1, i + 2, i + 3), [(0, 0), (1, 0), (1, 1), (0, 1)], rel))

    def quad(self, pts, rel):
        i = len(self.v)
        self.v += pts
        self.f.append(((i, i + 1, i + 2, i + 3), [(0, 0), (1, 0), (1, 1), (0, 1)], rel))

    def done(self, col, loc=(0, 0, 0), origin=(0, 0, 0)):
        for (x, y, z), t in self.c.items():
            n = FACES.get(t, (t,) * 3)
            for d, k in DIRS:
                if (x + d[0], y + d[1], z + d[2]) not in self.c:
                    self._face((x, y, z), (x + 1, y + 1, z + 1), d, n[k])
        me = bpy.data.meshes.new(self.name)
        o0 = Vector(origin)
        me.from_pydata([Vector(v) - o0 for v in self.v], [], [f[0] for f in self.f])
        names = sorted({f[2] for f in self.f})
        for n in names:
            me.materials.append(block_mat(n))
        uvl = me.uv_layers.new(name="UVMap")
        for poly, f in zip(me.polygons, self.f):
            poly.material_index = names.index(f[2])
            for li, uv in zip(poly.loop_indices, f[1]):
                uvl.data[li].uv = uv
        me.update()
        ob = bpy.data.objects.new(self.name, me)
        ob.location = Vector(loc) + o0
        col.objects.link(ob)
        return ob


def item(name, col, size=0.5, rel=None):
    """Ítem de 16x16 con volumen, como el que sostiene el jugador."""
    mn = "item_" + name
    me = bpy.data.meshes.get(mn)
    if not me:
        im = tex(rel or "item/" + name)
        a = pixels(bpy.path.abspath(im.filepath))
        h, w = a.shape[:2]
        on = a[..., 3] > 0.5
        V, F, U = [], [], []
        for y in range(h):
            for x in range(w):
                if not on[y, x]:
                    continue
                lo = Vector((x / w - .5, -.5 / w, .5 - (y + 1) / h))
                hi = Vector(((x + 1) / w - .5, .5 / w, .5 - y / h))
                uv = ((x + .5) / w, 1 - (y + .5) / h)
                for d, q in [((0, -1, 0), None), ((0, 1, 0), None), ((1, 0, 0), (y, x + 1)), ((-1, 0, 0), (y, x - 1)), ((0, 0, 1), (y - 1, x)), ((0, 0, -1), (y + 1, x))]:
                    if q and 0 <= q[0] < h and 0 <= q[1] < w and on[q]:
                        continue
                    b = Build("t")
                    b._face(lo, hi, d, "x")
                    i = len(V)
                    V += b.v
                    F.append((i, i + 1, i + 2, i + 3))
                    U.append(uv)
        me = bpy.data.meshes.new(mn)
        me.from_pydata(V, [], F)
        me.materials.append(material(mn, im))
        l = me.uv_layers.new(name="UVMap")
        for p, uv in zip(me.polygons, U):
            for li in p.loop_indices:
                l.data[li].uv = uv
    o = bpy.data.objects.new(name, me)
    o.scale = (size,) * 3
    col.objects.link(o)
    return o


P, P_GOLEM = 0.065, 0.068
BOXED = {
    "pig.Head": ("Head", [((-4, -4, -4), (8, 8, 8), (0, 0)), ((-2, -5, -3), (4, 1, 3), (16, 16))]),
    "villager.Head.Square": ("Head.001", [((-4, -4, 24), (8, 8, 10), (0, 0))]),
    "villager.nose": ("Head.001", [((-1, -6, 23), (2, 2, 4), (24, 0))]),
    "villager.Left Arm": ("LeftArm", [((4, -2, 16), (4, 4, 8), (44, 22)), ((4, -2, 12), (4, 4, 4), (40, 38))]),
    "villager.Right arm": ("RightArm", [((-8, -2, 16), (4, 4, 8), (44, 22)), ((-8, -2, 12), (4, 4, 4), (40, 38))]),
    "iron_golem.head": ("Head", [((-4, -6.5, 33), (8, 8, 10), (0, 0)), ((-1, -8.5, 32), (2, 2, 4), (24, 0))]),
    "iron_golem.torso": ("Body:Upper", [((-9, -5, 21), (18, 11, 12), (0, 40)), ((-4.5, -2, 16), (9, 6, 5), (0, 70))]),
    "iron_golem.arminner": ("Arm-R", [((-13, -2, 3.5), (4, 6, 30), (60, 21))]),
    "iron_golem.arminner.001": ("Arm-L", [((9, -2, 3.5), (4, 6, 30), (60, 58))]),
    "iron_golem.legpiece": ("Leg-L", [((1.5, -2, 0), (6, 5, 16), (60, 0))]),
    "iron_golem.legpiece.003": ("Leg-R", [((-7.5, -2, 0), (6, 5, 16), (37, 0))]),
}


def rigid(o):
    """Cada extremidad y el torso quedan como bloques: un vértice, un hueso, sin codo, rodilla ni cintura."""
    names = {g.index: g.name for g in o.vertex_groups}
    owner = [max(v.groups, key=lambda g: g.weight).group for v in o.data.vertices]
    o.vertex_groups.clear()
    for i, g in enumerate(owner):
        n = names[g].replace(":Lower", ":Upper").replace("Chest", "Body")
        (o.vertex_groups.get(n) or o.vertex_groups.new(name=n)).add([i], 1, "REPLACE")


def java_box(name, parts, M, tw=64, th=64, px=P):
    """Cajas con el reparto UV de los modelos Java; frente hacia -Y."""
    V, F, U = [], [], []
    for (x, y, z), (w, d, h), (u, v) in parts:
        X, Y, Z = x + w, y + d, z + h
        for pts, (a, b, c, e) in [
            ([(x, y, z), (X, y, z), (X, y, Z), (x, y, Z)], (u + d, v + d, w, h)),
            ([(X, Y, z), (x, Y, z), (x, Y, Z), (X, Y, Z)], (u + 2 * d + w, v + d, w, h)),
            ([(x, Y, z), (x, y, z), (x, y, Z), (x, Y, Z)], (u, v + d, d, h)),
            ([(X, y, z), (X, Y, z), (X, Y, Z), (X, y, Z)], (u + d + w, v + d, d, h)),
            ([(x, y, Z), (X, y, Z), (X, Y, Z), (x, Y, Z)], (u + d, v, w, d)),
            ([(x, Y, z), (X, Y, z), (X, y, z), (x, y, z)], (u + d + w, v, w, d)),
        ]:
            i = len(V)
            V += [M @ (Vector(q) * px) for q in pts]
            F.append((i, i + 1, i + 2, i + 3))
            U += [(a / tw, 1 - (b + e) / th), ((a + c) / tw, 1 - (b + e) / th), ((a + c) / tw, 1 - b / th), (a / tw, 1 - b / th)]
    me = bpy.data.meshes.new(name)
    me.from_pydata(V, [], F)
    l = me.uv_layers.new(name="UVMap")
    for i, q in enumerate(U):
        l.data[i].uv = q
    return me


_T = {}


def template(kind):
    if kind in _T:
        return _T[kind]
    f, c, hide = {
        "player": (PLAYER, "Simple Player", ()),
        "chicken": (RIGS + "passive/Chicken - Trainguy.blend", "Chicken", ()),
        "sheep": (RIGS + "passive/Sheep - HissingCreeper.blend", "sheep", ()),
        "pig": (RIGS + "passive/pig - Trainguy.blend", "pig", ()),
        "villager": (RIGS + "friendly/villager - Boxscape.blend", "Villager", ("Eyebrows", "EyeWhites", "MouthInsides", "Pupils", "Teeth", "Tongue")),
        "golem": (RIGS + "friendly/Iron Golem - Trainguy.blend", "Iron Golem", ("eye", "finger", "armpiece", "nose", "lower", "legpiece.001", "legpiece.002")),
    }[kind]
    with bpy.data.libraries.load(f) as (a, b):
        b.collections = [c]
    col = b.collections[0]
    objs = [o for o in col.all_objects if not any(h in o.name for h in hide)]
    for o in objs:
        o.animation_data_clear()
        for m in list(o.modifiers):
            if m.type == "SUBSURF":
                if kind in ("chicken", "villager") or (kind == "pig"):
                    m.subdivision_type = "SIMPLE"
                m.levels = m.render_levels = 1
            if m.type in ("UV_PROJECT", "LATTICE", "HOOK"):
                o.modifiers.remove(m)
        if o.name == "villager.Torso":
            m = o.modifiers.new("Armature", "ARMATURE")
            m.object = next(a for a in objs if a.type == "ARMATURE")
            o.modifiers.move(len(o.modifiers) - 1, 0)
        if o.name in BOXED:
            bone, parts = BOXED[o.name]
            mat = o.data.materials[0]
            for m in list(o.modifiers):
                if m.type != "ARMATURE":
                    o.modifiers.remove(m)
            if kind == "pig":
                o.data = java_box(o.name, parts, Matrix(), 64, 32, .25)
            else:
                arm = next(a for a in objs if a.type == "ARMATURE")
                M = (arm.matrix_basis @ o.matrix_parent_inverse @ o.matrix_basis).inverted()
                o.data = java_box(o.name, parts, M, 128, 128, P_GOLEM) if kind == "golem" else java_box(o.name, parts, M)
            o.data.materials.append(mat)
            o.vertex_groups.clear()
            o.vertex_groups.new(name=bone).add(range(len(o.data.vertices)), 1, "REPLACE")
        elif kind == "player" and o.type == "MESH":
            rigid(o)
        if o.type == "ARMATURE":
            for pb in o.pose.bones:
                if kind == "golem" or kind in ("villager", "player") and "Arm" in pb.name:
                    for c in list(pb.constraints):
                        pb.constraints.remove(c)
                pb.matrix_basis = Matrix()
    _T[kind] = objs
    return objs


def skin(kind, variant=None):
    n = f"skin_{kind}_{variant or 'base'}"
    if n in bpy.data.materials:
        return bpy.data.materials[n]
    e = TX + "entity/"
    if kind == "player":
        a = pixels(e + f"player/wide/{'alex' if variant == 'alex' else 'steve'}.png")
        if variant == "bald":
            hd = a[:16, :32]
            sk = a[4, 20].copy()
            brown = (hd[..., 0] < .5) & (hd[..., 2] < .25) & (hd[..., 3] > .5)
            brown[12:, 8:16] = False
            hd[brown] = sk
        im = save_img(n, a)
    elif kind == "villager":
        a = over(pixels(e + "villager/villager.png"), pixels(e + "villager/type/plains.png"))
        if variant:
            a = over(a, pixels(e + f"villager/profession/{variant}.png"))
        im = save_img(n, a)
    else:
        im = tex({"chicken": "entity/chicken", "pig": "entity/pig/pig", "sheep": "entity/sheep/sheep", "sheep_fur": "entity/sheep/sheep_fur", "golem": "entity/iron_golem/iron_golem"}[kind if not variant else kind + "_" + variant])
    return material(n, im, alpha=True)


class Char:
    def __init__(self, kind, name, col, variant=None):
        self.kind, self.name = kind, name
        mp = {}
        for o in template(kind):
            n = o.copy()
            n.name = f"{name}.{o.name}"
            if o.type == "MESH":
                n.data = o.data
            mp[o] = n
            col.objects.link(n)
        for o, n in mp.items():
            if o.parent in mp:
                inv = o.matrix_parent_inverse.copy()
                n.parent = mp[o.parent]
                n.parent_type, n.parent_bone = o.parent_type, o.parent_bone
                n.matrix_parent_inverse = inv
            for m in n.modifiers:
                if hasattr(m, "object") and m.object in mp:
                    m.object = mp[m.object]
            if n.type == "MESH":
                if o.data.shape_keys:
                    n.data = o.data.copy()
                for s, m0 in zip(n.material_slots, o.data.materials):
                    s.link = "OBJECT"
                    s.material = skin(kind, "fur" if m0.name.startswith("sheep_fur") else variant)
        self.arm = next(n for n in mp.values() if n.type == "ARMATURE")
        self.meshes = [n for n in mp.values() if n.type == "MESH"]
        self.root = bpy.data.objects.new(name, None)
        self.root.rotation_mode = "XYZ"
        self.root.scale = (SCALE.get(kind, 1),) * 3
        col.objects.link(self.root)
        self.arm.parent = self.root
        self.base = self.arm.matrix_basis.to_quaternion().to_matrix()

    def cross_arms(self):
        """Brazos cruzados del aldeano de Java, con la misma textura."""
        o = next(m for m in self.meshes if "Left Arm" in m.name)
        extra = next(m for m in self.meshes if "Right arm" in m.name)
        mat = o.material_slots[0].material
        fold = Matrix.Translation(Vector((0, -1, 21)) * P) @ Matrix.Rotation(-.75, 4, "X")
        M = (self.arm.matrix_basis @ o.matrix_parent_inverse @ o.matrix_basis).inverted() @ fold
        o.data = java_box("brazos_cruzados", [((-8, -2, -6), (4, 4, 8), (44, 22)), ((4, -2, -6), (4, 4, 8), (44, 22)), ((-4, -2, -6), (8, 4, 4), (40, 38))], M)
        o.data.materials.append(mat)
        o.material_slots[0].link = "OBJECT"
        o.material_slots[0].material = mat
        o.vertex_groups.clear()
        o.vertex_groups.new(name="LeftArm").add(range(len(o.data.vertices)), 1, "REPLACE")
        self.meshes.remove(extra)
        bpy.data.objects.remove(extra)

    def pose(self, f, loc=None, rz=None, pitch=None, reset=True, **bones):
        r = self.root
        if loc is not None:
            r.location = loc
        if rz is not None:
            r.rotation_euler.z = math.radians(rz)
        if pitch is not None:
            r.rotation_euler.x = math.radians(pitch)
        r.keyframe_insert("location", frame=f)
        r.keyframe_insert("rotation_euler", frame=f)
        used = set()
        for k, v in bones.items():
            for bn in ALIAS[self.kind][k]:
                self._bone(f, bn, v)
                used.add(bn)
        if reset:
            for bl in ALIAS[self.kind].values():
                for bn in bl:
                    if bn not in used:
                        self._bone(f, bn, (0, 0, 0))

    def _bone(self, f, bn, v):
        pb = self.arm.pose.bones[bn]
        pb.rotation_mode = "QUATERNION"
        R = (self.base @ self.arm.data.bones[bn].matrix_local.to_3x3())
        Q = Euler([math.radians(a) for a in v[:3]], "XYZ").to_matrix()
        q = (R.inverted() @ Q @ R).to_quaternion()
        q.make_compatible(pb.rotation_quaternion)
        pb.rotation_quaternion = q
        pb.location = R.inverted() @ (Vector(v[3:6]) / self.arm.scale.x) if len(v) > 3 else (0, 0, 0)
        pb.keyframe_insert("rotation_quaternion", frame=f)
        pb.keyframe_insert("location", frame=f)

    def play(self, keys, cad=((1, 949, 2),), body=None):
        """Poses clave que heredan lo que no cambian; cad = tramos (inicio, fin, hold) con el modificador Stepped."""
        self.root.animation_data_clear()
        self.arm.animation_data_clear()
        cur = {}
        for f, k in keys:
            cur.update(k)
            self.pose(f, **cur)
        set_cadence(self.arm.animation_data.action, cad)
        set_cadence(self.root.animation_data.action, body or cad)
        return self

    def hold(self, ob, bone, offset, rot=(0, 0, 0)):
        """Ata un objeto a un hueso; offset y rot en ejes del personaje desde el extremo del hueso."""
        b = self.arm.data.bones[bone]
        ob.parent, ob.parent_type, ob.parent_bone = self.arm, "BONE", bone
        R = (self.base @ b.matrix_local.to_3x3()).to_4x4()
        s = self.arm.scale.x
        T = Matrix.Translation(Vector(offset) / s) @ Euler([math.radians(a) for a in rot]).to_matrix().to_4x4()
        sc = ob.scale.copy()
        ob.matrix_basis = R.inverted() @ T @ Matrix.Diagonal((*(sc / s), 1))
        ob.matrix_parent_inverse = Matrix()

    def show(self, f, on):
        for m in self.meshes:
            m.hide_render = m.hide_viewport = not on
            m.keyframe_insert("hide_render", frame=f)
            m.keyframe_insert("hide_viewport", frame=f)


def set_cadence(action, segments):
    for fc in action.fcurves:
        for a, b, hold in segments:
            if hold < 2:
                continue
            m = fc.modifiers.new("STEPPED")
            m.frame_step, m.frame_offset = hold, a
            m.use_frame_start = m.use_frame_end = True
            m.frame_end = b
            m.frame_start = a


def walk(f0, f1, period, a, b, amp=28, bob=.04, arms=True, **base):
    """Ciclo de caminata de a hasta b: contacto, paso, contacto, paso."""
    a, b, out, q, i = Vector(a), Vector(b), [], period / 4, 0
    while f0 + i * q <= f1 + .01:
        t = i * q / (f1 - f0)
        w = (1, 0, -1, 0)[i % 4] * amp
        k = dict(base, loc=a.lerp(b, t) + Vector((0, 0, bob if i % 2 else 0)), ll=(-w, 0, 0), lr=(w, 0, 0))
        if arms:
            k.update(al=(w * .8, -6, 0), ar=(-w * .8, 6, 0))
        out.append((round(f0 + i * q), k))
        i += 1
    return out


def move(ob, keys, interp="LINEAR"):
    """keys = (frame, dict(loc, rot en grados, scale))."""
    ob.rotation_mode = "XYZ"
    for f, k in keys:
        if "loc" in k:
            ob.location = k["loc"]
            ob.keyframe_insert("location", frame=f)
        if "rot" in k:
            ob.rotation_euler = [math.radians(v) for v in k["rot"]]
            ob.keyframe_insert("rotation_euler", frame=f)
        if "scale" in k:
            v = k["scale"]
            ob.scale = v if hasattr(v, "__len__") else (v,) * 3
            ob.keyframe_insert("scale", frame=f)
    for fc in ob.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = interp
    return ob


def arc(ob, f0, f1, a, b, h, spin=(0, 0, 0)):
    """Vuelo parabólico en todos los fotogramas."""
    a, b, n = Vector(a), Vector(b), f1 - f0
    return move(ob, [(f0 + i, dict(loc=a.lerp(b, i / n) + Vector((0, 0, 4 * h * i / n * (1 - i / n))), rot=[s * i for s in spin])) for i in range(n + 1)])


SCALE = {"player": .9375, "villager": .9, "chicken": .85, "golem": 1 / 16 / P_GOLEM}
ALIAS = {
    "player": {"head": ["Head"], "al": ["Arm:Left:Upper"], "ar": ["Arm:Right:Upper"], "ll": ["Leg:Left:Upper"], "lr": ["Leg:Right:Upper"]},
    "chicken": {"head": ["Head"], "wl": ["WingL"], "wr": ["WingR"]},
    "sheep": {"head": ["Bone.009"]},
    "pig": {"head": ["Head"]},
    "villager": {"head": ["Head.001"], "al": ["LeftArm"], "ar": ["RightArm"]},
    "golem": {"head": ["Head"], "al": ["Arm-L"], "ar": ["Arm-R"], "ll": ["Leg-L"], "lr": ["Leg-R"]},
}


def boat(col, name="boat"):
    """Bote de roble con el modelo de Java: largo en X, proa hacia -X."""
    mat = material("boat", tex("entity/boat/oak"))
    k = 1 / 16
    R = lambda a, ax: Matrix.Rotation(math.radians(a), 4, ax)
    T = lambda x, y, z: Matrix.Translation(Vector((x, y, z)) * k)
    hull = [([((-14, -1.5, -8), (28, 3, 16), (0, 0))], T(0, 0, 1.5) @ R(-90, "X")),
            ([((-14, -1, 0), (28, 2, 6), (0, 35))], T(0, -9, 3)),
            ([((-14, -1, 0), (28, 2, 6), (0, 43))], T(0, 9, 3) @ R(180, "Z")),
            ([((-9, -1, 0), (18, 2, 6), (0, 19))], T(15, 0, 3) @ R(90, "Z")),
            ([((-8, -1, 0), (16, 2, 6), (0, 27))], T(-15, 0, 3) @ R(-90, "Z"))]
    root = bpy.data.objects.new(name, None)
    col.objects.link(root)

    def part(n, parts, M):
        me = java_box(n, parts, M, 128, 64, k)
        me.materials.append(mat)
        o = bpy.data.objects.new(n, me)
        o.parent = root
        col.objects.link(o)
        return o
    for i, (p, M) in enumerate(hull):
        part(f"{name}.hull{i}", p, M)
    oars = []
    for sd in (-1, 1):
        o = part(f"{name}.oar{sd}", [((-1, -5, -1), (2, 18, 2), (62, 0)), ((-1, 8, -3), (1, 7, 6), (62, 0))], R(180 if sd < 0 else 0, "Z"))
        o.location = Vector((3, sd * 9, 10)) * k
        oars.append(o)
    return root, oars


def bits(col, at, n=14, spread=.35, seed=1, size=.05, mats=("#F7F3E3", "#F2B632")):
    rnd = random.Random(seed)
    b = Build("bits")
    for i in range(n):
        d = Vector([rnd.gauss(0, 1) for _ in range(3)]).normalized() * spread * rnd.uniform(.35, 1)
        q = Vector(at) + d
        h = size * rnd.uniform(.5, 1.2)
        b.box([c - h / 2 for c in q], [c + h / 2 for c in q], mats[i % len(mats)])
    return b.done(col)


def cam(n, f, loc, target, lens, roll=0):
    c = bpy.data.objects.get(f"CAM_{n:02d}")
    if not c:
        c = bpy.data.objects.new(f"CAM_{n:02d}", bpy.data.cameras.new(f"CAM_{n:02d}"))
        bpy.context.scene.collection.objects.link(c)
        mk = bpy.context.scene.timeline_markers.new(f"{n:02d}", frame=f)
        mk.camera = c
    c.data.lens = lens
    c.data.clip_start, c.data.clip_end = .05, 600
    c.location = loc
    q = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_matrix() @ Matrix.Rotation(math.radians(roll), 3, "Z")
    c.rotation_euler = q.to_euler()
    return c


def key_vis(ob, f, on):
    ob.hide_render = ob.hide_viewport = not on
    ob.keyframe_insert("hide_render", frame=f)
    ob.keyframe_insert("hide_viewport", frame=f)


def only(ob, *ranges):
    key_vis(ob, 1, False)
    for a, b in ranges:
        key_vis(ob, a, True)
        key_vis(ob, b + 1, False)


def chips(col, at, f, mats, count=40, spread=.42, speed=.035, size=.11, seed=1, life=18, bias=(0, 0, 0), last=10 ** 6, facing=(math.pi / 2, 0, 0)):
    """Partículas de bloque como en el juego: planas, de cara a la cámara, con un recorte de la textura y sin encogerse. Devuelve (objeto, tramo visible)."""
    rnd, made = random.Random(seed), []
    for i in range(count):
        t, k = mats[i % len(mats)], rnd.randrange(4)
        name = f"esquirla_{t}_{k}"
        me = bpy.data.meshes.get(name)
        if me:
            o = bpy.data.objects.new(name, me)
            col.objects.link(o)
        else:
            b = Build(name)
            u, v = (k % 2) * .5 + .125, (k // 2) * .5 + .125
            b.v = [(-.5, -.5, 0), (.5, -.5, 0), (.5, .5, 0), (-.5, .5, 0)]
            b.f = [((0, 1, 2, 3), [(u, v), (u + .25, v), (u + .25, v + .25), (u, v + .25)], t)]
            o = b.done(col)
            o.data.name = name
        off = Vector([rnd.uniform(-spread, spread) for _ in range(3)])
        vel = off / spread * speed * rnd.uniform(.4, 1) + Vector(bias) + Vector((0, 0, rnd.uniform(.02, .06)))
        o.scale = (size * rnd.uniform(.6, 1.2),) * 3
        o.rotation_euler = facing
        end = life - rnd.randrange(8)
        low = o.scale.x / 2 + .002 * (i % 9)
        keys = []
        for a in range(end + 1):
            q = Vector(at) + off + vel * a - Vector((0, 0, .0045 * a * a))
            q.z = max(q.z, low)
            keys.append((f + a, dict(loc=q)))
        rot = o.rotation_euler.copy()
        move(o, keys)
        o.rotation_euler = rot
        made.append((o, (f, min(f + end, last))))
    return made


def crack(col, at, a, b):
    """Grietas destroy_stage 0-9 sobre un bloque entre los cuadros a y b, multiplicadas como en el juego; el bloque nunca cambia de tamaño. Devuelve (objeto, tramo visible)."""
    made = []
    for i in range(10):
        fr = [f for f in range(a, b + 1) if (f - a) * 10 // (b - a + 1) == i]
        if not fr:
            continue
        name = f"grieta_{i}"
        c = Build(name)
        c.box((-.003, -.003, -.003), (1.003, 1.003, 1.003), "#FFFFFF")
        o = c.done(col, loc=at)
        m = bpy.data.materials.get(name)
        if not m:
            m = bpy.data.materials.new(name)
            m.use_nodes = True
            m.surface_render_method = "BLENDED"
            nt = m.node_tree
            nt.nodes.clear()
            t, dbl, gam, mix, tr, out = (nt.nodes.new("ShaderNode" + k) for k in ("TexImage", "VectorMath", "Gamma", "Mix", "BsdfTransparent", "OutputMaterial"))
            t.image = tex(f"block/destroy_stage_{i}")
            t.image.colorspace_settings.name = "Non-Color"
            t.interpolation = "Closest"
            dbl.operation = "SCALE"
            dbl.inputs["Scale"].default_value = 2
            gam.inputs["Gamma"].default_value = 2.2
            mix.data_type = "RGBA"
            ca, cb = [x for x in mix.inputs if x.type == "RGBA"]
            ca.default_value = (1, 1, 1, 1)
            nt.links.new(t.outputs["Color"], dbl.inputs[0])
            nt.links.new(dbl.outputs["Vector"], gam.inputs["Color"])
            nt.links.new(t.outputs["Alpha"], mix.inputs[0])
            nt.links.new(gam.outputs["Color"], cb)
            nt.links.new(next(x for x in mix.outputs if x.type == "RGBA"), tr.inputs["Color"])
            nt.links.new(tr.outputs[0], out.inputs["Surface"])
        o.data.materials[0] = m
        o.visible_shadow = False
        made.append((o, (fr[0], fr[-1])))
    return made


def camera(n, start, keys, interp="BEZIER"):
    for f, loc, tgt, lens in keys:
        c = cam(n, start, loc, tgt, lens)
        c.keyframe_insert("location", frame=f)
        c.keyframe_insert("rotation_euler", frame=f)
        c.data.keyframe_insert("lens", frame=f)
    for d in (c, c.data):
        for fc in d.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = interp
    return c


SKY = [(0, (1.6, 2.6, 3.0)), (.07, (1.0, 2.3, 2.7)), (.15, (.25, 1.5, 2.2)), (.25, (0, .72, 1.6)), (.38, (0, .47, 1.15)), (.55, (0, .31, .92))]


def world(sc, outdoor=(1, 10 ** 6), indoor=.22):
    """Dynamic Sky ilumina; la cámara ve un degradado medido en el fotograma de referencia (azul intenso a horizonte claro)."""
    with bpy.data.libraries.load(CIELO) as (a, b):
        b.worlds, b.objects = ["Dynamic_1"], ["SUN"]
    sc.world, sun = b.worlds[0], b.objects[0]
    sc.collection.objects.link(sun)
    nt = sc.world.node_tree
    bg = next(n for n in nt.nodes if n.type == "BACKGROUND")
    st = bg.inputs["Strength"]
    for f, v in ((1, .9), (outdoor[1], .9), (outdoor[1] + 1, indoor)):
        st.default_value = v
        st.keyframe_insert("default_value", frame=f)
    co, sep, ramp, seen, path, mix = (nt.nodes.new("ShaderNode" + k) for k in ("TexCoord", "SeparateXYZ", "ValToRGB", "Background", "LightPath", "MixShader"))
    e = ramp.color_ramp.elements
    while len(e) < len(SKY):
        e.new(1)
    for x, (pos, c) in zip(e, SKY):
        x.position, x.color = pos, [v / 3 for v in c] + [1]
    seen.inputs["Strength"].default_value = 3
    out = next(n for n in nt.nodes if n.type == "OUTPUT_WORLD")
    nt.links.new(co.outputs["Generated"], sep.inputs[0])
    nt.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], seen.inputs["Color"])
    nt.links.new(path.outputs["Is Camera Ray"], mix.inputs[0])
    nt.links.new(bg.outputs[0], mix.inputs[1])
    nt.links.new(seen.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs["Surface"])
    sun.data.energy = 3.4
    only(sun, outdoor)
    only(clouds(sc.collection), outdoor)


def clouds(col):
    rnd = random.Random(11)
    cells, k = set(), 6
    for _ in range(30):
        x, y = rnd.randrange(-30, 30), rnd.randrange(8, 60)
        for _ in range(rnd.choice((1, 2, 3))):
            w, h = rnd.randrange(2, 5), rnd.randrange(1, 4)
            cells |= {(x + i, y + j) for i in range(w) for j in range(h)}
            x, y = x + rnd.choice((-2, 2)), y + rnd.choice((-1, 1))
    b = Build("nubes")
    for x, y in cells:
        b.quad([(x * k, y * k, 40), (x * k, y * k + k, 40), (x * k + k, y * k + k, 40), (x * k + k, y * k, 40)], "#FFFFFF")
    o = b.done(col)
    m = bpy.data.materials.new("nubes")
    m.use_nodes = True
    m.surface_render_method = "BLENDED"
    nt = m.node_tree
    nt.nodes.clear()
    em, tr, mx, out = (nt.nodes.new("ShaderNode" + n) for n in ("Emission", "BsdfTransparent", "MixShader", "OutputMaterial"))
    em.inputs["Color"].default_value, em.inputs["Strength"].default_value = (.45, .85, 1, 1), 2.2
    mx.inputs[0].default_value = .4
    nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs[0])
    o.data.materials[0] = m
    o.visible_shadow = False
    return o


def lamp(col, kind, loc, target, energy, color=(1, 1, 1), size=1, spot=40):
    l = bpy.data.lights.new("luz", kind)
    l.energy, l.color = energy, color
    if kind == "AREA":
        l.size = size
    if kind == "SPOT":
        l.spot_size, l.spot_blend, l.shadow_soft_size = math.radians(spot), .35, .4
    o = bpy.data.objects.new("luz", l)
    o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    col.objects.link(o)
    return o
