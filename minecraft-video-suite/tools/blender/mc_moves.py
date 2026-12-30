"""Actuaciones y trucos de cámara aprobados en test-1.0-mc, listos para usar en cualquier plano.

    ch(4, "player").play(gesto("huevazo_cara", 137) + [...], cadencia)
gesto(nombre, cuadro, loc, rz) devuelve las poses clave a partir de ese cuadro, en ese lugar y con ese giro.
Las poses se heredan: después de un gesto basta escribir lo que cambia. Índice con el plano donde se ve cada uno: docs/PIEZAS.md.
"""
from mc_episode import *

SIT = dict(ll=(-88, -8, 0), lr=(-88, 8, 0))
TABLE = ("oak_planks", "crafting_table_front", "crafting_table_top")
SADDLE = (0, .42, 1.42)

GESTOS = {
    # Golpe por la espalda; se lleva la mano a la nuca mientras gira 185°. C6 los primeros 12 cuadros
    "golpe_nuca": [
        (0, dict(loc=(0, 0, 0), pitch=10, head=(34, 0, 6), al=(28, -14, 0), ar=(22, 14, 0), ll=(-24, 0, 0), lr=(18, 0, 0))),
        (6, dict(pitch=6, head=(26, 0, 4), al=(16, -10, 0), ar=(12, 10, 0))),
        (14, dict(pitch=2, head=(8, 0, 10), al=(3, -5, 0), ar=(-14, 6, 0), ll=(-8, 0, 0), lr=(6, 0, 0))),
        (18, dict(pitch=0, head=(2, 0, 34), ar=(-40, 4, 0), ll=(0, 0, 0), lr=(0, 0, 0))),
        (22, dict(loc=(0, 0, .03), rz=42, head=(0, 0, 44), ar=(-76, 6, 0), ll=(14, 0, 0), lr=(-16, 0, 0))),
        (26, dict(loc=(0, 0, 0), rz=94, head=(0, 0, 42), ar=(-120, 10, 0), ll=(0, 0, 0), lr=(0, 0, 0))),
        (30, dict(loc=(0, 0, .03), rz=146, head=(3, 0, 28), ar=(-170, 18, 0), ll=(-14, 0, 0), lr=(14, 0, 0))),
        (34, dict(loc=(0, 0, 0), rz=180, head=(8, 0, 4), ar=(-212, 24, 0), al=(0, -6, 0), ll=(0, 0, 0), lr=(0, 0, 0))),
        (37, dict(rz=185, head=(10, 0, -8)))],
    # Mira a los dos lados y encoge los hombros
    "busca_culpable": [
        (0, dict(head=(4, 0, 32))), (3, {}), (6, dict(head=(6, 0, -34), ar=(-206, 22, 0))), (9, {}),
        (11, dict(ar=(-100, 10, 0), head=(0, 0, 0))), (13, dict(ar=(-28, 42, 0), al=(-28, -42, 0), loc=(0, 0, .05), head=(4, 10, 0))), (17, {})],
    # Impacto de frente, dos golpes más y cae de espaldas. C6 los primeros 12 cuadros
    "huevazo_cara": [
        (0, dict(pitch=-12, head=(-30, 0, 8), al=(-30, -65, 0), ar=(-20, 75, 0))), (6, dict(pitch=-18, loc=(0, -.1, 0), ll=(-20, 0, 0))), (12, dict(pitch=-24, loc=(0, -.2, .02), ll=(-32, 0, 0))),
        (18, dict(pitch=-52, al=(-90, -60, 0), ar=(-80, 60, 0))), (23, dict(pitch=-86, loc=(0, -.2, .14), ll=(-48, 0, 0), al=(-150, -30, 0), ar=(-150, 30, 0))),
        (27, dict(ll=(-86, 0, 0), lr=(-20, 0, 0))), (33, dict(ll=(-80, 0, 0)))],
    # Saluda con la mano y la baja al ver que pasan de largo
    "saludo_ignorado": [
        (0, dict(loc=(0, 0, 0), rz=62, al=(0, -5, 0), ar=(0, 5, 0), head=(-10, 0, 0))), (10, {}), (14, dict(al=(-90, 20, 0))), (18, dict(al=(-152, 24, 0), head=(-6, 0, 0))), (22, dict(al=(-138, 34, 0))), (26, dict(al=(-152, 24, 0), head=(-6, 0, 16)))],
    # Sube las dos manos y se palpa la cabeza. C3
    "palpa_calva": [
        (0, dict(loc=(0, 0, 0), rz=0, al=(0, -4, 0), ar=(0, 4, 0), head=(-4, 0, 0))), (6, {}), (12, dict(al=(-85, -6, 0), ar=(-85, 6, 0), head=(2, 0, 0))), (18, dict(al=(-150, -20, 0), ar=(-150, 20, 0), head=(6, 0, 0))),
        (24, dict(al=(-136, -18, 0))), (27, dict(al=(-150, -20, 0), ar=(-136, 18, 0))), (30, dict(ar=(-150, 20, 0))), (42, dict(head=(9, 0, 0)))],
    # Se le caen los brazos
    "decepcion": [
        (0, dict(loc=(0, 0, 0), pitch=0, ll=(-8, 0, 0), lr=(0, 0, 0), al=(0, -84, 0), ar=(0, 84, 0), head=(-8, 0, 0))), (4, {})],
    # Lo golpea la proa por detrás: susto, giro, golpe, caída y asiento, paso a paso. La proa pega 12 cuadros después; C1 desde el 15
    "sube_al_bote": [
        (0, dict(pitch=-8, al=(-150, 30, 0), ar=(-150, -30, 0), head=(-12, 0, 0))), (4, {}),
        (6, dict(rz=40, pitch=0, loc=(0, 0, .08), al=(-140, 40, 0), ar=(-140, -40, 0), head=(0, 0, -20), ll=(-14, 0, 0), lr=(12, 0, 0))), (8, dict(rz=-30, head=(0, 0, -20), ll=(12, 0, 0), lr=(-14, 0, 0))),
        (10, dict(rz=-90, loc=(0, 0, 0), pitch=10, head=(-4, 0, 0), ll=(-34, 0, 0), lr=(28, 0, 0), al=(-60, -30, 0), ar=(-60, 30, 0))),
        (12, dict(loc=(0, 0, .12), pitch=-12, head=(-20, 0, 0), ll=(-52, 0, 0), lr=(-40, 0, 0), al=(-100, -50, 0), ar=(-100, 50, 0))), (14, {}),
        (16, dict(loc=(.04, 0, .26), pitch=-22, ll=(-78, -8, 0), lr=(-78, 8, 0), al=(-140, 40, 0), ar=(-140, -40, 0))), (18, dict(loc=(.05, 0, .02), pitch=-14, head=(-6, 0, 0))),
        (20, dict(loc=(.03, 0, -.42), pitch=-4, head=(18, 0, 0), al=(-66, -24, 0), ar=(-66, 24, 0), **SIT)), (22, dict(loc=(-.01, 0, -.35), head=(8, 0, 0))),
        (24, dict(loc=(-.05, 0, -.42), pitch=0, head=(0, 0, 0), al=(-20, 0, 0), ar=(-20, 0, 0))), (28, dict(loc=(-.15, 0, -.42)))],
    # De pie, mira a un lado, al otro y arriba mientras se cierra la celda. C3
    "mira_paredes": [
        (0, dict(loc=(0, 0, 0), ll=(0, 0, 0), lr=(0, 0, 0), al=(-10, 0, 0), ar=(-10, 0, 0))), (9, {}), (12, dict(head=(-20, 0, -50))), (18, {}), (22, dict(head=(-20, 0, 50))), (25, dict(head=(-34, 0, 10))),
        (30, dict(head=(-62, 0, 0), al=(-24, 0, 0), ar=(-24, 0, 0))), (40, dict(head=(-70, 0, 0)))],
    # Extiende el objeto de la mano derecha e insiste. C3
    "ofrece": [
        (0, dict(loc=(0, 0, 0), rz=0, ar=(-30, 0, 0), head=(0, 0, 0))), (6, dict(ar=(-86, 0, 0))), (9, dict(ar=(-78, 0, 0), head=(4, 0, -8))), (30, {}), (36, dict(ar=(-84, 0, 0), pitch=5, head=(-4, 0, -8))), (43, {})],
    # Se inclina, mira la oferta y la rechaza
    "aldeano_evalua": [
        (0, {}), (8, dict(pitch=10, head=(18, 0, 0))), (18, dict(pitch=9, head=(14, 0, 6))), (24, dict(pitch=-3, head=(-6, 0, 0))), (31, dict(pitch=0, head=(0, 0, 0)))],
    # Ve el objeto, se agacha y salta con los brazos arriba. C1
    "aldeano_celebra": [
        (0, {}), (5, dict(rz=240, pitch=8, head=(16, 0, 0))), (8, dict(pitch=12, loc=(-.02, .15, -.04), al=(30, 0, 0), ar=(30, 0, 0))),
        (11, dict(rz=300, pitch=0, loc=(-.04, .25, .3), al=(-100, -14, 0), ar=(-100, 14, 0))), (14, dict(rz=332, loc=(-.06, .3, .52), al=(-165, -18, 0), ar=(-165, 18, 0), head=(-14, 0, 0))), (17, dict(loc=(-.06, .3, .34))), (20, dict(loc=(-.06, .3, 0), pitch=5)),
        (24, dict(loc=(-.06, .3, .26), pitch=0)), (28, dict(loc=(-.06, .3, 0))), (34, dict(loc=(-.06, .3, .04)))],
    # Toma algo con la derecha y lo levanta para verlo
    "recibe_y_mira": [
        (0, {}), (4, dict(ar=(-72, 14, 0), head=(20, 0, 0))), (8, {}), (12, dict(ar=(-120, 6, 0), head=(0, 0, 0))), (16, dict(ar=(-160, 2, 0), head=(-6, 0, 0))), (22, {})],
    # Aldeano que se acerca y da dos palmadas en la cabeza (+15 y +24). loc es el lugar de quien las recibe
    "palmada": [
        (0, dict(loc=(.86, -1.0, .04), rz=-140)), (6, dict(loc=(.88, -.62, 0), rz=-122, al=(-100, 10, 0))),
        (11, dict(al=(-166, 16, 0), pitch=2)), (15, dict(al=(-148, 16, 0), pitch=7)), (19, dict(al=(-166, 16, 0), pitch=3)), (24, dict(al=(-148, 16, 0), pitch=7)), (32, dict(al=(-152, 16, 0), pitch=6))],
    # La cabeza baja con cada palmada (+2 y +11)
    "recibe_palmada": [
        (0, {}),
        (2, dict(head=(10, 0, 0))), (6, dict(head=(-4, 0, 0))), (9, {}), (11, dict(head=(10, 0, 0))), (15, dict(head=(-6, 0, 0))), (19, {})],
    # Levanta la cara hacia lo que cae y se queda. C6 desde el 6
    "mira_arriba": [
        (0, {}),
        (3, dict(head=(-20, 0, 0))), (6, dict(head=(-40, 0, 0))), (19, {})],
    # Se gira, mira a cámara y lleva el ala atrás con el huevo; lo suelta en +42. C1
    "gallina_apunta": [
        (0, dict(loc=(0, 0, 0), rz=30, pitch=22, head=(24, 0, 0), wr=(0, 40, 0), wl=(0, -6, 0))), (3, {}), (9, dict(rz=14, pitch=-3, head=(-6, 0, -14))), (14, dict(pitch=0, wr=(0, 70, 0))),
        (20, dict(pitch=6, wr=(-10, 105, 0))), (24, dict(pitch=9, wr=(-20, 124, 0), wl=(0, -14, 0), head=(-10, 0, -14))), (36, dict(pitch=7, wr=(-24, 128, 0))),
        (40, {}), (42, dict(pitch=20, wr=(-70, 70, 0)))],
    # Entra a saltos y da dos tijeretazos (+20 y +32). loc es el lugar del corte
    "oveja_esquila": [
        (0, {}), (4, dict(loc=(2.2, 0, .5))), (8, dict(loc=(1.5, 0, .42))), (12, dict(loc=(.8, 0, .5))), (16, dict(loc=(.3, 0, .42), head=(12, 0, 0))),
        (20, dict(head=(34, 0, 0), loc=(-.22, 0, .42))), (24, dict(head=(22, 0, 0), loc=(.26, 0, .42))), (28, dict(head=(8, 0, 0))), (32, dict(head=(36, 0, 0), loc=(-.24, 0, .42))),
        (38, dict(head=(26, 0, 0), loc=(.34, 0, .42))), (51, dict(head=(22, 0, 0), pitch=-30))],
}


def gesto(name, f0, loc=(0, 0, 0), rz=0):
    turn, out = Matrix.Rotation(math.radians(rz), 3, "Z"), []
    for f, k in GESTOS[name]:
        k = dict(k)
        if "loc" in k:
            k["loc"] = Vector(loc) + (turn @ Vector(k["loc"]) if rz else Vector(k["loc"]))
        if "rz" in k:
            k["rz"] += rz
        out.append((f0 + f, k))
    return out


def smooth(f, a, b):
    """0 a 1 entre los cuadros a y b, con arranque y llegada suaves."""
    t = max(0, min(1, (f - a) / (b - a)))
    return t * t * t * (t * (6 * t - 15) + 10)


def tiembla(keys, pisadas, a=.004, b=.004):
    """Temblor suave de cámara en cada pisada: baja, rebota y se apaga en 7 cuadros. keys = un cuadro por clave;
    a y b: fuerza en la primera y la última pisada, como fracción del alto del cuadro."""
    out = []
    for f, loc, tgt, lens in keys:
        loc, tgt = Vector(loc), Vector(tgt)
        alto, lado = (tgt - loc).length * 36 / lens, (tgt - loc).cross(Vector((0, 0, 1))).normalized()
        for i, p in enumerate(pisadas):
            if 0 <= f - p < 7:
                k = (1, .2, -.6, -.25, .3, .1, -.1)[f - p] * alto * (a + (b - a) * i / max(1, len(pisadas) - 1))
                tgt = tgt + Vector((0, 0, k)) + lado * k * (.35 if i % 2 else -.35)
        out.append((f, loc, tgt, lens))
    return out


def dolly(n, lejos, cerca, lente, alto, mira, x=(0, 0)):
    """Dolly zoom de todo el plano, sin frenar hasta el corte: de `lejos` a `cerca` del sujeto (en y = 0).
    lente: milímetros por metro de distancia; alto y mira: alturas de cámara y de objetivo. Todo en pares (inicio, fin)."""
    (a, b), keys = SHOTS[n], []
    for f in range(a, b + 1):
        t = (f - a) / (b - a)
        big, z, m, s = (p + (q - p) * t for p, q in (lente, alto, mira, x))
        d = lejos * (cerca / lejos) ** t
        keys.append((f, (s, -d, z), (s, 0, m), big * d))
    return camera(n, keys, "LINEAR")


def lanza(n, name, f0, f1, a, b, h, spin, size=.36, hasta=None):
    """Objeto en vuelo parabólico; desaparece en el golpe."""
    return vis(arc(it(n, name, size=size), f0, f1, a, b, h, spin), (f0, hasta or f1 - 1))


def rider(n):
    """Cerdo montando a un jugador, con la caña por delante. Mueve el objeto vacío; el cerdo va en seat(giro)."""
    g = bpy.data.objects.new(f"montura{n}", None)
    SH[n].objects.link(g)
    h, p = ch(n, "player", "alex"), ch(n, "pig")
    h.root.parent = p.root.parent = g
    s = it(n, "carrot_on_a_stick", size=.95)
    s.scale.x *= -1
    p.hold(s, "Head", (0, -.62, .1), (0, 0, 90))
    return g, h, p


def seat(a):
    return Matrix.Rotation(math.radians(a), 3, "Z") @ Vector(SADDLE)


def corre(f0, f1, a, b, **k):
    """Carrera de a hasta b con los brazos en alto."""
    return [(f, dict(p, al=(-168 + (8 if i % 2 else -8), 26, 0), ar=(-168 + (-8 if i % 2 else 8), -26, 0))) for i, (f, p) in enumerate(
        walk(f0, f1, 12, a, b, amp=38, bob=.07, arms=False, **k))]


def picotea(frames):
    """Gallina que disimula: baja a picotear en cada cuadro de la lista."""
    return [k for f in frames for k in ((f, dict(pitch=28, head=(52, 0, 0))), (f + 3, dict(pitch=20, head=(22, 0, 0))))]


def rowing(r, oars, v, strokes, T, cad):
    """Remero: una palada de T cuadros en cada cuadro de la lista. r, oars = boat(SH[n])."""
    keys, ok = [], ([], [])
    for f in strokes:
        for t, a, tilt, arm in ((0, 26, 28, -84), (.5, -22, 28, -46), (.75, 4, 6, -58)):
            g = f + round(T * t)
            keys.append((g, dict(al=(arm, 0, 0), ar=(arm, 0, 0), pitch=(arm + 62) * .22)))
            for i, s in enumerate((-1, 1)):
                ok[i].append((g, dict(rot=(-s * tilt, 0, s * a))))
    keys[0][1].update(loc=(.42, 0, -.38), rz=-90, head=(-6, 0, 0))
    v.root.parent = r
    v.play(keys, cad)
    for o, k in zip(oars, ok):
        move(o, k, "BEZIER")


def table(col):
    b = Build("mesa")
    b.cube(0, 0, 0, "table")
    o = b.done(col, origin=(.5, .5, 0))
    o.location = (0, -1, 0)
    return o


def hit(f, d):
    return [(f - d, dict(al=(-130, 0, 0), pitch=-3, head=(0, 0, 0))), (f, dict(al=(-62, 0, 0), pitch=11, head=(12, 0, 0)))]


def mine(*hits):
    """Golpes seguidos contra un bloque: sube en dos cuadros, pega en dos."""
    return [k for f in hits for k in ((f - 2, dict(al=(-115, 0, 0), pitch=2, head=(8, 0, 0))), (f, dict(al=(-66, 0, 0), pitch=9, head=(12, 0, 0))))]


def put(f, d):
    return [(f - d, dict(al=(-40, 0, 0), pitch=0)), (f, dict(al=(-78, 0, 0), pitch=8)), (f + 4, dict(al=(-4, 0, 0), pitch=0))]


def rompe(n, hits, at=(-.5, -1.5, 0), mats=TABLE):
    """Bloque que se rompe como en el juego: grietas y esquirlas en cada golpe, estallido en el último. No cambia de tamaño;
    ocultar el bloque desde el último golpe con only()."""
    x, y, z = at
    crack(n, at, hits[0], hits[-1] - 1)
    for f in hits[:-1]:
        chips(n, (x + .62, y - .06, z + .78), f, mats, 6, .2, .02, .08, f, 14, (0, -.012, 0))
    chips(n, (x + .5, y + .45, z + .5), hits[-1], mats, 48, .46, .035, .12, hits[-1], 20, (0, -.008, 0))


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
