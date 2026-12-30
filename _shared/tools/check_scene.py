"""Revisa un .blend antes de mostrar un borrador o gastar unidades de Colab. Sale con código 1 si hay fallos.

Uso: blender -b escena.blend --python-exit-code 1 -P ../_shared/tools/check_scene.py
FALLO: bloques que se encogen, extremidades dobladas, cámara a saltos, motion blur, planos sin cámara.
AVISO: cámara que se detiene antes del corte, personajes que atraviesan paredes, puertas o bloques del terreno, pies que resbalan, piezas pegadas en el mismo plano que parpadean,
utilería a la que le falta una cara, texturas estiradas (píxeles de un lado 1,5 veces más largos que los del otro), partículas cortadas en el aire por el corte o que desaparecen todas a la vez, arranques en falso (unos cuadros quietos y luego el gesto), personajes que giran por el lado largo, ichor a la vista que no suelta partículas, rayos de luz con la punta a la vista y objetos translúcidos que dan sombra, que multiplican el tiempo de render.
Excepciones a propósito, marcadas en la escena: objeto["encoge_ok"] = "motivo"; escena["motion_blur_ok"] = "motivo"; personaje["atraviesa_ok"] = "motivo" en su esqueleto;
objeto["pegado_ok"], objeto["abierta_ok"], esqueleto["patina_ok"], cámara["corta_ok"], cámara["calma_ok"], cámara["ichor_ok"], objeto["haz_ok"], objeto["estirado_ok"], raíz["gira_ok"] y objeto["sombra_ok"] = "motivo". Antes de poner una excepción, mirar el cuadro.
Lo que se mira con la cámara cuesta unos segundos por plano: REVISA=08,13 en el entorno revisa solo esos planos y REVISA=0, ninguno. Sin REVISA, todos.
colab-render.ps1 lo ejecuta solo antes de crear la máquina.
"""
import bpy
import math
import os
import sys
from contextlib import contextmanager
from itertools import product
from pathlib import Path
import numpy as np
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector
from mathutils.bvhtree import BVHTree

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sombras

BLOCK, STILL, PASO = .5, 4, 2
JUNTO, REJILLA, PIEZA, COLA, MONTON, CALMA, GESTO = .002, (100, 178), 120, 10, 12, (5, 14), 2.5
DENTRO, PATINA, ICHOR, SOL = .06, .35, 32, 100
VUELTA, RAPIDO, LENTO = 190, 30, 1.5
JUNTAS, GRANDE, SUBE, CERCA = 5, .08, .03, .15
ESTIRA, ESTIRA_MIN = 1.5, .2


def curves(o):
    """Las curvas de la ranura de o. El zoom comparte acción con el movimiento de su cámara, y action.fcurves solo da la primera ranura."""
    ad = o.animation_data
    if not (ad and ad.action and ad.action_slot):
        return []
    return [c for l in ad.action.layers for t in l.strips if (b := t.channelbag(ad.action_slot)) for c in b.fcurves]


def value(fcs, path, f, default):
    c = next((c for c in fcs if c.data_path == path), None)
    return c.evaluate(f) if c else default


def shrinks(o):
    fcs = curves(o)
    sc = [c for c in fcs if c.data_path == "scale"]
    if not sc or o.get("encoge_ok"):
        return None
    span = [max(p[i] for p in o.bound_box) - min(p[i] for p in o.bound_box) for i in range(3)] if o.type == "MESH" else [1, 1, 1]
    last = None
    for f in range(int(min(c.range()[0] for c in sc)), int(max(c.range()[1] for c in sc)) + 1):
        if value(fcs, "hide_render", f, o.hide_render):
            last = None
            continue
        size = max(abs(c.evaluate(f)) * span[c.array_index] for c in sc)
        if last and last >= BLOCK and size < last * .99:
            return f
        last = size
    return None


def bent(o):
    """Vértices repartidos entre huesos o atados al antebrazo o la pantorrilla del rig de jugador."""
    low = {g.index for g in o.vertex_groups if ":Lower" in g.name}
    return any(g.weight > .001 and g.group in low for v in o.data.vertices for g in v.groups)


def crossings(sc):
    """Primer y último cuadro en que cada personaje atraviesa una cara vertical del escenario (mallas set_*). Suelo y plantas no cuentan."""
    walls = []
    for o in sc.objects:
        if o.type == "MESH" and o.name.startswith("set_"):
            faces = [p.vertices[:] for p in o.data.polygons if max(abs(p.normal.x), abs(p.normal.y)) > .99]
            if faces:
                walls.append((o, faces))
    rigs = [(o, next(m.object for m in o.modifiers if m.type == "ARMATURE")) for o in sc.objects if o.type == "MESH" and any(m.type == "ARMATURE" and m.object for m in o.modifiers)]
    if not walls or not rigs:
        return {}
    tree = lambda o, faces, m: BVHTree.FromPolygons([m @ v.co for v in o.data.vertices], faces)
    fixed = {o: tree(o, faces, o.matrix_world) for o, faces in walls if not o.animation_data}
    now, hits = sc.frame_current, {}
    for f in range(sc.frame_start, sc.frame_end + 1, PASO):
        sc.frame_set(f)
        dg = bpy.context.evaluated_depsgraph_get()
        seen = [fixed.get(o) or tree(o, faces, o.evaluated_get(dg).matrix_world) for o, faces in walls if not o.evaluated_get(dg).hide_render]
        for o, rig in rigs:
            e = o.evaluated_get(dg)
            if e.hide_render or rig.get("atraviesa_ok"):
                continue
            me = e.to_mesh()
            if me.polygons:
                body = BVHTree.FromPolygons([e.matrix_world @ v.co for v in me.vertices], [p.vertices[:] for p in me.polygons])
                if any(body.overlap(w) for w in seen):
                    hits.setdefault(rig.name, []).append(f)
            e.to_mesh_clear()
    sc.frame_set(now)
    return {n: (fs[0], fs[-1]) for n, fs in hits.items()}


def shots(sc):
    m = sorted((m for m in sc.timeline_markers if m.camera), key=lambda m: m.frame)
    ends = [x.frame - 1 for x in m[1:]] + [sc.frame_end]
    return [(x.name, x.camera, x.frame, e) for x, e in zip(m, ends)]


def estirada(o):
    """Cuánto más largos son los píxeles de la textura de un lado de una cara que del otro, en la peor cara."""
    if o.type != "MESH" or o.get("estirado_ok") or not o.data.uv_layers.active:
        return 0
    uv, peor = o.data.uv_layers.active.data, 0
    for p in o.data.polygons:
        m = o.data.materials[p.material_index] if p.material_index < len(o.data.materials) else None
        image = m and m.use_nodes and next((n.image for n in m.node_tree.nodes if n.type == "TEX_IMAGE" and n.interpolation == "Closest" and n.image and not n.inputs["Vector"].is_linked), None)
        if not image or p.loop_total != 4:
            continue
        a, b, _, d = (o.matrix_world @ o.data.vertices[v].co for v in p.vertices)
        ua, ub, _, ud = (uv[i].uv for i in p.loop_indices)
        lados = [((b - a).length, ub - ua), ((d - a).length, ud - ua)]
        if min(largo for largo, _ in lados) < ESTIRA_MIN:
            continue
        x, y = (Vector((v.x * image.size[0], v.y * image.size[1])).length / largo for largo, v in lados)
        if min(x, y):
            peor = max(peor, max(x, y) / min(x, y))
    return peor


def raiz(o):
    while o.parent:
        o = o.parent
    return o


def plana(o):
    return min(o.dimensions) < 1e-4


def visible(o, f):
    return value(curves(o), "hide_render", f, o.hide_render) < .5


def pegadas(sc, a, b):
    """{(pieza, pieza): (cuadro, puntos)}: superficies de dos piezas en el mismo plano y a la vista, que parpadean al moverse la cámara; y {pieza: (cuadro, puntos)}: cajas a las que les falta una cara y se ven por dentro.
    Lanza una rejilla de rayos desde la cámara al principio, en medio y al final del plano."""
    juntas, huecas, dg = {}, {}, None
    for f in sorted({a, (a + b) // 2, b}):
        sc.frame_set(f)
        dg = bpy.context.evaluated_depsgraph_get()
        cam = sc.camera.evaluated_get(dg)
        M, marco = cam.matrix_world, cam.data.view_frame(scene=sc)
        ojo, (x1, y1, z), (x0, y0) = M.translation.copy(), marco[0], marco[2][:2]
        rayos = [(M.to_3x3() @ Vector((x0 + (x1 - x0) * (i + .5) / REJILLA[0], y0 + (y1 - y0) * (j + .5) / REJILLA[1], z))).normalized() for i in range(REJILLA[0]) for j in range(REJILLA[1])]
        toques = {}
        for r in rayos:
            ok, p, n, cara, o, _ = sc.ray_cast(dg, ojo + r * cam.data.clip_start, r, distance=60)
            if ok:
                toques.setdefault(o.name, []).append((p, r, n))
        mallas = {i.object.name: (i.object, i.matrix_world.copy()) for i in dg.object_instances if not i.is_instance and i.object.type == "MESH" and not i.object.hide_render and len(i.object.data.polygons)}
        puntos = {n: np.array([p for p, _, _ in ps], float) for n, ps in toques.items()}
        for nombre, (o, m) in mallas.items():
            if o.get("pegado_ok"):
                continue
            esq = [m @ Vector(c) for c in o.bound_box]
            lo, hi = ([g(e[k] for e in esq) + s for k in range(3)] for g, s in ((min, -.01), (max, .01)))
            inv = m.inverted()
            giro = inv.to_3x3()
            for otro, ps in toques.items():
                if otro == nombre or (puntos[otro].max(0) < lo).any() or (puntos[otro].min(0) > hi).any():
                    continue
                if otro not in mallas or mallas[otro][0].get("pegado_ok") or raiz(o) == raiz(mallas[otro][0]) or plana(o) and plana(mallas[otro][0]):
                    continue
                n_ = 0
                for i in np.flatnonzero(((puntos[otro] >= lo) & (puntos[otro] <= hi)).all(1)):
                    p, r, n = ps[i]
                    roce = JUNTO / max(.05, abs(r.dot(n)))
                    d = giro @ r
                    ok, q, nq, _ = o.ray_cast(inv @ (p - r * roce), d.normalized(), distance=2 * roce * d.length)
                    n_ += ok and abs((giro.transposed() @ nq).normalized().dot(n)) > .99
                if n_ >= 2:
                    k = tuple(sorted((nombre, otro)))
                    if n_ > juntas.get(k, (0, 0))[1]:
                        juntas[k] = (f, n_)
        for nombre, ps in toques.items():
            o = mallas[nombre][0] if nombre in mallas else None
            if not o or plana(o) or len(o.data.polygons) > PIEZA or o.get("abierta_ok"):
                continue
            n_ = sum(r.dot(n) > .02 for _, r, n in ps)
            if n_ >= 2 and n_ > huecas.get(nombre, (0, 0))[1]:
                huecas[nombre] = (f, n_)
    return juntas, huecas


def apurados(sc, a, b):
    """{(nombre, "aparece" o "desaparece", cuadro): cuántos}: lo que entra o sale a menos de COLA cuadros del corte."""
    out = {}
    for o in bpy.context.view_layer.objects:
        c = next((c for c in curves(o) if c.data_path == "hide_render"), None)
        if not c or o.type not in ("MESH", "EMPTY"):
            continue
        v = [c.evaluate(f) < .5 for f in range(b - COLA, b + 1)]
        for i in range(1, len(v)):
            if v[i] != v[i - 1] and v[i]:
                k = (o.name.rstrip("0123456789").rstrip("."), "aparece", b - COLA + i)
                out[k] = out.get(k, 0) + 1
    return out


def cortadas(a, b):
    """{cuadro: cuántas} partículas que miran a la cámara y desaparecen a la vez en el aire, antes del corte, sin que otra más pequeña siga en su sitio."""
    nacen, mueren = {}, {}
    for o in bpy.context.view_layer.objects:
        if not any(c.type == "COPY_ROTATION" for c in o.constraints):
            continue
        fcs = curves(o)
        v = [f for f in range(a, b + 1) if value(fcs, "hide_render", f, o.hide_render) < .5]
        z = next((c for c in fcs if c.data_path == "location" and c.array_index == 2), None)
        if not v or not z:
            continue
        en = lambda f: Vector([next((c.evaluate(f) for c in fcs if c.data_path == "location" and c.array_index == i), o.location[i]) for i in range(3)])
        nacen.setdefault(v[0], []).append(en(v[0]))
        ancho = max(max(p[i] for p in o.bound_box) - min(p[i] for p in o.bound_box) for i in range(2)) * abs(value(fcs, "scale", v[-1], o.scale.x))
        if v[-1] < b and ancho >= GRANDE and z.evaluate(v[-1]) > z.evaluate(v[0]) + SUBE:
            mueren.setdefault(v[-1], []).append(en(v[-1]))
    out = {f: sum(all((p - q).length > CERCA for q in nacen.get(f + 1, ())) for p in ps) for f, ps in mueren.items()}
    return {f: n for f, n in sorted(out.items()) if n >= JUNTAS}


def gesto(sc, a, b):
    """Movimiento por cuadro (grados, o centímetros de más de uno) del personaje que más se mueve en el plano."""
    raices = {}
    for o in bpy.context.view_layer.objects:
        if o.animation_data and o.type in ("ARMATURE", "EMPTY", "MESH"):
            raices.setdefault(raiz(o), []).append(o)
    vivos = [v for r, v in raices.items() if r.type == "EMPTY" and any(m.type == "MESH" and visible(m, a) for m in r.children_recursive) and len(r.children_recursive) > 3]
    peso = {"rotation_euler": 57.3, "rotation_quaternion": 114.6, "location": 90}
    fcs = [(c, p) for v in vivos for o in v for c in curves(o) for p in [peso.get(c.data_path.rsplit(".", 1)[-1], 0)] if p]
    x = [[c.evaluate(f) * p for c, p in fcs] for f in range(a, b + 1)]
    return [sorted((abs(p - q) for p, q in zip(x[i], x[i + 2])), reverse=True)[3] / 2 if len(fcs) > 3 else 0 for i in range(len(x) - 2)]


def vueltas(sc, a, b):
    """{personaje: (cuadro inicial, cuadro final, grados)} de quien da más de VUELTA grados seguidos en un mismo sentido en RAPIDO cuadros o menos: iba a un ángulo que tenía más cerca por el otro lado."""
    out = {}
    for o in sc.objects:
        if o.parent or not o.children or o.get("gira_ok"):
            continue
        z = next((c for c in curves(o) if c.data_path == "rotation_euler" and c.array_index == 2), None)
        if not z or not any(visible(h, f) for h in o.children_recursive if h.type == "MESH" for f in (a, (a + b) // 2, b)):
            continue
        g = np.degrees([z.evaluate(f) for f in range(a, b + 1)])
        d = np.array([math.remainder(x, 360) for x in np.diff(g)])
        ini = fin = None
        for i, x in enumerate(d):
            if abs(x) < LENTO:
                if ini is not None and i - fin > 2:
                    ini = None
                continue
            if ini is None or d[fin] * x < 0:
                ini = i
            fin = i
            while i - ini >= RAPIDO:
                ini += 1
            if abs(s := d[ini:i + 1].sum()) > max(VUELTA, abs(out.get(o.name, (0, 0, 0))[2])):
                out[o.name] = (a + ini, a + i + 1, s)
    return out


def cerca(o, r):
    """Función que descarta de golpe los puntos (en coordenadas de la malla) sin ninguna cara a menos de `r`: mira en una rejilla de cubos, así que puede dejar pasar alguno de más y nunca de menos."""
    me, r = o.data, r + .01
    co, ini, vert = np.empty(len(me.vertices) * 3, np.float32), np.empty(len(me.polygons), np.int32), np.empty(len(me.loops), np.int32)
    me.vertices.foreach_get("co", co)
    me.polygons.foreach_get("loop_start", ini)
    me.loops.foreach_get("vertex_index", vert)
    if not len(ini):
        return lambda p: np.zeros(len(p), bool)
    esq = co.reshape(-1, 3)[vert]
    lo, hi = np.minimum.reduceat(esq, ini) - r, np.maximum.reduceat(esq, ini) + r
    base, lado = lo.min(0), max(1, (hi - lo).max() / 4, ((hi.max(0) - lo.min(0)).prod() / 3e7) ** (1 / 3))
    lo, hi = ((x - base) // lado for x in (lo, hi))
    lo, hi = lo.astype(int), hi.astype(int)
    llena = np.zeros(hi.max(0) + 1, bool)
    for d in product(*map(range, (hi - lo).max(0) + 1)):
        llena[tuple(np.minimum(lo + d, hi).T)] = True

    def mira(p):
        c = ((p - base) // lado).astype(int)
        dentro = ((c >= 0) & (c < llena.shape)).all(1)
        dentro[dentro] = llena[tuple(c[dentro].T)]
        return dentro
    return mira


def cuerpos(sc, a, b):
    """Recorre el plano cada 2 cuadros. Devuelve ({personaje: {cuadro: piezas}} metidos de lado en un bloque del terreno y a la vista,
    {personaje: [(desde, hasta, bloques)]} con los dos pies resbalando por el suelo; solo el rig de jugador). El temblor y el giro en el sitio no cuentan: se mide lo que avanza."""
    vivos = [o for o in bpy.context.view_layer.objects if o.type == "MESH"]
    suelo = [(o, o.matrix_world.inverted(), cerca(o, .6)) for o in vivos if any(s in o.name for s in ("terreno", "refugio")) and visible(o, a)]
    gente = {}
    for o in vivos:
        r = raiz(o)
        if r.type == "EMPTY" and not plana(o) and len(o.data.vertices) < 3000:
            gente.setdefault(r, []).append((o, list({tuple(round(x, 2) for x in w.co): w.index for w in o.data.vertices}.values())))
    gente = {r: (v, next((o for o in r.children_recursive if o.type == "ARMATURE" and "Leg:Left:Lower" in o.pose.bones), None)) for r, v in gente.items() if len(v) > 3}
    dentro, pies = {}, {}
    for f in range(a, b + 1, 2):
        sc.frame_set(f)
        dg = bpy.context.evaluated_depsgraph_get()
        ojo = sc.camera.matrix_world.translation
        for r, (v, arm) in gente.items():
            v = [x for x in v if not x[0].hide_render]
            if not v:
                continue
            if arm and not arm.get("patina_ok"):
                pies.setdefault(r.name, []).append((f, [arm.matrix_world @ arm.pose.bones[f"Leg:{l}:Lower"].tail for l in ("Left", "Right")]))
            for o, unicos in v if suelo and not r.get("atraviesa_ok") else ():
                e = o.evaluated_get(dg)
                co, m = (e.data if any(k.type == "ARMATURE" for k in o.modifiers) else o.data).vertices, e.matrix_world
                todos = np.empty(len(co) * 3, np.float32)
                co.foreach_get("co", todos)
                todos = todos.reshape(-1, 3)[unicos]
                for s, inv, mira in suelo:
                    k = np.array(inv @ m)
                    for i in np.flatnonzero(mira(todos @ k[:3, :3].T + k[:3, 3])):
                        p = m @ co[unicos[i]].co
                        ok, q, n, _ = s.closest_point_on_mesh(inv @ p, distance=.6)
                        if not ok:
                            continue
                        q, n = s.matrix_world @ q, (s.matrix_world.to_3x3() @ n).normalized()
                        if abs(n.z) < .5 and (p - q).dot(n) < -DENTRO and abs((p - q).normalized().dot(n)) > .99:
                            d, u = q + n * .02 - ojo, world_to_camera_view(sc, sc.camera, q)
                            if u.z > 0 and 0 < u.x < 1 and 0 < u.y < 1 and not sc.ray_cast(dg, ojo, d.normalized(), distance=d.length)[0]:
                                dentro.setdefault(r.name, {}).setdefault(f, set()).add(o.name.split(".")[-1])
    resbala = {}
    for n, v in pies.items():
        bajo = sorted(min(p.z for p in ps) for _, ps in v)[len(v) // 12]
        for (f, p), (g, q) in zip(v, v[1:]):
            if g - f == 2 and min((y - x).xy.length for x, y in zip(p, q)) > .06 and min(x.z for x in q) < bajo + .05:
                t = resbala.setdefault(n, [])
                if t and f <= t[-1][1]:
                    t[-1] = (t[-1][0], g, t[-1][2], q)
                else:
                    t.append((f, g, p, q))
    lejos = lambda p, q: min(*((y - x).xy.length for x, y in zip(p, q)), (sum(q, Vector()) - sum(p, Vector())).xy.length / 2)
    return dentro, {n: s for n, v in resbala.items() if (s := [(f, g, lejos(p, q)) for f, g, p, q in v if lejos(p, q) > PATINA])}


@contextmanager
def solo_colecciones(sirve):
    """Deja activas nada más las colecciones que cumplen `sirve`: pasar de cuadro cuesta diez veces menos."""
    capas = [(c, c.exclude) for c in bpy.context.view_layer.layer_collection.children]
    for c, _ in capas:
        c.exclude = c.exclude or not sirve(c.collection)
    try:
        yield
    finally:
        for c, antes in capas:
            c.exclude = antes


def solo_lo_visible(a, b):
    """Las colecciones con algo a la vista en el plano."""
    return solo_colecciones(lambda c: any(visible(o, f) for o in c.all_objects if o.type not in ("EMPTY", "ARMATURE", "CAMERA") for f in (a, (a + b) // 2, b)))


def tramos(fs, hueco=4, dura=4):
    out = []
    for f in sorted(fs):
        if out and f - out[-1][1] <= hueco:
            out[-1][1] = f
        else:
            out.append([f, f])
    return ", ".join(f"{a}-{b}" for a, b in out if b - a >= dura)


def ichor_mudo(sc, cam, a, b):
    """Primer cuadro con ichor sin nada delante, a menos de ICHOR bloques, en un plano que no suelta almas ni burbujas, o None."""
    if cam.get("ichor_ok") or any(".ichor_soul" in o.name or ".ichor_bubble" in o.name for o in sc.objects if any(visible(o, f) for f in range(a, b + 1))):
        return None
    charcos = [o for o in sc.objects if o.type == "MESH" and [m.name for m in o.data.materials if m] == ["ichor"] and visible(o, a)]
    for f in (a, (a + b) // 2, b) if charcos else ():
        sc.frame_set(f)
        capas, ojo = bpy.context.evaluated_depsgraph_get(), cam.matrix_world.translation.copy()
        for o in charcos:
            for q in (o.matrix_world @ p.center for p in o.data.polygons):
                u, v, d = world_to_camera_view(sc, cam, q)
                if 0 < u < 1 and 0 < v < 1 and 0 < d < ICHOR and sc.ray_cast(capas, ojo, q - ojo)[4] == o:
                    return f
    return None


def rayos_sueltos(sc, cam, a, b):
    """{haz: primer cuadro} de los rayos de luz (`haz_*`) cuya punta entra en el encuadre a menos de SOL bloques: se ven cortados en el aire en vez de llegar hasta su origen.
    Mira la toma cada PASO cuadros, porque un zoom o un paneo puede descubrir la punta a la mitad. La punta es el lado de la lámina más alejado de sus dos primeros vértices."""
    out, haces = {}, [o for o in sc.objects if o.type == "MESH" and o.name.startswith("haz_") and not o.get("haz_ok") and visible(o, a)]
    if not haces:
        return out
    sc.frame_set(a)
    puntas = {o.name: [p.lerp(q, k / 4) for p, q in [[o.matrix_world @ v.co for v in o.data.vertices[-2:]]] for k in range(5)] for o in haces}
    with solo_colecciones(lambda c: cam.name in c.all_objects):
        for f in sorted({*range(a, b + 1, PASO), b}):
            sc.frame_set(f)
            for n, ps in puntas.items():
                if any(0 < u.x < 1 and 0 < u.y < 1 and 0 < u.z < SOL for u in (world_to_camera_view(sc, cam, p) for p in ps)):
                    out.setdefault(n, f)
    return out


def sombra_cara(sc, a, b):
    """Objetos translúcidos que dan sombra en el plano: EEVEE la rehace en cada muestra y sombras.py no puede dejarla fija."""
    return sorted(o.name for o in sc.objects if o.type == "MESH" and o.visible_shadow and not o.get("sombra_ok") and any(sombras.alfa(s.material) is False for s in o.material_slots) and any(visible(o, f) for f in (a, (a + b) // 2, b)))


def revisa(sc, name, cam, a, b):
    """Avisos de un plano que solo se ven mirando con la cámara o cuadro a cuadro."""
    warn = []
    with solo_lo_visible(a, b):
        juntas, huecas = pegadas(sc, a, b)
        dentro, resbala = cuerpos(sc, a, b)
        warn += [f"{x} y {y} están en el mismo plano y parpadean (cuadro {f}): separarlos .005" for (x, y), (f, _) in juntas.items()]
        warn += [f"a {x} le falta una cara y se ve por dentro (cuadro {f}): usar el modelo completo" for x, (f, _) in huecas.items()]
        warn += [f"{x} ({', '.join(sorted(set.union(*fs.values())))}) metido en un bloque en los cuadros {t}" for x, fs in dentro.items() if (t := tramos(fs))]
        warn += [f"{x} resbala con los dos pies en los cuadros {', '.join(f'{p}-{q} ({d:.1f} bloques)' for p, q, d in v)}: clavar los pies" for x, v in resbala.items()]
        nacen = apurados(sc, a, b)
        if sum(nacen.values()) >= MONTON and not cam.get("corta_ok"):
            warn.append(f"{sum(nacen.values())} piezas aparecen desde el cuadro {min(f for _, _, f in nacen)} y el corte es en el {b}: dar tiempo a que caigan")
        if (x := cortadas(a, b)) and not cam.get("corta_ok"):
            warn.append(f"partículas que desaparecen a la vez en el aire: {', '.join(f'{n} en el cuadro {f}' for f, n in x.items())}. Que acaben cada una a su tiempo, pasando por sus sprites más pequeños, o al caer")
        g = gesto(sc, a, min(b, a + 40))
        quietos = next((i for i, x in enumerate(g) if x > .7), len(g))
        if CALMA[0] <= quietos <= CALMA[1] and max(g[quietos:quietos + 5], default=0) > GESTO and not cam.get("calma_ok"):
            warn.append(f"arranque en falso: {quietos} cuadros quietos y luego el gesto; o empieza en movimiento o espera al menos 20")
    if f := ichor_mudo(sc, cam, a, b):
        warn.append(f"se ve ichor (cuadro {f}) y no suelta almas ni burbujas: K.ichor(plano)")
    return [f"plano {name}: {x}" for x in warn]


def main():
    sc, bad, warn = bpy.context.scene, [], []
    if sc.render.use_motion_blur and not sc.get("motion_blur_ok"):
        bad.append("motion blur activado")
    cuts = shots(sc)
    if not sc.camera and (not cuts or cuts[0][2] > sc.frame_start):
        bad.append(f"sin cámara en el cuadro {sc.frame_start}")
    for o in sc.objects:
        f = shrinks(o)
        if f:
            bad.append(f"{o.name} se encoge a la vista en el cuadro {f}")
        if o.type == "MESH" and any(m.type == "ARMATURE" for m in o.modifiers) and bent(o):
            bad.append(f"{o.name} puede doblar codos o rodillas: dejar cada extremidad en un solo hueso (rigid() en mc_lib de Minecraft)")
        if o.type == "CAMERA" and any(m.type == "STEPPED" for c in curves(o) + curves(o.data) for m in c.modifiers):
            bad.append(f"{o.name} se mueve a saltos (modificador Stepped)")
    if x := {o.name: r for o in sc.objects if not o.hide_render and (r := estirada(o)) > ESTIRA}:
        peores = sorted(x, key=x.get, reverse=True)[:4]
        warn.append(f"textura estirada en {len(x)} objetos ({', '.join(f'{n} {x[n]:.1f}x' for n in peores)}): usar bloques enteros o recortar el UV a la medida")
    for n, (a, b) in crossings(sc).items():
        warn.append(f"{n} atraviesa una pared o una puerta entre los cuadros {a} y {b}")
    for name, cam, a, b in cuts:
        fcs = curves(cam) + curves(cam.data)
        moving = [f for f in range(a, b) if any(abs(c.evaluate(f + 1) - c.evaluate(f)) > 1e-5 for c in fcs)]
        if moving and b - 1 - moving[-1] >= STILL:
            warn.append(f"plano {name}: la cámara se detiene en el cuadro {moving[-1] + 1} y el corte es en el {b}")
        if x := sombra_cara(sc, a, b):
            warn.append(f"plano {name}: {', '.join(x[:4])}{f' y {len(x) - 4} más' if len(x) > 4 else ''} deja pasar la luz y da sombra: el cuadro puede tardar varias veces más. En un líquido, use_transparent_shadow = False en el material; en lo pequeño, visible_shadow = False")
        warn += [f"plano {name}: {n} gira {abs(g):.0f} grados seguidos en los cuadros {p}-{q}: ir por el lado corto" for n, (p, q, g) in vueltas(sc, a, b).items()]
    now, pide = sc.frame_current, os.environ.get("REVISA")
    for name, cam, a, b in cuts:
        if x := rayos_sueltos(sc, cam, a, b):
            warn.append(f"plano {name}: {len(x)} rayos de luz se cortan a la vista (desde el cuadro {min(x.values())}: {', '.join(x)}): alargarlos hasta que salgan del encuadre en toda la toma")
    for x in cuts:
        if pide is None or x[0] in pide.split(","):
            warn += revisa(sc, *x)
    sc.frame_set(now)
    r = sc.render
    print(f"I| {r.resolution_x}x{r.resolution_y} a {r.fps} fps, cuadros {sc.frame_start}-{sc.frame_end}, {len(cuts)} planos")
    for t, xs in (("FALLO", bad), ("AVISO", warn)):
        for x in xs:
            print(f"{t}| {x}")
    print("I| escena lista" if not bad else f"I| {len(bad)} fallos")
    sys.stdout.flush()
    if bad:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
