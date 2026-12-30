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


def _volteada(nombre, padre, pivote, origen, talla, uv):
    """Pieza del cofre: el juego la dibuja boca abajo respecto a los mobs, así que la caja gira media vuelta sobre su centro."""
    return dict(name=nombre, parent=padre, pivot=pivote, cubes=[dict(origin=origen, size=talla, uv=uv, rotation=[180, 0, 0], pivot=[o + t / 2 for o, t in zip(origen, talla)])])


COFRE = [  # net.minecraft.client.model.object.chest.ChestModel; "tapa" con x negativo se abre
    _volteada("base", None, [0, 0, 0], [-7, 0, -7], [14, 10, 14], [0, 19]),
    _volteada("tapa", "base", [0, 9, 7], [-7, 9, -7], [14, 5, 14], [0, 0]),
    _volteada("cierre", "tapa", [0, 9, 7], [-1, 7, -8], [2, 4, 1], [0, 0])]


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
    if tipo == "cofre":
        return COFRE, 64, 64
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
    padre = {b["name"]: b.get("parent") for b in h}
    hondo = lambda n: 1 + hondo(padre[n]) if padre.get(n) else 0
    h.sort(key=lambda b: hondo(b["name"]))
    return h, g["description"]["texture_width"], g["description"]["texture_height"]


def caja(c, pivote, tw, th):
    """Caras [(4 puntos, 4 uv, interior)] de un cubo respecto al pivote, en bloques; frente hacia -Y. Sin fondo queda una sola lámina: dos en el mismo sitio parpadean."""
    x, y, z = c["origin"]
    w, h, d = c["size"]
    i, por_cara, b = c.get("inflate", 0), c["uv"] if isinstance(c["uv"], dict) else None, c.get("baja", 0)
    u, v = (0, 0) if por_cara else c["uv"]
    fw, fh, fd = (math.floor(q) for q in (w, h, d))
    lo, hi = [(q - p) / 16 for q, p in zip((x - i, z - i, y - i), (pivote[0], pivote[2], pivote[1]))], [(q - p) / 16 for q, p in zip((x + w + i, z + d + i, y + h + i), (pivote[0], pivote[2], pivote[1]))]
    (a, e, f), (A, E, F) = lo, hi
    out = []
    for lado, pts, (s, t, m, n) in [
            ("north", [(a, e, f), (A, e, f), (A, e, F), (a, e, F)], (u + fd, v + fd + b, fw, fh)), ("south", [(A, E, f), (a, E, f), (a, E, F), (A, E, F)], (u + 2 * fd + fw, v + fd + b, fw, fh)),
            ("right", [(a, E, f), (a, e, f), (a, e, F), (a, E, F)], (u, v + fd + b, fd, fh)), ("left", [(A, e, f), (A, E, f), (A, E, F), (A, e, F)], (u + fd + fw, v + fd + b, fd, fh)),
            ("up", [(a, e, F), (A, e, F), (A, E, F), (a, E, F)], (u + fd, v, fw, fd)), ("down", [(a, E, f), (A, E, f), (A, e, f), (a, e, f)], (u + fd + fw, v, fw, fd))]:
        if por_cara is not None:
            q = por_cara.get(dict(right="east", left="west").get(lado, lado))
            if not q:
                continue
            (s, t), (m, n) = q["uv"], q["uv_size"]
            if lado == "down":
                t, n = t + n, -n
        if c.get("mirror"):
            s, m = s + m, -m
        if m and n and (d or lado != "south"):
            out.append((pts, [(s / tw, 1 - (t + n) / th), ((s + m) / tw, 1 - (t + n) / th), ((s + m) / tw, 1 - t / th), (s / tw, 1 - t / th)], c.get("dentro") == lado))
    if any(c.get("rotation", ())):
        from mathutils import Euler, Vector
        r, q = c["rotation"], c.get("pivot", (0, 0, 0))
        eje = Vector([(q[k] - pivote[k]) / 16 for k in (0, 2, 1)])
        R = Euler([math.radians(a) for a in (r[0], r[2], -r[1])], "XZY").to_matrix()
        out = [([tuple(R @ (Vector(p) - eje) + eje) for p in pts], uv, dentro) for pts, uv, dentro in out]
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


def _pendientes(fs, V):
    """Velocidad en cada clave para que la curva arranque y llegue suave, no se salga de las claves y no frene en las intermedias."""
    h, m = np.diff(fs)[:, None], np.zeros_like(V)
    d = np.diff(V, axis=0) / h
    a, b, p, q = d[:-1], d[1:], h[:-1], h[1:]
    sigue = a * b > 0
    with np.errstate(divide="ignore", invalid="ignore"):
        m[1:-1] = np.where(sigue, (p + q) * 3 / ((2 * q + p) / a + (q + 2 * p) / b), 0)
    return m


def superpone(*listas, sube=5):
    """Une listas de claves como capas, con un dibujo por cuadro: manda la última que cubre cada cuadro. A diferencia de `mezcla`, una lista de claves sueltas se interpola, con arranque y llegada suaves,
    aunque otra tenga una clave por cuadro; donde ninguna cubre, el hueso espera y va a la clave siguiente en los `sube` cuadros anteriores. El giro (rz) va siempre por el lado corto."""
    canales, todos = {}, [f for l in listas for f, _ in l]
    cuadros = range(min(todos), max(todos) + 1)
    for l in listas:
        ult, junto = {}, mezcla(l)
        for h in {h for _, k in junto for h in k}:
            for f, k in junto:
                if h in k:
                    ult[h] = np.array(k[h], float)
                if h in ult:
                    canales.setdefault(h, {}).setdefault(id(l), []).append((f, ult[h]))
    curvas = {}
    for h, capas in canales.items():
        for i, ks in capas.items():
            n = max(v.size for _, v in ks)
            V = np.array([np.pad(np.atleast_1d(v), (0, n - v.size)) for _, v in ks])
            if h == "rz":
                V = np.degrees(np.unwrap(np.radians(V), axis=0))
            fs = np.array([f for f, _ in ks], float)
            curvas[h, i] = fs, V, _pendientes(fs, V), ks[0][1].ndim

    def entre(h, a, b, t):
        if h == "rz":
            return a + math.remainder(float(b - a), 360) * t
        n = max(a.size, b.size)
        a, b = (np.pad(q, (0, n - q.size)) if q.ndim else q for q in (a, b))
        return a + (b - a) * t

    def cubre(h, f):
        for i in reversed(canales[h]):
            fs, V, m, ejes = curvas[h, i]
            if fs[0] <= f <= fs[-1]:
                k = int(np.searchsorted(fs, f))
                v = V[k]
                if fs[k] != f:
                    d = fs[k] - fs[k - 1]
                    t = (f - fs[k - 1]) / d
                    v = V[k - 1] * (1 + 2 * t) * (1 - t) ** 2 + m[k - 1] * d * t * (1 - t) ** 2 + V[k] * t * t * (3 - 2 * t) + m[k] * d * t * t * (t - 1)
                return v if ejes else v[0]

    huecos = {}
    for h, capas in canales.items():
        fin, prim = None, min(cuadros)
        for a, b in sorted((ks[0][0], ks[-1][0]) for ks in capas.values()):
            if fin is None and a > prim and h not in ("loc", "talla"):
                fin = prim - 1
            if fin is not None and a > fin + 1:
                huecos.setdefault(h, []).append((fin, a))
            fin = b if fin is None else max(fin, b)
        huecos.setdefault(h, []).append((fin, None))
    out = []
    for f in sorted(cuadros):
        k = {}
        for h in canales:
            v = cubre(h, f)
            for a, b in huecos[h] if v is None else ():
                if a < f and (b is None or f < b):
                    v = cubre(h, a)
                    if v is None:
                        v = np.full_like(cubre(h, b), h.startswith("s_"))
                    if b is not None:
                        c = max(a, b - sube)
                        t = max(0, f - c) / (b - c)
                        v = entre(h, v, cubre(h, b), t * t * (3 - 2 * t))
            if v is not None:
                k[h] = v if v.ndim else float(v)
        out.append((f, k))
    return out


ESCALA = dict(stalker=2, scavenger=2)


class Mob:
    def __init__(self, tipo, nombre, col, imagen, brillo=0):
        import bpy
        import mc_lib as L
        huesos, tw, th = modelo(tipo)
        self.tipo, self.name, self.huesos, self.reposo, self.meshes = tipo, nombre, {}, {}, []
        mat = L.material("mob_" + imagen.name, imagen, alpha=True, emit=brillo)
        self.root = bpy.data.objects.new(nombre, None)
        self.root.scale = (ESCALA.get(tipo, 1),) * 3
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
            r.scale = (talla * ESCALA.get(self.tipo, 1),) * 3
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
    """Mob del plano n: blub (textura "tamed_blub" cuando ya es mascota), blub_meadows, singer, sniffer (el Dark Sniffer), stalker, scavenger, echo_golem o cofre (textura "copper_oxidized", …)."""
    import mc_episode as E
    import mc_world as M
    E._count[n] = E._count.get(n, 0) + 1
    t = dict(blub=f"blub/{textura or 'blub'}", blub_meadows=f"blub/{textura or 'blub_meadows'}", sniffer="dark_sniffer/dark_sniffer").get(tipo, f"{tipo}/{tipo}")
    im = M.textura(f"minecraft:entity/chest/{textura or 'normal'}" if tipo == "cofre" else "the_sift:entity/" + t)
    if tipo in ("blub", "blub_meadows", "singer"):
        im = _viva(im)
    return Mob(tipo, f"C{n:02d}.{tipo}{E._count[n]}", E.SH[n], im, brillo)


def armadura(ch, material="diamond", piezas=("casco", "pechera")):
    """Casco, pechera, "pantalon" y "botas" del juego sobre un Char "player", rígidos con la cabeza, el torso, los brazos y las piernas. Textura de Bare Bones,
    con la franja de la frente dos píxeles más corta para que las cejas de mc_faces se vean."""
    import bpy
    import mc_lib as L

    def capa(k):
        n = f"armadura_{material}" + "_2" * (k == 2)
        im = bpy.data.images.get(n)
        if not im:
            a = L.pixels(f"{L.TX}models/armor/{material}_layer_{k}.png")
            if k == 1:
                a[10:12, [8, 9, 10, 13, 14, 15], 3] = 0
            im = L.save_img(n, a)
        return L.material(n, im, alpha=True)
    px, out = .1, []
    piernas = lambda i: [("Leg:Right:Upper", (-4, 0, -2), (4, 12, 4), (0, 16), i, False), ("Leg:Left:Upper", (0, 0, -2), (4, 12, 4), (0, 16), i, True)]
    partes = dict(casco=[("Head", (-4, 24, -4), (8, 8, 8), (0, 0), .95, False)],
                  pechera=[("Body", (-4, 12, -2), (8, 12, 4), (16, 16), 1.01, False), ("Arm:Right:Upper", (-8, 12, -2), (4, 12, 4), (40, 16), 1, False), ("Arm:Left:Upper", (4, 12, -2), (4, 12, 4), (40, 16), 1, True)],
                  pantalon=[("Body", (-4, 12, -2), (8, 12, 4), (16, 16), .5, False), *piernas(.45)], botas=piernas(.9))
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
        me.materials.append(capa(2 if pieza == "pantalon" else 1))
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
    for tipo in ("blub", "blub_meadows", "singer", "sniffer"):
        hs, tw, th = modelo(tipo)
        nombres = [b["name"] for b in hs]
        assert all(b.get("parent") in (None, *nombres[:i]) for i, b in enumerate(hs)), f"{tipo}: un hueso va antes que su padre"
        if tipo == "blub_meadows":
            continue
        cs = [c for b in hs for q in b.get("cubes", []) for c in caja(q, b["pivot"], tw, th)]
        assert all(-1e-6 <= x <= 1 + 1e-6 for c in cs for uv in c[1] for x in uv), f"{tipo}: uv fuera de la textura"
    for tipo, alto in (("blub", 13), ("singer", 54), ("sniffer", 34), ("stalker", 38), ("scavenger", 24)):
        top = max(q["origin"][1] + q["size"][1] for b in modelo(tipo)[0] for q in b.get("cubes", [])) * ESCALA.get(tipo, 1)
        assert abs(top - alto) < 1.5, f"{tipo}: mide {top} px y se esperaban {alto}"
    assert abs(_suaviza("easeInQuart", .5) - .0625) < 1e-9 and _suaviza("easeInOutSine", .5) - .5 < 1e-9 and _suaviza("step", .9) == 0
    k = clip("blub", "hopping", 1, 9)[-1][1]
    assert abs(k["s_head"][2] - 1.24) < .03 and k["front_left_leg"][0] < -25, "el salto no sale igual que en el mod"
    densa = [(f, dict(a=(f, 0, 0), b=(1, 0, 0))) for f in range(1, 31)]
    r = dict(superpone(densa, [(10, dict(a=(0, 0, 0))), (14, dict(a=(40, 0, 0))), (18, {}), (20, dict(a=(0, 0, 0)))], [(25, dict(c=(50, 0, 0)))], [(40, dict(c=(0, 0, 0)))]))
    assert [r[f]["a"][0] for f in (9, 12, 16, 19, 21)] == [9, 20, 40, 20, 21] and [round(r[f]["c"][0], 1) for f in (5, 23, 25, 30, 35, 40)] == [0, 32.4, 50, 50, 50, 0], "una clave suelta salta en un cuadro"
    r = dict(superpone([(1, dict(rz=178)), (11, dict(rz=-80))], [(1, dict(b=(0, 0, 0))), (21, dict(b=(20, 0, 0)))]))
    assert abs(r[11]["rz"] - 280) < 1e-6 and 178 < r[6]["rz"] < 280, "el giro va por el lado largo"
    paso = [q["b"][0] - p["b"][0] for p, q in ((r[f], r[f + 1]) for f in range(1, 21))]
    assert paso[0] < .3 and paso[-1] < .3 and max(paso) > 1.4, "una clave suelta no arranca ni llega suave"
    print("bien")
