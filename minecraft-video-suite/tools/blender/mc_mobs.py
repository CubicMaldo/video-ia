"""Mobs de mods y armadura, con los modelos, texturas y animaciones del propio juego.

    b = mob(4, "blub"); b.play([(1, dict(loc=(0, 0, 0), rz=0)), ...], [(1, 40, 3)])
    b.play(mezcla(viaje, clip("blub", "hopping", 1, 60)), cadencia)      animación del mod encima del recorrido
    armadura(steve, "diamond")                                           casco y pechera

Pose: loc, rz y pitch como en Char.pose; cada hueso por su nombre = (x, y, z[, dx, dy, dz]) en grados y bloques, ejes de Blender,
sobre su postura de reposo; "s_hueso" = escala. Las claves se heredan. Todos miran a -Y. Prueba: python tools/blender/mc_mobs.py
"""
import functools, json, math, re, sys
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[2]
SIFT = RAIZ / "assets/mods/the_sift/assets/the_sift/geckolib"
FUSTE = [("right_front_leg", -7.5, -15, 32, 87), ("right_mid_leg", -7.5, 0, 32, 105), ("right_hind_leg", -7.5, 15, 32, 123), ("left_front_leg", 7.5, -15, 0, 87), ("left_mid_leg", 7.5, 0, 0, 105), ("left_hind_leg", 7.5, 15, 0, 123)]


def _java(nombre, padre, pivote, *cajas):
    """Hueso de un modelo Java (y hacia abajo, suelo en 24) en el formato de GeckoLib. pivote en coordenadas absolutas."""
    x, y, z = pivote
    return dict(name=nombre, parent=padre, pivot=[x, 24 - y, z], cubes=[dict(origin=[x + a, 24 - y - b - h, z + c], size=[w, h, d], uv=uv, inflate=i) for (a, b, c), (w, h, d), uv, i in cajas])


SNIFFER = [  # net.minecraft.client.model.animal.sniffer.SnifferModel, 26.3
    _java("body", None, (0, 5, 0), ((-12.5, -14, -20), (25, 29, 40), (62, 68), 0), ((-12.5, -14, -20), (25, 24, 40), (62, 0), .5), ((-12.5, 12, -20), (25, 0, 40), (87, 68), 0)),
    *[_java(n, None, (x, 15, z), ((-3.5, -1, -4), (7, 10, 8), (u, v), 0)) for n, x, z, u, v in FUSTE],
    _java("head", "body", (0, 11.5, -19.48), ((-6.5, -7.5, -11.5), (13, 18, 11), (8, 15), 0), ((-6.5, 7.5, -11.5), (13, 0, 11), (8, 4), 0)),
    _java("left_ear", "head", (6.51, 4, -23.99), ((0, 0, -3), (1, 19, 7), (2, 0), 0)),
    _java("right_ear", "head", (-6.51, 4, -23.99), ((-1, 0, -3), (1, 19, 7), (48, 0), 0)),
    _java("nose", "head", (0, 7, -30.98), ((-6.5, -2, -9), (13, 2, 9), (10, 45), 0)),
    _java("lower_beak", "head", (0, 14, -31.98), ((-6.5, -7, -8), (13, 12, 9), (10, 57), 0))]


@functools.lru_cache(None)
def modelo(tipo):
    """(huesos, ancho y alto de la textura). El Blub lleva la cabeza partida a la altura de la boca, con la mitad de arriba en el hueso "tapa";
    el Sniffer, el pico partido por la línea pintada, con la mitad de abajo en "mandibula" (x positivo la abre)."""
    if tipo == "sniffer":
        h = [dict(b) for b in SNIFFER]
        c = h[-1]["cubes"][0]
        x, y, z = c["origin"]
        h[-1]["cubes"] = [dict(c, origin=[x, y + 6, z], size=[13, 6, 9], dentro="down")]
        return h + [dict(name="mandibula", parent="lower_beak", pivot=[0, y + 6, z + 9], cubes=[dict(c, size=[13, 6, 9], baja=6, dentro="up")])], 192, 192
    g = json.loads((SIFT / f"models/entity/{tipo}.geo.json").read_text(encoding="utf-8"))["minecraft:geometry"][0]
    h = [dict(b) for b in g["bones"]]
    if tipo == "blub":
        cab = next(b for b in h if b["name"] == "head")
        c = cab["cubes"][0]
        x, y, z = c["origin"]
        cab["cubes"] = [dict(c, size=[10, 2, 10], baja=5, dentro="up")]
        h.insert(h.index(cab) + 1, dict(name="tapa", parent="head", pivot=[0, y + 2, z + 10], cubes=[dict(c, origin=[x, y + 2, z], size=[10, 5, 10], dentro="down")]))
        for b in h:
            if b["name"].endswith("_ear"):
                b["parent"] = "tapa"
    return h, g["description"]["texture_width"], g["description"]["texture_height"]


def caja(c, pivote, tw, th):
    """Caras [(4 puntos, 4 uv, interior)] de un cubo respecto al pivote, en bloques; frente hacia -Y. Sin fondo queda una sola lámina: dos en el mismo sitio parpadean."""
    x, y, z = c["origin"]
    w, h, d = c["size"]
    i, (u, v), b = c.get("inflate", 0), c["uv"], c.get("baja", 0)
    fw, fh, fd = (math.floor(q) for q in (w, h, d))
    lo, hi = [(q - p) / 16 for q, p in zip((x - i, z - i, y - i), (pivote[0], pivote[2], pivote[1]))], [(q - p) / 16 for q, p in zip((x + w + i, z + d + i, y + h + i), (pivote[0], pivote[2], pivote[1]))]
    (a, e, f), (A, E, F) = lo, hi
    out = []
    for lado, pts, (s, t, m, n) in [
            ("north", [(a, e, f), (A, e, f), (A, e, F), (a, e, F)], (u + fd, v + fd + b, fw, fh)), ("south", [(A, E, f), (a, E, f), (a, E, F), (A, E, F)], (u + 2 * fd + fw, v + fd + b, fw, fh)),
            ("right", [(a, E, f), (a, e, f), (a, e, F), (a, E, F)], (u, v + fd + b, fd, fh)), ("left", [(A, e, f), (A, E, f), (A, E, F), (A, e, F)], (u + fd + fw, v + fd + b, fd, fh)),
            ("up", [(a, e, F), (A, e, F), (A, E, F), (a, E, F)], (u + fd, v, fw, fd)), ("down", [(a, E, f), (A, E, f), (A, e, f), (a, e, f)], (u + fd + fw, v, fw, fd))]:
        if c.get("mirror"):
            s, m = s + m, -m
        if m and n and (d or lado != "south"):
            out.append((pts, [(s / tw, 1 - (t + n) / th), ((s + m) / tw, 1 - (t + n) / th), ((s + m) / tw, 1 - t / th), (s / tw, 1 - t / th)], c.get("dentro") == lado))
    return out


@functools.lru_cache(None)
def _clips(tipo):
    return json.loads((SIFT / f"animations/entity/{tipo}.animation.json").read_text(encoding="utf-8"))["animations"]


def _suaviza(nombre, p):
    """Curvas de easings.net con los nombres de GeckoLib."""
    if nombre == "linear" or p in (0, 1):
        return p
    if nombre == "step":
        return 0
    m = re.fullmatch(r"ease(InOut|In|Out)(\w+)", nombre)
    e = dict(Quad=2, Cubic=3, Quart=4, Quint=5)
    f = {"Sine": lambda q: 1 - math.cos(q * math.pi / 2), "Expo": lambda q: 2 ** (10 * q - 10)}.get(m[2]) or (lambda q: q ** e[m[2]])
    return f(p) if m[1] == "In" else 1 - f(1 - p) if m[1] == "Out" else f(2 * p) / 2 if p < .5 else 1 - f(2 - 2 * p) / 2


def _valor(canal, t):
    if not isinstance(canal, dict):
        return np.array(canal if isinstance(canal, list) else [canal] * 3, float)
    if "vector" in canal:
        return np.array(canal["vector"], float)
    ks = sorted((float(k), v if isinstance(v, dict) else dict(vector=v)) for k, v in canal.items())
    ant = ks[0]
    for k in ks:
        if k[0] >= t:
            p = 1 if k[0] == ant[0] else (t - ant[0]) / (k[0] - ant[0])
            p = _suaviza(k[1].get("easing", "linear"), p)
            a, b = (np.array(q.get("vector", q.get("post")), float) for q in (ant[1], k[1]))
            return a + (b - a) * p
        ant = k
    return np.array(ant[1].get("vector", ant[1].get("post")), float)


def clip(tipo, nombre, f0, f1, vel=1, desde=0, fps=30):
    """Animación del mod, un cuadro por clave, de f0 a f1; en bucle si dura menos. vel = velocidad; desde = segundo en que empieza."""
    a, out = _clips(tipo)[nombre], []
    largo = a.get("animation_length", 1)
    for f in range(f0, f1 + 1):
        t = desde + (f - f0) / fps * vel
        t = t % largo if a.get("loop") is True else min(t, largo)
        k = {}
        for h, c in a["bones"].items():
            r, p = (_valor(c.get(q, [0, 0, 0]), t) for q in ("rotation", "position"))
            k[h] = (r[0], r[2], -r[1], p[0] / 16, p[2] / 16, p[1] / 16)
            if "scale" in c:
                s = _valor(c["scale"], t)
                k["s_" + h] = (s[0], s[2], s[1])
        out.append((f, k))
    return out


def mezcla(*listas):
    """Une listas de claves por cuadro; en un mismo cuadro manda la última."""
    out = {}
    for l in listas:
        for f, k in l:
            out.setdefault(f, {}).update(k)
    return sorted(out.items())


class Mob:
    def __init__(self, tipo, nombre, col, imagen, brillo=0):
        import bpy
        import mc_lib as L
        huesos, tw, th = modelo(tipo)
        self.tipo, self.name, self.huesos, self.reposo, self.meshes = tipo, nombre, {}, {}, []
        mat = L.material("mob_" + imagen.name, imagen, alpha=True, emit=brillo)
        self.root = bpy.data.objects.new(nombre, None)
        col.objects.link(self.root)
        pivotes = {b["name"]: b.get("pivot", [0, 0, 0]) for b in huesos}
        for b in huesos:
            caras = [c for q in b.get("cubes", []) for c in caja(q, b["pivot"], tw, th)]
            me = None
            if caras:
                me = bpy.data.meshes.new(f"{tipo}.{b['name']}")
                me.from_pydata([p for c in caras for p in c[0]], [], [tuple(range(i * 4, i * 4 + 4)) for i in range(len(caras))])
                for d, uv in zip(me.uv_layers.new(name="UVMap").data, [q for c in caras for q in c[1]]):
                    d.uv = uv
                me.materials.append(mat)
                if any(c[2] for c in caras):
                    me.materials.append(L.block_mat("#2A1245"))
                    for p, c in zip(me.polygons, caras):
                        p.material_index = int(c[2])
            o = bpy.data.objects.new(f"{nombre}.{b['name']}", me)
            col.objects.link(o)
            o.parent = self.huesos.get(b.get("parent"), self.root)
            p, q = b["pivot"], pivotes.get(b.get("parent"), [0, 0, 0])
            r = b.get("rotation", [0, 0, 0])
            self.reposo[b["name"]] = (np.array([p[0] - q[0], p[2] - q[2], p[1] - q[1]]) / 16, np.array([r[0], r[2], -r[1]], float))
            self.huesos[b["name"]] = o
            o.rotation_mode = "XZY"
            if me:
                self.meshes.append(o)
        self.pose()

    def pose(self, f=None, loc=None, rz=None, pitch=None, roll=None, talla=None, **huesos):
        r = self.root
        if loc is not None:
            r.location = loc
        if talla:
            r.scale = (talla,) * 3
        for i, a in ((0, pitch), (1, roll), (2, rz)):
            if a is not None:
                r.rotation_euler[i] = math.radians(a)
        for n, o in self.huesos.items():
            v, (p, q) = tuple(huesos.get(n, (0, 0, 0))), self.reposo[n]
            o.rotation_euler = [math.radians(a) for a in q + v[:3]]
            o.location = p + (v[3:6] if len(v) > 3 else (0, 0, 0))
            o.scale = huesos.get("s_" + n, (1, 1, 1))
        if f is not None:
            for o in (r, *self.huesos.values()):
                for c in ("location", "rotation_euler", "scale"):
                    o.keyframe_insert(c, frame=f)

    def play(self, keys, cad=((1, 10 ** 4, 3),)):
        import mc_lib as L
        cur = {}
        for f, k in keys:
            cur.update(k)
            self.pose(f, **cur)
        for o in (self.root, *self.huesos.values()):
            for c in o.animation_data.action.fcurves:
                for k in c.keyframe_points:
                    k.interpolation = "LINEAR"
            L.set_cadence(o.animation_data.action, cad)
        return self


def _viva(im, k=1.55):
    """Copia con más saturación: el color aprobado de la suite apaga los azules claros y el Blub salía gris."""
    import bpy
    import mc_lib as L
    n = f"{im.name}_viva"
    if n not in bpy.data.images:
        w, h = im.size
        a = np.array(im.pixels[:], np.float32).reshape(h, w, 4)[::-1].copy()
        g = a[..., :3].mean(-1, keepdims=True)
        a[..., :3] = np.clip(g + (a[..., :3] - g) * k, 0, 1) * .97
        L.save_img(n, a)
    return bpy.data.images[n]


def mob(n, tipo, textura=None, brillo=0):
    """Mob del plano n: blub (textura "tamed_blub" cuando ya es mascota), singer o sniffer (el Dark Sniffer)."""
    import mc_episode as E
    import mc_world as M
    E._count[n] = E._count.get(n, 0) + 1
    t = dict(blub=f"blub/{textura or 'blub'}", singer="singer/singer", sniffer="dark_sniffer/dark_sniffer")[tipo]
    im = M.textura("the_sift:entity/" + t)
    if tipo in ("blub", "singer"):
        im = _viva(im)
    return Mob(tipo, f"C{n:02d}.{tipo}{E._count[n]}", E.SH[n], im, brillo)


def armadura(ch, material="diamond", piezas=("casco", "pechera")):
    """Casco y pechera del juego sobre un Char "player", rígidos con la cabeza, el torso y los brazos. Textura de Bare Bones,
    con la franja de la frente dos píxeles más corta para que las cejas de mc_faces se vean."""
    import bpy
    import mc_lib as L
    n = f"armadura_{material}"
    im = bpy.data.images.get(n)
    if not im:
        a = L.pixels(f"{L.TX}models/armor/{material}_layer_1.png")
        a[10:12, [8, 9, 10, 13, 14, 15], 3] = 0
        im = L.save_img(n, a)
    mat, px, out = L.material(n, im, alpha=True), .1, []
    partes = dict(casco=[("Head", (-4, 24, -4), (8, 8, 8), (0, 0), .95, False)],
                  pechera=[("Body", (-4, 12, -2), (8, 12, 4), (16, 16), 1.01, False), ("Arm:Right:Upper", (-8, 12, -2), (4, 12, 4), (40, 16), 1, False), ("Arm:Left:Upper", (4, 12, -2), (4, 12, 4), (40, 16), 1, True)])
    for pieza in piezas:
        V, F, U, G = [], [], [], {}
        for hueso, o, t, uv, inf, espejo in partes[pieza]:
            for pts, q, _ in caja(dict(origin=o, size=t, uv=uv, inflate=inf, mirror=espejo), (0, 0, 0), 64, 32):
                G.setdefault(hueso, []).extend(range(len(V), len(V) + 4))
                F.append(tuple(range(len(V), len(V) + 4)))
                V += [(a * 16 * px, b * 16 * px, c * 16 * px + .019) for a, b, c in pts]
                U += q
        me = bpy.data.meshes.new(f"{pieza}_{material}")
        me.from_pydata(V, [], F)
        for d, q in zip(me.uv_layers.new(name="UVMap").data, U):
            d.uv = q
        me.materials.append(mat)
        ob = bpy.data.objects.new(f"{ch.name}.{pieza}", me)
        for c in ch.arm.users_collection:
            c.objects.link(ob)
        for hueso, vs in G.items():
            ob.vertex_groups.new(name=hueso).add(vs, 1, "REPLACE")
        ob.parent = ch.arm
        ob.modifiers.new("Armature", "ARMATURE").object = ch.arm
        ch.meshes.append(ob)
        out.append(ob)
    return out


if __name__ == "__main__":
    for tipo, alto in (("blub", 13), ("singer", 54), ("sniffer", 34)):
        hs, tw, th = modelo(tipo)
        nombres = [b["name"] for b in hs]
        assert all(b.get("parent") in (None, *nombres[:i]) for i, b in enumerate(hs)), f"{tipo}: un hueso va antes que su padre"
        cs = [c for b in hs for q in b.get("cubes", []) for c in caja(q, b["pivot"], tw, th)]
        assert all(-1e-6 <= x <= 1 + 1e-6 for c in cs for uv in c[1] for x in uv), f"{tipo}: uv fuera de la textura"
        top = max(q["origin"][1] + q["size"][1] for b in hs for q in b.get("cubes", []))
        assert abs(top - alto) < 1.5, f"{tipo}: mide {top} px y se esperaban {alto}"
    assert abs(_suaviza("easeInQuart", .5) - .0625) < 1e-9 and _suaviza("easeInOutSine", .5) - .5 < 1e-9 and _suaviza("step", .9) == 0
    k = clip("blub", "hopping", 1, 9)[-1][1]
    assert abs(k["s_head"][2] - 1.24) < .03 and k["front_left_leg"][0] < -25, "el salto no sale igual que en el mod"
    print("bien")
