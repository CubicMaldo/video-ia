"""Piezas comunes de «La primera regla de The Sift»: planos, lugares, poses y ayudas. Las secuencias están en su archivo y shots.py las reúne."""
import sys
import tempfile

import bmesh
from pathlib import Path
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools/blender"))
from mc_moves import *
from mc_faces import face
from mc_look import burst
from mc_particulas import particula
from mc_mobs import armadura, clip, mezcla, mob
from mc_vivo import actua
import mc_look as K
import mc_sift as S
import mc_world as M

CASA = AQUI.parents[1] / "ep03-memoria-puerta/blender/house_world_optimized.blend"
PLANOS = {1: (1, 108, 24), 21: (109, 450, 325), 23: (451, 528, 496), 3: (529, 672, 600), 4: (673, 786, 750), 5: (787, 915, 870), 6: (916, 1220, 1110),
          8: (1221, 1328, 1300), 9: (1329, 1470, 1410), 19: (1471, 1690, 1618), 10: (1691, 2000, 1800), 20: (2001, 2070, 2035), 22: (2071, 2170, 2120),
          13: (2171, 2760, 2570), 16: (2761, 3030, 2870), 18: (3031, 3135, 3125)}
MAREA = {1: "thrive", 21: "ciudad", 23: "ciudad", 3: "thrive", 4: "thrive", 5: "thrive", 6: "thrive", 8: "endure", 9: "endure", 19: "endure", 10: "thrive", 20: "thrive", 22: "flow",
         13: "cueva", 16: "flow", 18: "noche"}
LUZ = {}
ARCOIRIS = [(222, 52, 48), (240, 132, 34), (244, 214, 52), (110, 200, 52), (44, 200, 196), (62, 98, 232), (146, 66, 214), (246, 142, 190)]
BAYA = "../../../../BareSift/assets/the_sift/textures/item/blubby_berries"
MONTADO = dict(ll=(-81, -18, 0), lr=(-81, 18, 0), al=(-36, 0, 0), ar=(-36, 0, 0))
RODILLAS = dict(loc=(0, 0, -.58), pitch=20, ll=(70, 0, 0), lr=(70, 0, 0))
CAIDO = dict(al=(0, -5, 0), ar=(0, 5, 0))
FIRME = dict(ll=(0, 0, 0), lr=(0, 0, 0))


class Lugar(S.Lugar):
    """Escenario del save que se construye una sola vez, cuando un plano lo usa.
    Del segundo uso en adelante, terreno, ichor y copos llevan número (C03.PRADERA.ichor.001), y el ichor da sombra, que oscurece la pared del charco.
    Es una sombra opaca, y los copos no dan ninguna: la translúcida hace cada cuadro de 5 a 8 veces más lento y se ve casi igual."""

    def __init__(self, *a, **k):
        self._a, self._k, self._usos = a, k, 0

    def __getattr__(self, n):
        if n.startswith("_") or "A" in self.__dict__:
            raise AttributeError(n)
        super().__init__(*self._a, **self._k)
        return getattr(self, n)

    def pon(self, n, *a, **k):
        e = super().pon(n, *a, **k)
        for que, o in e.objetos.items():
            if self._usos and que != "plantas":
                o.name, o.visible_shadow = f"{o.name}.{self._usos:03d}", que != "copos"
            if que == "ichor":
                o.active_material.use_transparent_shadow = False
        self._usos += 1
        return e


PRADO = Lugar("PRADERA", AQUI / "terreno/pradera.npz", y0=92)
CIUDAD = Lugar("CIUDAD", AQUI / "terreno/ciudad.npz", sin=("sonorous_deepslate",))
CUEVA = Lugar("CUEVA", AQUI / "terreno/cueva.npz", y0=90)


def steve(n, cara="neutral"):
    p = ch(n, "player")
    armadura(p)
    face(p, SHOTS[n][0], cara)
    return p


def en(p, e, x, y, **k):
    """Pose con los pies en el suelo real del plano."""
    return dict(k, loc=(x, y, e.alto(x, y) + k.pop("sube", 0)))


def mano(p, o, rot=(0, 0, 0), en_=(0, -.05, -.06), lado="Right"):
    p.hold(o, f"Arm:{lado}:Lower", en_, rot)
    return o


def mira(a, b):
    """Giro del terreno para que la dirección a -> b del juego (x, z) apunte al fondo del plano (+Y)."""
    return 90 - math.degrees(math.atan2(a[1] - b[1], b[0] - a[0]))


def cuclillas(x, y, z, rz, g, cadera=.42, atras=52):
    """Agachado con piezas rígidas: el torso baja e inclina g grados; la pierna derecha queda a plomo delante del pecho y la izquierda
    asoma del pecho y va hacia atrás y afuera. Los pies no se mueven aunque cambie g. (x, y, z) = suelo bajo la cadera."""
    b, t = math.radians(g), math.radians(rz)
    d, h = .7 * math.sin(b), cadera - .7 * math.cos(b)

    def pierna(lado, y1, z1, giro, abre):
        u, v = y1 - d, z1 - h
        return (giro - g, abre, 0, lado * .02, u * math.cos(b) + v * math.sin(b), -u * math.sin(b) + v * math.cos(b) - .7)
    a = math.radians(atras)
    return dict(loc=(x - d * math.sin(t), y + d * math.cos(t), z + h), rz=rz, pitch=g, lr=pierna(-1, -.29, .7, 0, 0), ll=pierna(1, -.36, .7 * math.cos(a) + .117 * math.sin(a), atras, -20))


def blub(n, piel=None):
    """Blub del plano n; sus huesos se estiran al saltar, como en la animación del mod."""
    b = mob(n, "blub", piel)
    for o in (b.root, *b.huesos.values()):
        o["encoge_ok"] = "animación hopping del mod"
    return b


def brinco(f0, f1, a, b, h=.34, giro=None):
    """Un salto del Blub de a a b con la animación hopping del mod, un cuadro por clave. giro = (rz inicial, rz final)."""
    v, a, b, out = 16.25 / (f1 - f0), Vector(a), Vector(b), []
    for f, k in mezcla(clip("blub", "hopping", f0, f1, v), clip("blub", "hopping_ears", f0, f1, v)):
        t = min(1, max(0, ((f - f0) / (f1 - f0) - .16) / .64))
        k["loc"] = a.lerp(b, t) + Vector((0, 0, 4 * h * t * (1 - t)))
        if giro:
            k["rz"] = giro[0] + (giro[1] - giro[0]) * t
        out.append((f, k))
    return out


def ritmo(n, *vivos, paso=2):
    """Cadencia del plano: C1 en los tramos `vivos` (saltos, golpes, carreras) y `paso` en el resto."""
    a, b = SHOTS[n]
    out = []
    for p, q in sorted(vivos):
        if p > a:
            out.append((a, p, paso))
        a = q
    return out + ([(a, b + 1, paso)] if a < b else [])


def va(f, *claves):
    """Valor en el cuadro f entre claves (cuadro, valor), con arranque y llegada suaves."""
    for (a, p), (b, q) in zip(claves, claves[1:]):
        if f <= b:
            return p + (q - p) * smooth(f, a, b)
    return claves[-1][1]


def punta(p, f, lado="Right"):
    """Extremo de la mano en el cuadro f, con la pose ya animada."""
    bpy.context.scene.frame_set(f)
    return (p.arm.matrix_world @ p.arm.pose.bones[f"Arm:{lado}:Lower"].tail).copy()


def viaja(n, c0, c1, pisadas=(), a=.004, b=.01):
    """Cámara recta de c0 a c1 = (posición, objetivo, lente), sin frenar hasta el corte y con un temblor en cada pisada."""
    f0, f1 = SHOTS[n]
    mix = lambda p, q, t: Vector(p).lerp(Vector(q), t)
    keys = [(f, mix(c0[0], c1[0], t), mix(c0[1], c1[1], t), c0[2] + (c1[2] - c0[2]) * t) for f in range(f0, f1 + 1) for t in [(f - f0) / (f1 - f0)]]
    return camera(n, tiembla(keys, pisadas, a, b), "LINEAR")


def inclinado(x, y, z, rz, g, **k):
    """`agachado` con los pies fijos en (x, y, z)."""
    pose, d, h = agachado(g)
    t = math.radians(rz)
    return dict(pose, rz=rz, loc=(x - d * math.sin(t), y + d * math.cos(t), z + h), **k)


def rojo(c, *golpes):
    """Tinte de daño del juego en los tramos (a, b), en la piel y la armadura de este personaje. Llamar después de `face`."""
    hechos = {}
    for o in c.meshes:
        for s in o.material_slots:
            if s.material not in hechos:
                m = hechos[s.material] = s.material.copy()
                m.name = f"{s.material.name}@rojo@{c.name}"
                nt = m.node_tree
                q = next(x for x in nt.nodes if x.type == "BSDF_PRINCIPLED").inputs["Base Color"]
                mix = nt.nodes.new("ShaderNodeMixRGB")
                mix.inputs[2].default_value = (.9, .02, .02, 1)
                nt.links.new(q.links[0].from_socket, mix.inputs[1])
                nt.links.new(mix.outputs[0], q)
                for a, b in golpes:
                    for f, v in ((a - 1, 0), (a, .55), (b + 1, 0)):
                        mix.inputs[0].default_value = v
                        mix.inputs[0].keyframe_insert("default_value", frame=f)
                for fc in nt.animation_data.action.fcurves:
                    for k in fc.keyframe_points:
                        k.interpolation = "CONSTANT"
            if o.data.materials[0] == s.material and s.link == "DATA":
                o.data = o.data.copy()
            s.material = hechos[s.material]


def gotas(n, at, f, count, speed, up, seed, life=22, bias=(0, 0, 0), talla=2.4, mats=K.ICHOR, sprites=("ichor_splash_0", "ichor_splash_1", "ichor_splash_2", "ichor_splash_3")):
    """Salpicadura, de ichor si no se dice otra cosa, con gotas `talla` veces más grandes que las motas."""
    antes = set(SH[n].objects)
    burst(n, at, f, count, speed, up, .1, seed, mats, life, bias, sprites=sprites)
    for o in set(SH[n].objects) - antes:
        for c in o.animation_data.action.fcurves:
            if c.data_path == "scale":
                for k in c.keyframe_points:
                    k.co.y = talla


def marcha(f0, f1, a, b, ciclo=48, amp=14):
    """Paso pesado del Sniffer, de tres patas en tres. Devuelve las claves y los cuadros de cada pisada."""
    a, b, claves, pisadas = Vector(a), Vector(b), [], []
    for i, f in enumerate(range(f0, f1 + 1, ciclo // 4)):
        w = (1, 0, -1, 0)[i % 4] * amp
        k = {f"{l}_{c}_leg": (w if (l == "left") == (c == "mid") else -w, 0, 0) for l in ("left", "right") for c in ("front", "mid", "hind")}
        claves.append((f, dict(k, loc=a.lerp(b, (f - f0) / (f1 - f0)) + Vector((0, 0, .1 * (i % 2))), roll=w * .12, head=(3 * (i % 2), 0, w * .3))))
        if i % 2 == 0:
            pisadas.append(f)
    return claves, pisadas


def agachado(g):
    """Manos en las rodillas: el torso baja g grados con las piernas a plomo, abiertas hacia fuera para que no se crucen, y los pies en su sitio."""
    a = math.radians(g)
    return dict(pitch=g, ll=(-g, -7, 0), lr=(-g, 7, 0), al=(12 - g, 5, 0), ar=(12 - g, -5, 0)), .7 * math.sin(a), .7 * (1 - math.cos(a))


def huye(f0, f1, a, b, rz, **k):
    """Carrera de pánico: zancada larga con vuelo, cadera que contragira y brazos en alto que se agitan a destiempo."""
    return [(f, dict(p, rz=rz + (6, 0, -6, 0)[i % 4], pitch=(8, 13)[i % 2], al=(-158 + (18, 4, -18, -4)[i % 4], 28, 0), ar=(-158 + (-18, -4, 18, 4)[i % 4], -28, 0)))
            for i, (f, p) in enumerate(walk(f0, f1, 10, a, b, amp=48, bob=.09, arms=False, **k))]
