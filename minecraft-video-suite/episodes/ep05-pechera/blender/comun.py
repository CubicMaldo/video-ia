"""Lo que comparten las secuencias de «La segunda regla del Sift»: planos, luz de cada uno, lugares y ayudas. Cambiarlo afecta a todas las secuencias."""
import sys
from pathlib import Path

import bmesh
from mathutils import Quaternion

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools/blender"))
from mc_moves import *
from mc_faces import face
from mc_mobs import armadura, clip, mob as _mob, superpone as mezcla
from mc_particulas import particula
from mc_pasos import bota, clava
from mc_vivo import actua
import mc_look as K
import mc_sets
import mc_sift as S
import mc_world as M

CASA = AQUI.parents[1] / "ep03-memoria-puerta/blender/house_world_optimized.blend"
MOD = "../../../../../mods/the_sift/assets/the_sift/textures/"
PLANOS = {1: (1, 113, 43), 2: (114, 266, 162), 3: (267, 669, 487), 4: (670, 1030, 921), 5: (1031, 1426, 1211), 6: (1427, 1734, 1597), 7: (1735, 2012, 1908),
          8: (2013, 2585, 2217), 9: (2586, 2699, 2645), 10: (2700, 3049, 2971), 11: (3050, 3191, 3180), 12: (3192, 3593, 3555)}
LOOK = {1: "pradera", 2: "interior", 3: "bosque", 4: "bosque", 5: "cueva", 6: "cueva", 7: "cueva", 8: "cueva", 9: "bosque", 10: "pradera", 11: "ritual", 12: "interior"}
MAREA = {1: "thrive", 2: "noche", 3: "thrive", 4: "thrive", 5: "cueva", 6: "cueva", 7: "cueva", 8: "cueva", 9: "thrive", 10: "flow", 11: "noche", 12: "noche"}
LUZ = {n: dict(tramo=(5, 30, .85)) for n in (5, 6, 7, 8)}
CARA = dict(az=35, el=25, color=(1, .86, .66), solo=True, brillo=0)
PENUMBRA = dict(ambiente=((.34, .6, 1), .66))
MATE = {s: tuple(dict(l, brillo=0) for l in K.SITUACIONES[s]["luces"]) for s in ("pradera", "bosque", "cueva")}
AJUSTES = {1: dict(sol_brillo=0, luces=MATE["pradera"]),
           3: dict(sol_az=60, sol_el=68, sol_brillo=0, luces=(*MATE["bosque"], dict(CARA, w=120))),
           4: dict(sol_brillo=0, luces=(*MATE["bosque"], dict(CARA, w=90))),
           5: dict(PENUMBRA, luces=(*MATE["cueva"], dict(az=0, el=80, w=60, color=(.4, .88, 1), tam=3, brillo=0, en=(-.6, -7.5, 1)), *(dict(CARA, w=66, en=(0, y, z)) for y, z in ((-11, 3.6), (-8.5, 1.8), (-5, 1.8))))),
           6: dict(PENUMBRA, luces=tuple(dict(l, w=l["w"] * .55, brillo=0) for l in K.SITUACIONES["cueva"]["luces"])), 7: dict(PENUMBRA, luces=MATE["cueva"]), 8: dict(PENUMBRA, sigue=2500, luces=MATE["cueva"]), 9: dict(desenfoque=4, sol_brillo=0), 12: dict(desenfoque=5.6)}
QUIETO = dict(al=(0, -5, 0), ar=(0, 5, 0), ll=(0, 0, 0), lr=(0, 0, 0), head=(0, 0, 0), pitch=0)
SIN_ALMA = dict(s_soul_block=(.001,) * 3)
LOMA = 6


class Lugar(S.Lugar):
    """Escenario que se construye una sola vez, cuando un plano lo usa."""

    def __init__(self, *a, **k):
        self._a, self._k = a, k

    def __getattr__(self, n):
        if n.startswith("_") or "A" in self.__dict__:
            raise AttributeError(n)
        super().__init__(*self._a, **self._k)
        return getattr(self, n)


BOSQUE = Lugar("BOSQUE", AQUI / "terreno/charco.npz", y0=88)
CAMPO = Lugar("CAMPO", AQUI / "terreno/campamento.npz", y0=88)
GUARIDA = Lugar("GUARIDA", AQUI / "terreno/guarida.npz")


def charco(n, *claro):
    """El charco con el punto del gancho en el origen, la orilla en z = 0 y el norte al fondo."""
    return BOSQUE.pon(n, (-274, 100, -56), 0, claro=claro)


def steve(n, piezas=("casco", "pechera"), cara="neutral"):
    """Steve y sus piezas de netherite."""
    p = ch(n, "player")
    ropa = armadura(p, "netherite", piezas)
    face(p, SHOTS[n][0], cara)
    return p, ropa


def encanta(ropa, desde=None):
    """Brillo de encantamiento, provisional para el boceto: tinte violeta, desde ese cuadro o todo el plano."""
    for o in ropa:
        m = o.data.materials[0].copy()
        q = next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED")
        q.inputs["Emission Color"].default_value = (.42, .12, 1, 1)
        s = q.inputs["Emission Strength"]
        for f, v in ((desde - 1, 0), (desde, .16)) if desde else ((1, .16),):
            s.default_value = v
            s.keyframe_insert("default_value", frame=f)
        for c in m.node_tree.animation_data.action.fcurves:
            for k in c.keyframe_points:
                k.interpolation = "CONSTANT"
        o.data.materials[0] = m


def hacia(a, b):
    """Giro de quien va o mira de a hasta b."""
    return math.degrees(math.atan2(b[0] - a[0], a[1] - b[1]))


def sobre(e, x, y, z=0):
    return (x, y, (e.alto(x, y, e.techo) if hasattr(e, "techo") else e.alto(x, y)) + z) if e else (x, y, z)


def anda(f0, f1, a, b, e=None, z=0, **k):
    """Recorrido recto de a hasta b = (x, y), pisando el terreno `e`, con una zancada cada 5 cuadros. Termina de pie."""
    k.setdefault("rz", hacia(a, b))
    out = [(f, dict(p, loc=sobre(e, p["loc"].x, p["loc"].y, z))) for f, p in walk(f0, f1, 20, (*a, 0), (*b, 0), amp=32, **k)]
    return out[:-1] + [(f1, dict(QUIETO, loc=sobre(e, *b, z), rz=k["rz"]))]


def salta(f0, f1, a, b, e=None, z=0, h=.35, paso=10, **k):
    """Blub que va de a hasta b a saltos, uno cada `paso` cuadros."""
    k.setdefault("rz", hacia(a, b))
    n = max(1, round((f1 - f0) / paso))
    out = []
    for i in range(2 * n + 1):
        t = i / (2 * n)
        x, y = (p + (q - p) * t for p, q in zip(a, b))
        out.append((round(f0 + (f1 - f0) * t), dict(k, loc=sobre(e, x, y, z + (h if i % 2 else 0)))))
    return out


def va(f, *claves):
    """Valor en el cuadro f entre claves (cuadro, valor), con arranque y llegada suaves."""
    for (a, p), (b, q) in zip(claves, claves[1:]):
        if f <= b:
            return p + (q - p) * smooth(f, a, b)
    return claves[-1][1]


def ritmo(n, *vivos, paso=2):
    """Cadencia del plano: C1 en los tramos `vivos` (saltos, golpes, carreras) y `paso` en el resto."""
    a, b = SHOTS[n]
    out = []
    for p, q in sorted(vivos):
        if p > a:
            out.append((a, p, paso))
        a = q
    return out + ([(a, b + 1, paso)] if a < b else [])


def carrera(f0, f1, a, b, e=None, T=10, panico=0, **k):
    """Carrera de Steve de a hasta b = (x, y) para `actua`: la zancada sale de la velocidad, así que el pie que apoya no resbala, y sube el escalón un poco antes de pisarlo.
    T = cuadros de dos pasos; panico = 1 con los brazos en alto."""
    pasos, v = max(2, round((f1 - f0) / (T / 4))), math.dist(a, b)
    amp = math.degrees(math.asin(min(.8, v / pasos / .656)))
    rz, u, out = k.pop("rz", hacia(a, b)), [(q - p) / v for p, q in zip(a, b)], []
    for i in range(pasos + 1):
        t, w = i / pasos, (1, 0, -1, 0)[i % 4]
        x, y = (p + (q - p) * t for p, q in zip(a, b))
        z = max(sobre(e, x + d * u[0], y + d * u[1])[2] for d in (0, .4))
        braza = dict(al=(-158 + 18 * w, 28, 0), ar=(-158 - 18 * w, -28, 0)) if panico else dict(al=(w * amp, -8, 0), ar=(-w * amp, 8, 0))
        out.append((round(f0 + (f1 - f0) * t), dict(dict(braza, ll=(-w * amp, 0, 0), lr=(w * amp, 0, 0), pitch=(8, 13)[i % 2], lado=0, head=(-4, 0, 0)), **k, loc=(x, y, z + (.06 if i % 2 else 0)), rz=rz + 5 * w)))
    return out


def ruta(f0, f1, *puntos, arranca=0, frena=0):
    """Recorrido de un mob por esos puntos (x, y, z) a paso constante, un cuadro por clave, mirando hacia donde va. Acelera en los primeros `arranca` cuadros y se detiene en los últimos `frena`."""
    P, tramo = [Vector(p) for p in puntos], []
    for p, q in zip(P, P[1:]):
        tramo.append((q - p).length)
    total = sum(tramo)

    def en(d):
        d = max(0, min(total, d))
        for p, q, l in zip(P, P[1:], tramo):
            if d <= l:
                return p.lerp(q, d / l)
            d -= l
        return P[-1]
    out, rz = [], None
    for f in range(f0, f1 + 1):
        t, n = f - f0, f1 - f0
        v = total / (n - (arranca + frena) / 2)
        d = v * t * t / (2 * arranca) if t < arranca else total - v * (n - t) ** 2 / (2 * frena) if n - t < frena else v * (t - arranca / 2)
        g = hacia(en(min(d, total - .1)), en(min(d, total - .1) + .7))
        rz = g if rz is None else rz + math.remainder(g - rz, 360)
        out.append((f, dict(loc=en(d), rz=rz)))
    return out


def solo(claves, *huesos):
    """Deja de una animación del mod solo esos huesos, para que los demás los mueva la secuencia."""
    return [(f, {h: v for h, v in k.items() if h in huesos}) for f, k in claves]


def mob(*a, **k):
    """Mob del catálogo que arranca y llega suave entre dos claves sueltas."""
    m = _mob(*a, **k)
    play = m.play
    m.play = lambda claves, cad: play(mezcla(claves), cad)
    return m


def blub(n, textura="tamed_blub"):
    """Blub del plano n (Frijol si no se dice otra cosa); sus huesos se estiran al saltar, como en la animación del mod."""
    b = mob(n, "blub", textura)
    for o in (b.root, *b.huesos.values()):
        o["encoge_ok"] = "animación hopping del mod"
    return b


def brinco(f0, f1, a, b, h=.34, giro=None):
    """Un salto del Blub de a a b = (x, y, z) con la animación hopping del mod, un cuadro por clave. giro = (rz inicial, rz final)."""
    v, a, b, out = 16.25 / (f1 - f0), Vector(a), Vector(b), []
    for f, k in mezcla(clip("blub", "hopping", f0, f1, v), clip("blub", "hopping_ears", f0, f1, v)):
        t = min(1, max(0, ((f - f0) / (f1 - f0) - .16) / .64))
        k["loc"] = a.lerp(b, t) + Vector((0, 0, 4 * h * t * (1 - t)))
        if giro:
            k["rz"] = giro[0] + (giro[1] - giro[0]) * t
        out.append((f, k))
    return out


def brincos(f0, paso, *puntos, h=.34, rz=None):
    """Saltos seguidos del Blub por esos puntos, uno cada `paso` cuadros, girando en el aire hacia el siguiente y más altos si suben un escalón. rz = giro de partida."""
    out = []
    for i, (a, b) in enumerate(zip(puntos, puntos[1:])):
        g = hacia(a, b)
        g = g if rz is None else rz + math.remainder(g - rz, 360)
        out.append(brinco(f0 + i * paso, f0 + (i + 1) * paso, a, b, h + .25 * max(0, b[2] - a[2]), (g if rz is None else rz, g)))
        rz = g
    return mezcla(*out)


TALLA = 2.4


def gotas(n, at, f, count, speed, up, seed, life=22, bias=(0, 0, 0), talla=TALLA):
    """Salpicadura de ichor con gotas `talla` veces más grandes que las motas. Cada gota sigue hasta volver a la altura de donde salió, antes del corte. Llamar después de `camera`."""
    antes, hasta = set(SH[n].objects), SHOTS[n][1] - f
    K.burst(n, at, f, count, speed, up, .1, seed, K.ICHOR, life, bias, sprites=[f"ichor_splash_{i}" for i in range(4)])
    for o in set(SH[n].objects) - antes:
        c = {(q.data_path, q.array_index): q for q in o.animation_data.action.fcurves}
        v = Vector([c["location", i].evaluate(f + 1) - c["location", i].evaluate(f) for i in range(3)]) + Vector((0, 0, .0045))
        v.z = min(v.z, .0045 * hasta)
        fin = min(hasta, max(VIS[o.name][0][1] - f, math.ceil(v.z / .0045)))
        move(o, [(f + k, dict(loc=Vector(at) + v * k - Vector((0, 0, .0045 * k * k)), scale=talla)) for k in range(fin + 1)])
        vis(o, (f, f + fin))


@functools.lru_cache(None)
def _chispa(sprite, gris):
    return K._laminas(f"{sprite}_{gris}", [(0, 0, 0, sprite, (gris,) * 3)])


@functools.lru_cache(None)
def _trozo(textura, tinte, u, v, px):
    """Recorte de px x px píxeles de la textura de un bloque."""
    w, me = px * K.PIXEL / 2, bpy.data.meshes.new("trozo")
    me.from_pydata([(-w, -w, 0), (w, -w, 0), (w, w, 0), (-w, w, 0)], [], [(0, 1, 2, 3)])
    for d, (a, b) in zip(me.uv_layers.new(name="UVMap").data, ((0, 0), (px, 0), (px, px), (0, px))):
        d.uv = (u + a) / 16, (v + b) / 16
    me.materials.append(L.material("m_trozo_" + textura, M.textura("minecraft:block/" + textura, tinte), emit=.1))
    return me


def apaga(n, nombre, f, sitios, etapas):
    """Partícula que recorre `sitios`, uno por cuadro desde f, y pasa por `etapas` = [(malla, cuadros)] hasta la más pequeña, como las del juego: ninguna desaparece a tamaño completo."""
    for malla, dura in etapas:
        dura = min(dura, SHOTS[n][1] + 1 - f)
        if dura > 0:
            o = K.P._de_frente(n, bpy.data.objects.new(f"C{n:02d}.{nombre}", malla))
            SH[n].objects.link(o)
            o.scale = (TALLA,) * 3
            move(o, [(f + j, dict(loc=sitios(f + j))) for j in range(dura)])
            vis(o, (f, f + dura - 1))
        f += dura


def terrones(n, at, f, count, alto, seed, dura=1, radio=.7, fuera=.022):
    """Tierra y pasto que saltan del suelo entre f y f + dura, como el Singer al salir en el mod: trozos de 4 x 4 píxeles del bloque que nacen a menos de `radio` y caen con la gravedad del juego. alto = (menor, mayor) altura del salto.
    Al caer se quedan en el suelo y se deshacen cada uno a su tiempo. Los del centro nacen detrás, para no tapar a quien sale."""
    rnd, G = random.Random(seed), .0089
    for _ in range(count):
        dx, dy = rnd.uniform(-radio, radio), rnd.uniform(-radio, radio)
        if abs(dx) < .4 and dy < 0:
            dy = -dy
        r, h, f0 = math.hypot(dx, dy) or 1, rnd.uniform(*alto), f + rnd.randrange(dura)
        w, sube, va_ = fuera * rnd.uniform(.4, 1.2), math.sqrt(4 * G * h), math.sqrt(4 * h / G)
        suelo = 2 * K.PIXEL * TALLA

        def sitio(g, x=at[0] + dx, y=at[1] + dy, vx=w * dx / r, vy=w * dy / r, sube=sube, va_=va_, f0=f0):
            k = min(g - f0, va_)
            return x + vx * k, y + vy * k, at[2] + suelo + sube * k - G * k * k
        tex, u, v = (("dirt", None), ("dirt", None), ("grass_block_top", GRASS))[rnd.randrange(3)], rnd.randrange(13), rnd.randrange(13)
        apaga(n, "terron", f0, sitio, [(_trozo(*tex, u, v, 4), round(va_) + rnd.randrange(4, 22))] + [(_trozo(*tex, u, v, px), 3) for px in (3, 2, 1)])


def ronca(f0, f1, loc, **k):
    """Blub dormido boca arriba que se infla cada 40 cuadros."""
    return [(f, dict(k, loc=loc, talla=1 + .08 * (i % 2))) for i, f in enumerate(range(f0, f1 + 1, 20))]


def util(n, p, nombre, *tramos):
    """Espada o herramienta del juego en la derecha, con la punta hacia delante, a la vista en esos tramos."""
    o, k = it(n, nombre, size=.85), math.radians(25)
    hoja, filo = Vector((0, -math.cos(k), -math.sin(k))), Vector((0, math.sin(k), -math.cos(k)))
    en = lambda u, v: Matrix((u, v, u.cross(v))).transposed()
    r = en(hoja, filo) @ en(Vector((1, 0, 1)).normalized(), Vector((-1, 0, 1)).normalized()).transposed()
    p.hold(o, "Arm:Right:Lower", Vector((0, 0, -.06)) - r @ Vector((-.3, 0, -.3)) * .85, [math.degrees(v) for v in r.to_euler("XYZ")])
    return vis(o, *tramos)


def humo(n, at, f, alto=1, ancho=.5):
    """Humo de muerte del juego (`poof`): 20 nubes que nacen a la vez, frenan y suben, pasan de generic_7 a generic_0 y duran cada una lo suyo. En el juego, de 1 a 4 segundos; aquí la última acaba a los 2,7 s, o antes del corte."""
    rnd, hasta, nubes = random.Random(f), min(80, SHOTS[n][1] - f), 20
    vidas = [1.5 * (int(16 / (.2 + .8 * (i + .5) / nubes)) + 2) for i in range(nubes)]
    corta = min(vidas[-1], hasta / 2)
    vidas = [corta + (hasta - corta) * (v - vidas[-1]) / (vidas[0] - vidas[-1]) for v in vidas]
    for vida in vidas:
        p = Vector(at) + Vector((rnd.uniform(-ancho, ancho), rnd.uniform(-ancho, ancho), rnd.uniform(0, alto)))
        v = Vector([rnd.gauss(0, .02) + rnd.uniform(-.05, .05) for _ in range(3)])

        def sitio(g, p=p, v=v):
            t = (g - f) / 1.5
            frena = 10 * (1 - .9 ** t)
            return p + v * frena + Vector((0, 0, .036 * (t - frena)))
        cortes, gris = [round(vida * i / 8) for i in range(9)], rnd.choice((180, 205, 230, 255))
        apaga(n, "humo", f, sitio, [(_chispa(f"generic_{7 - i}", gris), b - a) for i, (a, b) in enumerate(zip(cortes, cortes[1:]))])


def vis_mob(m, *tramos):
    for o in m.meshes:
        vis(o, *tramos)
    return m


def caidas(n, e):
    """Lo que S.Lugar no dibuja del ichor: los costados de los chorros y la superficie de los bloques inundados (vetas, escalones)."""
    c, L = e.lugar._celdas("the_sift:ichor"), e.lugar
    moja = [i for i, t in enumerate(L.ids) if "ichorlogged=true" in t]
    agua = {tuple(int(v) for v in p) for p in np.argwhere(np.isin(L.A, moja)) + L.esq}
    q = [[(x, -z - 1, y + .875), (x + 1, -z - 1, y + .875), (x + 1, -z, y + .875), (x, -z, y + .875)] for x, y, z in agua if (x, y + 1, z) not in c | agua]
    o = S.plano(SH[n], f"C{n:02d}.inundado", q, S.ichor_material())
    o.matrix_world, o.visible_shadow = e.matriz, False
    for eje, lados in (("x", ((1, 0), (0, 0))), ("z", ((0, 1), (0, 0)))):
        q = []
        for x, y, z in c:
            if (x, y - 1, z) not in c:
                continue
            for dx, dz in lados:
                a, b = (x + dx, x + dx) if eje == "x" else (x, x + 1), (-z, -z - 1) if eje == "x" else (-z - dz, -z - dz)
                q.append([(a[0], b[0], y - .125), (a[1], b[1], y - .125), (a[1], b[1], y + 1), (a[0], b[0], y + 1)])
        if q:
            o = S.plano(SH[n], f"C{n:02d}.caidas_{eje}", q, S.ichor_material())
            o.matrix_world, o.visible_shadow = e.matriz, False


def utileria(n, celdas, nombre, loc=(0, 0, 0), rz=0):
    """Bloques del juego; `loc` es el centro de la base de la celda (0, 0, 0)."""
    o = M.bloques(SH[n], celdas, f"C{n:02d}.{nombre}")
    o.data.transform(Matrix.Translation((-.5, .5, 0)))
    o.location, o.rotation_euler.z = loc, math.radians(rz)
    return o


def cofre(n, loc, abre, rz=0, textura=None, **k):
    """Cofre que abre la tapa en el cuadro `abre`."""
    c = mob(n, "cofre", textura)
    c.play([(SHOTS[n][0], dict(k, loc=loc, rz=rz)), (abre, {}), (abre + 10, dict(tapa=(-75, 0, 0)))], [])
    return c


def sale(o, f, a, b, dura=15, hasta=None):
    """Objeto que sube de a hasta b desde el cuadro f y se queda a la vista hasta `hasta`."""
    move(o, [(f, dict(loc=a)), (f + dura, dict(loc=b))])
    return vis(o, (f, hasta or max(b for a, b in SHOTS.values() if a <= f)))


@functools.lru_cache(None)
def _casa():
    """Casa de ep03 con texturas Bare Bones, sin las trampillas al pie de la cama (como en ep04), sin el alero del norte y con la ventana de la cama ampliada."""
    with bpy.data.libraries.load(str(CASA)) as (a, b):
        b.objects = ["House_Hero"]
    o = b.objects[0]
    tinte = dict({k: GRASS for k in ("grass_block_top", "short_grass", "fern", "tall_grass_bottom", "tall_grass_top")}, oak_leaves=LEAF, vine=LEAF, birch_leaves=(128, 167, 85), spruce_leaves=(97, 153, 97))
    for m in {m for m in o.data.materials if m}:
        k = m.name.split(".")[0]
        if (Path(L.TX) / f"block/{k}.png").exists():
            for t in m.node_tree.nodes:
                if t.type == "TEX_IMAGE":
                    t.image = M.textura("minecraft:block/" + k, tinte.get(k))
        S.con_niebla(m.node_tree, next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED"))
    bm = bmesh.new()
    bm.from_mesh(o.data)

    def sobra(c):
        x, y, z = o.matrix_basis @ c.calc_center_median()
        pie = o.data.materials[c.material_index].name.startswith("spruce_trapdoor") and -10.05 < x < -9.8 and -12.05 < y < -8.95 and 5.95 < z < 7.05
        alero = x < -3.6 and -7.05 < y < 12 and z < 7.6
        marco = -8.01 < y < -6.99 and VANO[0] - 1.01 < x < VANO[1] + 1.01 and VANO[2] - 1.01 < z < VANO[3] + 1.01 and (o.data.materials[c.material_index].name.startswith("spruce_planks") or y > -7.01)
        fachada = -6.99 < y < -5.89 and -14.01 < x < -6.99 and 5.99 < z < 10.99
        return pie or alero or marco or fachada or (VANO[0] < x < VANO[1] and -8.45 < y < -5.9 and VANO[2] < z < VANO[3])
    bmesh.ops.delete(bm, geom=[c for c in bm.faces if sobra(c)], context="FACES")
    bm.to_mesh(o.data)
    bm.free()
    return o


VANO = (-12, -9, 7, 10)
POSTE, VIGA, OSCURA = "minecraft:stripped_spruce_log[axis=y]", "minecraft:stripped_spruce_log[axis=x]", "minecraft:dark_oak_planks"
FAROL, FLORES = "minecraft:lantern[hanging=true]", "minecraft:flowering_azalea_leaves"
VENTANAL = {
    **{(x, z, 7): POSTE for x in (-13, -9) for z in range(6, 11)},
    **{(x, 10, 7): VIGA for x in range(*VANO[:2])},
    **{(x, 6, 7): "minecraft:spruce_planks" for x in range(*VANO[:2])},
    **{(x, z, 6): POSTE for x in (-14, -8) for z in range(6, 10)},
    **{(x, 10, 6): OSCURA for x in range(-14, -7)},
    **{(x, 10, 5): FAROL for x in (-14, -8)},
    **{(x, 6, 6): FLORES for x in (-13, -9)},
    (-9, 7, 8): "minecraft:potted_red_tulip",
}
assert not any(k in b for b in VENTANAL.values() for k in ("slab", "stairs", "trapdoor")), "la ventana va con bloques completos"


@functools.lru_cache(None)
def _vidrio():
    """Los paneles de vidrio del vano conectados en una sola hoja: la textura del juego con el borde solo por fuera, una cara hacia cada lado."""
    x0, x1, z0, z1 = VANO
    im = M.textura("minecraft:block/glass")
    a = np.empty(len(im.pixels), np.float32)
    im.pixels.foreach_get(a)
    a = a.reshape(im.size[1], im.size[0], 4)
    n = len(a)
    b = np.zeros((n * (z1 - z0), n * (x1 - x0), 4), np.float32)
    b[[0, -1]] = b[:, [0, -1]] = a[0, 0]
    m = n // 2
    for f in (slice(0, m), slice(-m, None)):
        for c in (slice(0, m), slice(-m, None)):
            b[f, c] = a[f, c]
    mat = L.material("m_vidrio_conectado", L.save_img("vidrio_conectado", b[::-1]), alpha=True)
    mat.use_backface_culling = True
    me = bpy.data.meshes.new("vidrio")
    q = [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]
    me.from_pydata([(x, -7.4375, z) for x, z in q[::-1]] + [(x, -7.5625, z) for x, z in q], [], [(0, 1, 2, 3), (4, 5, 6, 7)])
    uv = me.uv_layers.new(name="UVMap").data
    for l in me.loops:
        x, _, z = me.vertices[l.vertex_index].co
        uv[l.index].uv = ((x - x0) / (x1 - x0), (z - z0) / (z1 - z0))
    me.materials.append(mat)
    return me


@functools.lru_cache(None)
def _loma():
    """Patio de la casa: una loma de pasto a la altura del segundo piso, pegada a la pared de la ventana."""
    b, rnd = Build("loma"), random.Random(7)
    alto = lambda x, y: LOMA + max(0, int((y - 9) / 4)) + max(0, int((-19 - x) / 4))
    mc_sets.ground(b, alto, -34, -3, -7, 26)
    for x, y in ((-17, 9), (-7, 12), (-22, 4), (-13, 17), (-27, 13)):
        mc_sets.tree(b, x, y, alto(x, y), rnd.choice((5, 6)))
    mc_sets.flora(b, alto, -20, -4, -5, 14, rnd, 60, lambda x, y: not (-14 < x < -7 and y < 4))
    o = b.done(bpy.context.scene.collection)
    bpy.context.scene.collection.objects.unlink(o)
    return o


def casa(n):
    """Cuarto del segundo piso y la loma del patio al otro lado de su ventana."""
    for o in (_casa(), _loma()):
        c = o.copy()
        c.name = f"C{n:02d}.{o.name}.terreno"
        SH[n].objects.link(c)
        for m in o.data.materials:
            if "water" in m.name or "stained_glass" in m.name:
                m.use_transparent_shadow = False
    M.bloques(SH[n], VENTANAL, f"C{n:02d}.ventana.terreno")
    v = bpy.data.objects.new(f"C{n:02d}.vidrio", _vidrio())
    v.visible_shadow = False
    v["abierta_ok"] = "hoja de vidrio: una cara hacia cada lado"
    SH[n].objects.link(v)


def luz_cuarto(n):
    lamp(SH[n], "POINT", (-9.0, -10.6, 9.3), (-9.6, -10.5, 6), 130, (1, .74, .46))
    lamp(SH[n], "AREA", (-7, -12.6, 9), (-9.6, -10.5, 6.2), 120, (.6, .72, 1), 2)


def luz_patio(n):
    lamp(SH[n], "AREA", (-6, 6, 14), (-10.5, -3, 7), 900, (.55, .72, 1), 5)
    lamp(SH[n], "POINT", (-10.5, -8.4, 8.6), (-10.5, -4, 7), 60, (1, .68, .36))


def luce(textura, fuerza):
    """La textura del juego se ilumina con sus propios colores, sin tocar su parte transparente."""
    m = next(m for m in bpy.data.materials if m.name.startswith("m_mundo_") and m.name.endswith(textura))
    p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    m.node_tree.links.new(p.inputs["Base Color"].links[0].from_socket, p.inputs["Emission Color"])
    p.inputs["Emission Strength"].default_value = fuerza


def sombra_del_juego(m):
    """Oscurece cada cara según hacia dónde mira, como el juego: arriba 1, norte y sur 0,8, este y oeste 0,6."""
    nt = m.node_tree
    p = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    color = p.inputs["Base Color"].links[0].from_socket
    g, a, d, c = nt.nodes.new("ShaderNodeNewGeometry"), *(nt.nodes.new("ShaderNodeVectorMath") for _ in range(3))
    a.operation, d.operation, c.operation = "ABSOLUTE", "DOT_PRODUCT", "SCALE"
    d.inputs[1].default_value = (.6, .8, 1)
    nt.links.new(g.outputs["True Normal"], a.inputs[0])
    nt.links.new(a.outputs["Vector"], d.inputs[0])
    nt.links.new(color, c.inputs[0])
    nt.links.new(d.outputs["Value"], c.inputs["Scale"])
    nt.links.new(c.outputs["Vector"], p.inputs["Base Color"])
