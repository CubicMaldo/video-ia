"""Look de tráiler oficial para un episodio: luz, niebla, materiales, color, foco, motas y haces, por plano.

    import mc_look as K
    K.activa({1: "pradera", 2: "cueva"}, {1: dict(lado=-1, sol=((1, .8, .6), 5))})     antes de begin()

Dos calidades con el mismo shots.py. Sencilla, la de siempre al construir: sin sombras ni look, para decidir planos, gags y
animación. Final, cuando mc_shots.py construye con CALIDAD=final (`lamina-final` y `colab`): todo lo de abajo.

En final, finish() aplica a cada plano su situación de SITUACIONES más los ajustes de ese plano. Los planos sin
situación quedan como estaban. Guía y valores medidos: references/minecraft-official-trailers-style.md.
Los ángulos de luz se dan respecto a la cámara del plano: az 0 = desde la cámara, 90 = de lado, 180 = contraluz;
`lado` 1 = derecha de la pantalla, -1 = izquierda. El foco es el jugador del plano en su cuadro clave;
`sigue` = cuadro desde el que el enfoque lo acompaña, si al final se aleja o se acerca.
"""
import ast
import hashlib
import math
import os
import random
import re
from pathlib import Path

import bmesh
import bpy
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

import mc_episode as E
import mc_lib as L
import mc_particulas as P
import mc_sift as S

FINAL = os.environ.get("CALIDAD") == "final"

BASE = dict(
    lado=1, foco=None, lamparas=1, sol=None, sol_az=50, sol_el=36, sol_angulo=2.5, sol_brillo=1, ambiente=None, niebla=None, tramo=None, resplandor=.35,
    luces=(), follaje=None, haces=None, motas=None, volumen=None, aire=.25, fuentes=(), desenfoque=None, sigue=None,
    saturacion=1.12, levanta=(1, 1, 1), gamma=(1, 1, 1), gana=(1, 1, 1), vineta=.4, brillo=(1.0, .2, .6))

BRILLO, POLVO = ("glitter_0", "glitter_0", "glitter_1", "glitter_3"), ("generic_0", "generic_0", "generic_1", "generic_2")

SITUACIONES = {
    "dia": dict(sol=((1, .9, .74), 5.2), ambiente=((.5, .66, 1), .5), tramo=(14, 70, .8), niebla=(178, 214, 232),
                luces=(dict(az=155, el=35, w=60, color=(.75, .88, 1), solo=True),), desenfoque=1.4, vineta=.3),
    "pradera": dict(sol=((1, .83, .62), 5.4), ambiente=((.8, .72, 1), .62), tramo=(12, 75, .85),
                    luces=(dict(az=-150, el=30, w=70, color=(.55, 1, .9), solo=True), dict(az=-25, el=12, w=10, color=(.8, .75, 1), solo=True)),
                    follaje=.5, motas=(BRILLO, (255, 232, 190), 20), volumen=(.006, (1, .8, .86), .6), desenfoque=1.1, saturacion=1.05, vineta=.4),
    "atardecer": dict(sol=((1, .58, .26), 6), sol_az=140, sol_el=16, ambiente=((.55, .42, .95), .34), tramo=(10, 50, .9), niebla=(236, 160, 110), resplandor=.9,
                      luces=(dict(az=-35, el=15, w=22, color=(.8, .62, .9), solo=True),), motas=(BRILLO, (255, 214, 150), 40), desenfoque=1.2, vineta=.4),
    "bosque": dict(sol=((1, .86, .55), 6), ambiente=((.42, .55, .95), .24), tramo=(7, 34, .88), niebla=(84, 104, 140),
                   luces=(dict(az=-150, el=30, w=50, color=(.5, .75, 1), solo=True),), follaje=.8, haces=((1, .88, .6), .22), motas=(BRILLO + ("glow",), (255, 236, 180), 48), desenfoque=1, vineta=.5),
    "interior": dict(ambiente=((.38, .48, 1), .2), lamparas=.85, tramo=(6, 40, .4), niebla=(30, 48, 104),
                     luces=(dict(az=-70, el=35, w=34, color=(1, .6, .3), tam=.7), dict(az=130, el=40, w=36, color=(.4, .6, 1), solo=True)), motas=(POLVO, (255, 200, 120), 14), volumen=(.014, (1, .82, .66)), desenfoque=1, vineta=.5, brillo=(.9, .3, .7)),
    "cueva": dict(ambiente=((.34, .6, 1), .3), tramo=(8, 30, .72), niebla=(20, 78, 92), haces=((.4, .9, 1), .1), lamparas=.65,
                  luces=(dict(az=80, el=35, w=170, color=(1, .84, .7), tam=1.2), dict(az=-150, el=32, w=130, color=(.42, .9, 1), solo=True)),
                  motas=(BRILLO, (190, 240, 255), 30), volumen=(.007, (.4, .85, 1)), desenfoque=1, vineta=.55, brillo=(.9, .3, .7)),
    "ritual": dict(ambiente=((.3, .5, .85), .3), tramo=(8, 34, .85),
                   luces=(dict(az=150, el=35, w=110, color=(.4, .95, 1), solo=True),), motas=(BRILLO, (120, 240, 235), 40), volumen=(.013, (.6, .85, 1)), vineta=.5, brillo=(.8, .38, .75)),
    "fantasia": dict(sol=((.75, .85, 1), 3), ambiente=((.3, .42, 1), .45), tramo=(8, 40, .9), niebla=(60, 150, 220),
                     luces=(dict(az=75, el=30, w=80, color=(1, .72, .5)), dict(az=-150, el=30, w=70, color=(.4, .85, 1), solo=True)), motas=(BRILLO + ("glow",), (190, 235, 255), 48), desenfoque=1.1, saturacion=1.2),
}
_plan, _tinta = {}, {}


def activa(situaciones, ajustes={}):
    """{plano: situación} y {plano: {campo de BASE: valor}}. Una luz del plano se cambia dando la lista `luces` entera."""
    malos = {k for a in ajustes.values() for k in a} - set(BASE)
    assert not malos, f"mc_look: campos que no existen {malos}"
    _plan.clear()
    _plan.update({n: {**BASE, **SITUACIONES[s], **ajustes.get(n, {})} for n, s in situaciones.items()})
    L.haze = S.con_niebla
    mira, huellas = E.look, E.prints

    def sencillo(sc, *a, **k):
        mira(sc, *a, **k)
        sc.eevee.use_shadows = False
        g = S.niebla()
        if not g.animation_data:
            rng = g.nodes["TRAMO"].inputs
            for campo, v in (("From Min", "start"), ("From Max", "end"), ("To Max", "most")):
                rng[campo].default_value = L.HAZE[v]
            g.nodes["COLOR"].inputs["Color"].default_value = L.HAZE["color"]
    if not FINAL:
        E.look, E.prints = sencillo, lambda sc: {n: hashlib.md5(f"{h}sencillo".encode()).hexdigest() for n, h in huellas(sc).items()}
        return

    def look(sc, *a, **k):
        mira(sc, *a, **k)
        sc.eevee.shadow_pool_size = "1024"
        sc.eevee.volumetric_tile_size, sc.eevee.volumetric_samples, sc.eevee.volumetric_end, sc.eevee.use_volumetric_shadows = "8", 64, 60, True
        if "SUN" in bpy.data.objects:
            bpy.data.objects["SUN"].data.shadow_maximum_resolution = .012
        materiales()

    def prints(sc):
        out, lib = huellas(sc), _codigo()
        _aplica(sc)
        return {n: hashlib.md5(f"{h}{lib}{_plan[n]!r}".encode()).hexdigest() if n in _plan else h for n, h in out.items()}
    E.look, E.prints = look, prints


def _codigo():
    t = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    for x in ast.walk(t):
        if isinstance(x, (ast.Module, ast.FunctionDef)) and x.body and isinstance(x.body[0], ast.Expr) and isinstance(x.body[0].value, ast.Constant):
            x.body = x.body[1:]
    t.body = [x for x in t.body if not (isinstance(x, ast.Assign) and getattr(x.targets[0], "id", "") in ("SITUACIONES", "BASE"))]
    return ast.dump(t)


def _nodo(nt, tipo, **v):
    n = nt.nodes.new(tipo)
    for a, b in v.items():
        setattr(n, a, b)
    return n


ACABADO = (("skin_", .55, .35), ("armadura_", .3, .7), ("mob_", .6, .3), ("item_", .4, .5), ("", .82, .22))


def materiales():
    """Rugosidad y brillo por tipo, oclusión ambiental que oscurece rincones y contactos sin agrisarlos, y plantas iluminadas como una masa."""
    plantas = {m for o in bpy.data.meshes if ".plantas" in o.name for m in o.materials}
    for m in bpy.data.materials:
        nt = m.node_tree
        p = next((n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"), None) if nt else None
        c = p and p.inputs["Base Color"]
        if not c or not c.links or m.get("tráiler"):
            continue
        m["tráiler"] = True
        r, s = next((r, s) for k, r, s in ACABADO if m.name.startswith(k))
        p.inputs["Roughness"].default_value, p.inputs["Specular IOR Level"].default_value = r, s
        src = c.links[0].from_socket
        hondo, mix = _nodo(nt, "ShaderNodeGamma"), _nodo(nt, "ShaderNodeMix", data_type="RGBA")
        a, b = [x for x in mix.inputs if x.type == "RGBA"]
        hondo.inputs["Gamma"].default_value = 1.8
        if m in plantas:
            uv, sep, rng = _nodo(nt, "ShaderNodeTexCoord"), _nodo(nt, "ShaderNodeSeparateXYZ"), _nodo(nt, "ShaderNodeMapRange", interpolation_type="SMOOTHSTEP")
            rng.inputs["From Max"].default_value, rng.inputs["To Min"].default_value = .8, .1
            for x, y in ((uv.outputs["UV"], sep.inputs[0]), (sep.outputs["Y"], rng.inputs["Value"]), (rng.outputs[0], mix.inputs[0])):
                nt.links.new(x, y)
            arriba = _nodo(nt, "ShaderNodeCombineXYZ")
            arriba.inputs[2].default_value = 1
            nt.links.new(arriba.outputs[0], p.inputs["Normal"])
        else:
            ao, osc = _nodo(nt, "ShaderNodeAmbientOcclusion", samples=12), _nodo(nt, "ShaderNodeVectorMath", operation="SCALE")
            ao.inputs["Distance"].default_value = .8
            hondo.inputs["Gamma"].default_value, osc.inputs["Scale"].default_value = 1.35, .16
            nt.links.new(S._mate(nt, "POWER", ao.outputs["AO"], 1.3), mix.inputs[0])
            nt.links.new(osc.outputs[0], a)
            nt.links.new(hondo.outputs[0], osc.inputs[0])
        nt.links.new(src, hondo.inputs["Color"])
        if not a.links:
            nt.links.new(hondo.outputs[0], a)
        nt.links.new(src, b)
        nt.links.new(next(x for x in mix.outputs if x.type == "RGBA"), c)


def _soldada(o, vecinas):
    """Malla propia con cada caja cerrada, que el bisel necesita. Las aristas donde una caja se apoya en otra, del mismo objeto o de sus piezas vecinas, no llevan canto: no se ven las juntas."""
    bm, me, mw = bmesh.new(), o.data.copy(), o.matrix_world
    bm.from_mesh(me)
    capa = bm.verts.layers.deform.active if o.vertex_groups else None
    por = {}
    for v in bm.verts:
        por.setdefault(tuple(sorted(v[capa].keys())) if capa else 0, []).append(v)
    for vs in por.values():
        bmesh.ops.remove_doubles(bm, verts=vs, dist=1e-5)
    bm.faces.ensure_lookup_table()
    isla, arbol, capa = {}, BVHTree.FromBMesh(bm), bm.edges.layers.float.new("bevel_weight_edge")
    for v in bm.verts:
        cola = [] if v in isla else [v]
        while cola:
            q = cola.pop()
            isla[q] = v
            cola += [w for e in q.link_edges for w in e.verts if w not in isla]
    cerca = .02 / max(mw.to_scale().x, .01)
    for e in bm.edges:
        medio = e.verts[0].co.lerp(e.verts[1].co, .5)
        junta = any(isla[bm.faces[i].verts[0]] is not isla[e.verts[0]] for _, _, i, _ in arbol.find_nearest_range(medio, cerca)) or any(x.find_nearest(mw @ medio, .02)[0] for x in vecinas)
        e[capa] = float(len(e.link_faces) == 2 and e.calc_face_angle(0) > .7 and not junta)
    bm.to_mesh(me)
    bm.free()
    return me


def biselar(n, ancho=.003):
    """Canto mínimo en personajes y mobs del plano: atrapa el contraluz sin redondear el cubo, como en los tráilers."""
    act = _actores(n)
    sueltas = {o: BVHTree.FromPolygons([o.matrix_world @ v.co for v in o.data.vertices], [p.vertices[:] for p in o.data.polygons]) for o in act if not o.vertex_groups}
    for o in act:
        ranuras = [s.material for s in o.material_slots if s.link == "OBJECT"]
        o.data = _soldada(o, [t for x, t in sueltas.items() if x is not o and o in sueltas and x.name.split(".")[:2] == o.name.split(".")[:2]])
        for s, m in zip(o.material_slots, ranuras):
            s.link, s.material = "OBJECT", m
        b = o.modifiers.new("canto", "BEVEL")
        b.width, b.segments, b.limit_method = ancho / max(o.matrix_world.to_scale().x, .01), 1, "WEIGHT"
        o.modifiers.move(o.modifiers.find(b.name), 0)


def _pared(sc, dg, foco, d, largo):
    """Distancia libre desde el foco hacia una luz, sin contar personajes ni plantas."""
    p, hecho = foco, 0
    while hecho < largo:
        ok, q, _, _, o, _ = sc.ray_cast(dg, p, d, distance=largo - hecho)
        if not ok:
            return largo
        hecho += (q - p).length + .02
        if not re.match(r"C\d\d\.[a-z_]+\d+\.", o.name) and "plantas" not in o.name and hecho > .6:
            return max(.6, hecho * .85)
        p = q + d * .02
    return largo


def _despejado(sc, dg, foco, cam, c):
    """Sol sin terreno delante del foco: prueba el lado pedido, lo sube poco a poco y por último cambia de lado."""
    libre = lambda d: _pared(sc, dg, foco, d, 200) >= 200
    for lado in (c["lado"], -c["lado"]):
        for sube in range(0, 31, 6):
            d = _hacia(cam, lado * c["sol_az"], c["sol_el"] + sube)
            if libre(d):
                return d, lado, sube
    return _hacia(cam, c["lado"] * c["sol_az"], c["sol_el"]), c["lado"], 0


def _actores(n):
    return [o for o in E.SH[n].objects if o.type == "MESH" and re.match(rf"C{n:02d}\.[a-z_]+\d+\.", o.name)]


def _centro(objs, dg):
    p = [o.evaluated_get(dg).matrix_world @ Vector(v) for o in objs for v in o.evaluated_get(dg).bound_box]
    lo, hi = (Vector([f(q[i] for q in p) for i in range(3)]) for f in (min, max))
    return lo.lerp(hi, .5) + Vector((0, 0, (hi.z - lo.z) * .15))


def _acompana(sc, f, objs, foco, desde, hasta, paso=15):
    """Lleva el objeto de enfoque desde el foco fijo hasta los personajes en `paso` cuadros y lo deja con ellos."""
    for q in range(desde, hasta + 1):
        sc.frame_set(q)
        f.location = foco.lerp(_centro(objs, bpy.context.evaluated_depsgraph_get()), min(1, (q - desde) / paso))
        f.keyframe_insert("location", frame=q)


def _radio(objs, dg, foco, d):
    """Radio del claro de luz que cubre a los personajes visto desde el sol."""
    r = [(q - foco - d * (q - foco).dot(d)).length for o in objs for q in [o.evaluated_get(dg).matrix_world @ Vector(v) for v in o.evaluated_get(dg).bound_box]]
    return min(max(r) + .35, 3.2)


def _hacia(cam, az, el):
    """Dirección desde el foco hacia la luz."""
    m = cam.matrix_world.to_3x3()
    f = -m.col[2]
    f = Vector((f.x, f.y, 0)) if Vector((f.x, f.y)).length > .2 else Vector((m.col[1].x, m.col[1].y, 0))
    f.normalize()
    d = Vector((f.y, -f.x, 0))
    a, e = math.radians(az), math.radians(el)
    return (d * math.sin(a) - f * math.cos(a)) * math.cos(e) + Vector((0, 0, math.sin(e)))


def _clava(x, campo, v, f):
    setattr(x, campo, v)
    x.keyframe_insert(campo, frame=f)
    return x.id_data


def _aplica(sc):
    comp, amb, nb = _compositor(sc), _ambiente(sc.world), _niebla()
    sol = bpy.data.objects.get("SUN")
    tocados = {sc.node_tree, sc.world.node_tree, nb["grupo"]}
    for n, (a, b) in E.SHOTS.items():
        c = dict(_plan.get(n, {}))
        if not c:
            _color(comp, dict(BASE, saturacion=1, vineta=0, brillo=(1, .15, .5)), a, True)
            continue
        sc.frame_set(E.KEY[n])
        dg = bpy.context.evaluated_depsgraph_get()
        cam = bpy.data.objects[f"CAM_{n:02d}"]
        act = _actores(n)
        foco = Vector(c["foco"]) if c["foco"] else _centro([o for o in act if ".player" in o.name] or act, dg)
        hacia, c["lado"], sube = _despejado(sc, dg, foco, cam, c) if c["sol"] else (_hacia(cam, 90, 40), c["lado"], 0)
        print(f"K| plano {n}: foco {[round(v, 2) for v in foco]}, sol lado {c['lado']}, {c['sol_el'] + sube} grados" if c["sol"] else f"K| plano {n}: foco {[round(v, 2) for v in foco]}")
        nuevos = []
        for o in E.SH[n].objects:
            if o.type == "LIGHT":
                o.data.energy *= c["lamparas"]
                o.data.volume_factor = c["aire"]
        if c["sol"] and sol:
            tocados |= {_clava(sol.data, "color", c["sol"][0], a), _clava(sol.data, "energy", c["sol"][1], a), _clava(sol.data, "angle", math.radians(c["sol_angulo"]), a), _clava(sol.data, "specular_factor", c["sol_brillo"], a),
                        _clava(sol, "rotation_euler", hacia.to_track_quat("Z", "Y").to_euler(), a)}
        if c["ambiente"]:
            col, fuerza = c["ambiente"]
            if not amb.inputs["Color"].links:
                _clava(amb.inputs["Color"], "default_value", (*col, 1), a)
            _clava(amb.inputs["Strength"], "default_value", fuerza, a)
        _tramo(nb, c, hacia, a)
        for l in c["luces"]:
            nuevos.append(_luz(n, sc, dg, cam, foco, act, c["lado"], **l))
        for q in c["fuentes"]:
            nuevos += fuente(n, sc, dg, cam, *q)
        if c["follaje"] and c["sol"]:
            nuevos.append(follaje(n, foco, hacia, c["follaje"], _radio(act, dg, foco, hacia), max(1, (foco - cam.matrix_world.translation).length * 36 / cam.data.lens / 7)))
        if c["haces"]:
            nuevos += haces(n, foco, hacia, cam, *c["haces"])
        if c["motas"]:
            for k, g in enumerate(c["motas"] if isinstance(c["motas"][0][0], tuple) else (c["motas"],)):
                nuevos += motas(n, foco, cam, *g, semilla=k)
        if c["volumen"]:
            nuevos.append(volumen(n, cam, foco, *c["volumen"]))
        for o in nuevos:
            L.only(o, (a, b))
        if c["desenfoque"]:
            f = bpy.data.objects.new(f"foco_{n:02d}", None)
            f.location = foco
            E.SH[n].objects.link(f)
            cam.data.dof.use_dof, cam.data.dof.focus_object, cam.data.dof.aperture_fstop = True, f, c["desenfoque"]
            if c["sigue"]:
                _acompana(sc, f, [o for o in act if ".player" in o.name] or act, foco, c["sigue"], b)
                sc.frame_set(E.KEY[n])
        biselar(n)
        _color(comp, c, a)
    for t in tocados:
        for c in (c for l in t.animation_data.action.layers for s in l.strips for b in s.channelbags for c in b.fcurves):
            for k in c.keyframe_points:
                k.interpolation = "CONSTANT"
    sc.frame_set(1)


def _ambiente(w):
    """Nodo de fondo que ilumina pero que la cámara no ve: el mismo en mc_lib.world y en mc_sift.mareas."""
    mx = next(n for n in w.node_tree.nodes if n.type == "MIX_SHADER" and n.inputs[0].links and n.inputs[0].links[0].from_node.type == "LIGHT_PATH")
    return mx.inputs[1].links[0].from_node


def _luz(n, sc, dg, cam, foco, act, lado, az, el, w, color, dist=3.2, tam=1.6, solo=False, en=None, brillo=1):
    """Luz de área alrededor del foco, o del punto `en` si el personaje pasa lejos de él; solo=True ilumina únicamente a los personajes del plano y brillo=0 quita su reflejo, que de frente deja blanca la armadura. Si una pared la taparía, se acerca y baja su potencia en la misma proporción."""
    foco, d = Vector(en) if en else foco, _hacia(cam, lado * az, el)
    pared = _pared(sc, dg, foco, d, dist)
    w, dist = w * (pared / dist) ** 2, pared
    o = L.lamp(E.SH[n], "AREA", foco + d * dist, foco, w, color, tam)
    o.data.volume_factor, o.data.specular_factor = 0, brillo
    if solo:
        r = bpy.data.collections.get(f"reciben_{n:02d}") or bpy.data.collections.new(f"reciben_{n:02d}")
        for x in act:
            if x.name not in r.objects:
                r.objects.link(x)
        o.light_linking.receiver_collection = r
    return o


def follaje(n, foco, hacia, cubre, radio=1.5, bloque=1, lado=26, dist=13):
    """Techo de bloques fuera de cuadro que recorta el sol: el personaje queda en un claro de luz y el resto en manchas de sombra."""
    rnd = np.random.default_rng(n)
    g = rnd.random((lado // 3 + 2, lado // 3 + 2))
    b = E.Build(f"follaje_{n:02d}")
    base = hacia.to_track_quat("Z", "Y").to_matrix()
    for i in range(lado):
        for j in range(lado):
            u, v = i / 3, j / 3
            p, q = int(u), int(v)
            s, t = u - p, v - q
            k = (g[p, q] * (1 - s) + g[p + 1, q] * s) * (1 - t) + (g[p, q + 1] * (1 - s) + g[p + 1, q + 1] * s) * t
            x, y = i - lado / 2, j - lado / 2
            if k + rnd.random() * .16 - .08 < .5 + (cubre - .5) * .62 and math.hypot(x + .5, y + .5) * bloque > radio:
                b.quad([(x, y, 0), (x + 1, y, 0), (x + 1, y + 1, 0), (x, y + 1, 0)], "#304030")
    o = b.done(E.SH[n])
    o.matrix_world = Matrix.Translation(foco + hacia * dist * bloque) @ base.to_4x4() @ Matrix.Scale(bloque, 4)
    o.visible_camera = False
    return o


def volumen(n, cam, foco, densidad, rgb, aniso=.45, lado=44):
    """Aire que dispersa la luz: halo alrededor de cada fuente y rayos donde algo recorta el sol. Una caja por plano."""
    m = bpy.data.materials.new(f"aire_{n:02d}")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    v, out = _nodo(nt, "ShaderNodeVolumePrincipled"), _nodo(nt, "ShaderNodeOutputMaterial")
    v.inputs["Color"].default_value, v.inputs["Density"].default_value, v.inputs["Anisotropy"].default_value = (*rgb, 1), densidad, aniso
    nt.links.new(v.outputs[0], out.inputs["Volume"])
    b = E.Build(f"aire_{n:02d}")
    b.box((-lado / 2,) * 3, (lado / 2,) * 3, "#FFFFFF")
    o = b.done(E.SH[n], loc=cam.matrix_world.translation.lerp(foco, .5))
    o.data.materials[0] = m
    o.visible_shadow = False
    return o


def emisor(n, o, rgb, fuerza=3.6, nucleo=.32, alcance=0, w=26, grosor=3.4):
    """Convierte un objeto del plano en fuente de luz como en los tráilers: núcleo casi blanco, borde del color, halo e iluminación del entorno.
    alcance > 0 reparte luces a lo largo del eje Z del objeto hasta esa altura (rayos). Esas luces no proyectan sombra: con ocho rayos, la sombra costaba 15 s por cuadro. Devuelve lo que creó, para darle los mismos tramos visibles."""
    if not FINAL:
        o.data = o.data.copy()
        o.data.materials.clear()
        o.data.materials.append(S.liso("emisor_%02x%02x%02x" % tuple(rgb), rgb, 1.25))
        o.visible_shadow = False
        return []
    c = np.array(rgb, float) / 255
    c = c ** 2.2
    c /= c.max()
    m = bpy.data.materials.new(f"emisor_{n:02d}")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    em, lw, mx, out = _nodo(nt, "ShaderNodeEmission"), _nodo(nt, "ShaderNodeLayerWeight"), _nodo(nt, "ShaderNodeMix", data_type="RGBA"), _nodo(nt, "ShaderNodeOutputMaterial")
    a, b = [x for x in mx.inputs if x.type == "RGBA"]
    a.default_value, b.default_value = (*(c + (1 - c) * nucleo), 1), (*c, 1)
    em.inputs["Strength"].default_value = fuerza
    for x, y in ((lw.outputs["Facing"], mx.inputs[0]), (next(x for x in mx.outputs if x.type == "RGBA"), em.inputs["Color"]), (em.outputs[0], out.inputs["Surface"])):
        nt.links.new(x, y)
    o.data = o.data.copy()
    o.data.materials.clear()
    o.data.materials.append(m)
    o.visible_shadow, made = False, []
    if alcance:
        lo = o.matrix_basis @ Vector(o.bound_box[0])
        hi = o.matrix_basis @ Vector(o.bound_box[6])
        p = lo.lerp(hi, .5)
        for k in (.06, .3, .7):
            l = L.lamp(E.SH[n], "POINT", (p.x, p.y, lo.z + alcance * k), p, w, tuple(c))
            l.data.shadow_soft_size, l.data.use_shadow, l.data.volume_factor = .3, False, 0
            made.append(l)
        h = haces(n, Vector((p.x, p.y, lo.z)), Vector((0, 0, 1)), None, tuple(c), .6, 1, alcance * 2.2, ancho=(hi.x - lo.x) / 2 * grosor)
        made += h
    return made


def fuente(n, sc, dg, cam, u, v, rgb=(255, 176, 92), w=14, fuerza=.5, radio=.3):
    """Halo y luz sobre el farol, vela o portal que se ve en (u, v) de la pantalla (0,0 arriba a la izquierda) en el cuadro clave.
    El halo mide `radio` anchos de cuadro y se vuelve más oscuro y saturado hacia fuera, como la dispersión de los tráilers."""
    m, s = cam.matrix_world, 36 / cam.data.lens
    ancho = sc.render.resolution_x / sc.render.resolution_y
    d = (m.to_3x3() @ Vector((((u - .5) * ancho + cam.data.shift_x) * s, (.5 - v + cam.data.shift_y) * s, -1))).normalized()
    ok, p, *_ = sc.ray_cast(dg, m.translation, d)
    assert ok, f"plano {n}: no hay nada en ({u}, {v})"
    lejos = (p - m.translation).length
    p = p - d * min(.3, lejos * .2)
    col = S.lineal(rgb)[:3]
    top = max(col)
    col = [x / top for x in col]
    luz = L.lamp(E.SH[n], "POINT", p, p, w, col)
    luz.data.shadow_soft_size = .12
    mat = bpy.data.materials.new(f"halo_{n:02d}")
    mat.use_nodes, mat.surface_render_method = True, "BLENDED"
    nt = mat.node_tree
    nt.nodes.clear()
    uv, cen, gr, mx, em, tr, ad, out = (_nodo(nt, "ShaderNode" + k) for k in ("TexCoord", "VectorMath", "TexGradient", "Mix", "Emission", "BsdfTransparent", "AddShader", "OutputMaterial"))
    cen.operation, gr.gradient_type, mx.data_type = "MULTIPLY_ADD", "SPHERICAL", "RGBA"
    cen.inputs[1].default_value, cen.inputs[2].default_value = (2, 2, 0), (-1, -1, 0)
    a, b = [x for x in mx.inputs if x.type == "RGBA"]
    a.default_value, b.default_value = (*(x ** 1.5 for x in col), 1), (*col, 1)
    for x, y in ((uv.outputs["UV"], cen.inputs[0]), (cen.outputs[0], gr.inputs[0]), (gr.outputs["Fac"], mx.inputs[0]), (next(x for x in mx.outputs if x.type == "RGBA"), em.inputs["Color"]),
                 (S._mate(nt, "MULTIPLY", S._mate(nt, "POWER", gr.outputs["Fac"], 3.2), fuerza), em.inputs["Strength"]), (em.outputs[0], ad.inputs[0]), (tr.outputs[0], ad.inputs[1]), (ad.outputs[0], out.inputs[0])):
        nt.links.new(x, y)
    r = radio * ancho * s * lejos
    me = bpy.data.meshes.new("halo")
    me.from_pydata([(-r, -r, 0), (r, -r, 0), (r, r, 0), (-r, r, 0)], [], [(0, 1, 2, 3)])
    for q, k in zip(me.uv_layers.new(name="UVMap").data, ((0, 0), (1, 0), (1, 1), (0, 1))):
        q.uv = k
    me.materials.append(mat)
    o = bpy.data.objects.new(f"halo_{n:02d}", me)
    o.matrix_world = Matrix.Translation(p) @ m.to_3x3().normalized().to_4x4()
    o.visible_shadow = False
    E.SH[n].objects.link(o)
    return [luz, o]


def _gradiente():
    if "haz" in bpy.data.images:
        return bpy.data.images["haz"]
    y, x = np.mgrid[0:64, 0:32]
    a = np.sin(np.pi * (x + .5) / 32) ** 2 * np.clip(y / 50, 0, 1) ** 1.2 * np.clip((64 - y) / 14, 0, 1)
    im = bpy.data.images.new("haz", 32, 64, float_buffer=True, is_data=True)
    im.pixels.foreach_set(np.dstack([a, a, a, np.ones_like(a)]).astype(np.float32).ravel())
    im.pack()
    return im


def _sale(sc, dg, c, ancho, w, hacia, desde=1.5):
    """Altura a la que una lámina de luz ya no corta el suelo ni los objetos de alrededor: baja por ella en columnas y se queda con el choque más alto. No mira por encima de `desde`: los techos y copas sí los cruza."""
    alto = -2
    for k in range(-8, 9):
        p, h = c + ancho * w * k / 8, desde
        while h > alto:
            ok, q, _, _, o, _ = sc.ray_cast(dg, p + hacia * h, -hacia, distance=h - alto)
            if not ok:
                break
            h = (q - p).dot(hacia)
            if not re.match(r"C\d\d\.[a-z_]+\d+\.|haz_|halo_|follaje_", o.name) and "plantas" not in o.name:
                alto = h
                break
            h -= .02
    return alto + .05


def haces(n, foco, hacia, cam, color, fuerza, cuantos=4, largo=200, ancho=None):
    """Rayos de luz: láminas que solo suman, detrás del personaje y paralelas al sol. Nacen apagadas justo encima de lo que atraviesan (suelo, cofres, barriles), para que no se vea el corte, llegan a su brillo 10 bloques después y siguen así hasta `largo`, lejos de cualquier encuadre: la punta no se ve aunque la cámara se abra o se mueva. Con `ancho`, un solo halo que envuelve un rayo vertical."""
    m = bpy.data.materials.new(f"haz_{n:02d}")
    m.use_nodes, m.surface_render_method = True, "BLENDED"
    nt = m.node_tree
    nt.nodes.clear()
    im, em, tr, ad, out = (_nodo(nt, "ShaderNode" + k) for k in ("TexImage", "Emission", "BsdfTransparent", "AddShader", "OutputMaterial"))
    im.image, em.inputs["Color"].default_value = _gradiente(), (*color, 1)
    if ancho:
        me = bpy.data.meshes.new("halo")
        me.from_pydata([foco + Vector((s * ancho, -.16, h)) for s, h in ((-1, 0), (1, 0), (1, largo), (-1, largo))], [], [(0, 1, 2, 3)])
    mul = _nodo(nt, "ShaderNodeMath", operation="MULTIPLY")
    mul.inputs[1].default_value = fuerza
    for x, y in ((im.outputs[0], mul.inputs[0]), (mul.outputs[0], em.inputs["Strength"]), (em.outputs[0], ad.inputs[0]), (tr.outputs[0], ad.inputs[1]), (ad.outputs[0], out.inputs[0])):
        nt.links.new(x, y)
    if ancho:
        for d, uv in zip(me.uv_layers.new(name="UVMap").data, ((0, .78), (1, .78), (1, 1), (0, 1))):
            d.uv = uv
        me.materials.append(m)
        o = bpy.data.objects.new(f"halo_{n:02d}", me)
        o.visible_shadow = False
        E.SH[n].objects.link(o)
        return [o]
    rnd, ver, made = random.Random(n), (foco - cam.matrix_world.translation).normalized(), []
    ancho = hacia.cross(ver).normalized()
    sc, dg = bpy.context.scene, bpy.context.evaluated_depsgraph_get()
    for i in range(cuantos):
        me = bpy.data.meshes.new("haz")
        w = rnd.uniform(.5, 1.5)
        c = foco + ver * (1.2 + 1.6 * i) + ancho * rnd.uniform(-2.6, 2.6)
        base = _sale(sc, dg, c, ancho, w, hacia)
        me.from_pydata([c + ancho * s * w + hacia * h for h in (base, base + 10, largo) for s in (-1, 1)], [], [(0, 1, 3, 2), (2, 3, 5, 4)])
        for d, uv in zip(me.uv_layers.new(name="UVMap").data, ((0, 0), (1, 0), (1, .78), (0, .78), (0, .78), (1, .78), (1, .78), (0, .78))):
            d.uv = uv
        me.materials.append(m)
        o = bpy.data.objects.new(f"haz_{n:02d}", me)
        o.visible_shadow = False
        E.SH[n].objects.link(o)
        made.append(o)
    return made


PIXEL = 1 / 64
SPRITES = [Path(L.W) / d / "textures/particle" for d in ("assets/texturepacks/BareSift/assets/the_sift", "assets/mods/the_sift/assets/the_sift", "assets/texturepacks/BareBones/assets/minecraft")]


def _sprite(nombre, rgb):
    """(material, ancho en metros) de una textura de partícula del juego o del mod. Las blancas y grises toman el tinte, como en el juego; las de color conservan el suyo."""
    ruta = next((d / f"{nombre}.png" for d in SPRITES if (d / f"{nombre}.png").exists()), None)
    assert ruta, f"mc_look: no hay partícula {nombre}"
    a = L.pixels(str(ruta))
    a = a[:a.shape[1]]
    v = a[..., :3][a[..., 3] > .5]
    propia = float(np.ptp(v, axis=1).max()) > .1
    k = f"sprite_{nombre}" + ("" if propia else "_" + "_".join(map(str, rgb)))

    def imagen(nt):
        uv, im = _nodo(nt, "ShaderNodeUVMap", uv_map="UVMap"), _nodo(nt, "ShaderNodeTexImage", interpolation="Closest")
        im.image = S._tira(f"sprite_{nombre}", [a])
        nt.links.new(uv.outputs[0], im.inputs[0])
        return im

    def color(nt):
        if propia:
            return imagen(nt).outputs["Color"]
        n = _nodo(nt, "ShaderNodeRGB")
        n.outputs[0].default_value = S.lineal(rgb)
        return n.outputs[0]
    m = S._traslucido(S._emision(k, color, 1.3), lambda nt: imagen(nt).outputs["Alpha"])
    m.surface_render_method = "DITHERED"
    return m, a.shape[1] * PIXEL


def _laminas(nombre, piezas):
    """Malla de cuadros planos [(x, y, z, sprite, rgb)] con el mismo tamaño de píxel para todas las partículas."""
    me, V, mats, idx = bpy.data.meshes.new(nombre), [], [], []
    for x, y, z, s, rgb in piezas:
        m, w = _sprite(s, rgb)
        if m not in mats:
            mats.append(m)
            me.materials.append(m)
        idx.append(mats.index(m))
        V += [(x + a * w / 2, y + b * w / 2, z) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    me.from_pydata(V, [], [tuple(range(i, i + 4)) for i in range(0, len(V), 4)])
    me.polygons.foreach_set("material_index", idx)
    for d, uv in zip(me.uv_layers.new(name="UVMap").data, ((0, 0), (1, 0), (1, 1), (0, 1)) * len(piezas)):
        d.uv = uv
    return me


def burst(n, at, f, count=16, speed=.06, up=.05, size=None, seed=1, mats=("#F7F3E3", "#F2B632"), life=18, bias=(0, 0, 0), sprites=("glitter_0", "glitter_2", "glitter_4")):
    """El burst de mc_particulas con texturas del juego teñidas con `mats` y el mismo píxel que las motas (`size` se ignora).
    Brillo: glitter_0..7 · polvo: generic_0..7 · golpe: spark_0..7 · ichor: ichor_splash_0..3 · música: note, sift_note."""
    antes = set(E.SH[n].objects)
    P.burst(n, at, f, count, speed, up, 1, seed, mats, life, bias)
    for i, o in enumerate(o for o in E.SH[n].objects if o not in antes):
        h = mats[i % len(mats)]
        o.data = _laminas("chispa", [(0, 0, 0, sprites[i % len(sprites)], tuple(int(h[k:k + 2], 16) for k in (1, 3, 5)))])
        for c in o.animation_data.action.fcurves:
            if c.data_path == "scale":
                for k in c.keyframe_points:
                    k.co.y = 1


ICHOR = ("#00FAFF", "#3B6EFF", "#F008FF", "#FF0594", "#FF7503", "#26FF91")


def _de_ichor(n, sprite, tinte, ancho, fuerza=1):
    """Partícula suelta del ichor: textura por tinte, y transparencia con el alfa de object.color."""
    k = f"ichor_{sprite}_{tinte}"
    m = bpy.data.materials.get(k)
    if not m:
        a = L.pixels(str(next(d / f"{sprite}.png" for d in SPRITES if (d / f"{sprite}.png").exists()))).copy()
        a[..., :3] *= [int(tinte[i:i + 2], 16) / 255 for i in (1, 3, 5)]

        def imagen(nt):
            uv, im = _nodo(nt, "ShaderNodeUVMap", uv_map="UVMap"), _nodo(nt, "ShaderNodeTexImage", interpolation="Closest")
            im.image = S._tira(k, [a])
            nt.links.new(uv.outputs[0], im.inputs[0])
            return im
        m = S._traslucido(S._emision(k, lambda nt: imagen(nt).outputs["Color"], fuerza), lambda nt: S._mate(nt, "MULTIPLY", imagen(nt).outputs["Alpha"], _nodo(nt, "ShaderNodeObjectInfo").outputs["Alpha"]))
    me = bpy.data.meshes.get(k) or bpy.data.meshes.new(k)
    if not me.polygons:
        me.from_pydata([(-.5, -.5, 0), (.5, -.5, 0), (.5, .5, 0), (-.5, .5, 0)], [], [(0, 1, 2, 3)])
        for d, uv in zip(me.uv_layers.new(name="UVMap").data, ((0, 0), (1, 0), (1, 1), (0, 1))):
            d.uv = uv
        me.materials.append(m)
    o = bpy.data.objects.new(f"C{n:02d}.{sprite}", me)
    E.SH[n].objects.link(o)
    o.scale = (ancho,) * 3
    return P._de_frente(n, o)


def ichor(n, almas=.8, gotas=1.2, lejos=32):
    """Lo que suelta el ichor visible del plano, como IchorSoulAmbient e IchorFluidParticle del mod: almas que suben unos 12 bloques en
    3 s y burbujas que revientan en gotas, teñidas con los seis colores del fluido. almas y gotas: cuántas nacen por segundo.
    Llamar con el plano ya montado. Nada nace delante de un personaje, y las almas tampoco pegadas al lente. Devuelve cuántas puso; 0 si no se ve ichor."""
    sup, cam = next((o for o in E.SH[n].objects if o.name.split(".")[2:3] == ["ichor"]), None), bpy.data.objects[f"CAM_{n:02d}"]
    if not sup:
        return 0
    sc, (a, b), rnd = bpy.context.scene, E.SHOTS[n], random.Random(n * 31)
    antes = sc.frame_current
    centros, sitios = [sup.matrix_world @ p.center for p in sup.data.polygons], {}
    raices = [o for o in E.SH[n].objects if o.type == "ARMATURE" and o.parent]
    for f in sorted({a, (a + b) // 2, b}):
        sc.frame_set(f)
        inv, abre = cam.matrix_world.inverted(), 18 / cam.data.lens
        actores = [inv @ o.matrix_world.translation for o in raices]
        sitios[f] = [(c, -q.z > .72 * min([-r.z for r in actores if r.z < 0], default=0)) for c in centros for q in [inv @ c] if 0 < -q.z < lejos and abs(q.x) < -q.z * abre * .56 and abs(q.y) < -q.z * abre
                     and not any(q.z > r.z - 1 and abs(q.x / q.z - r.x / r.z) * -r.z < 1.25 for r in actores if r.z < 0)]
    sc.frame_set(antes)
    puestas = 0

    def sitio(f, alma=False):
        v = [c for c, atras in sitios[min(sitios, key=lambda k: abs(k - f))] if atras or not alma]
        return rnd.choice(v) + Vector((rnd.uniform(-.3, .3), rnd.uniform(-.3, .3), 0)) if v else None
    f = a - 70
    while almas and f < b - 12:
        p, fase, sube = sitio(f, True), rnd.uniform(0, 6.28), rnd.uniform(.13, .165)
        if p:
            o = _de_ichor(n, "ichor_soul", "#FFFFFF", rnd.uniform(.48, .68))
            for t in range(0, 91, 3):
                o.location = p + Vector((math.sin(fase + t * .055) * .13, math.sin(fase * 1.7 + t * .03) * .1, .1 + sube * t))
                o.color = (1, 1, 1, .88 * min(1, t / 12, (90 - t) / 22))
                o.keyframe_insert("location", frame=f + t)
                o.keyframe_insert("color", index=3, frame=f + t)
            E.vis(o, (max(a, f), min(b, f + 90)))
            puestas += 1
        f += round(30 / almas * rnd.uniform(.6, 1.4))
    f = a + rnd.randrange(8)
    while gotas and f < b - 20:
        p, h, vida = sitio(f), rnd.choice(ICHOR), rnd.randrange(12, 22)
        if p:
            o = _de_ichor(n, "ichor_bubble", h, rnd.uniform(.1, .17))
            for t, z in ((0, .02), (vida, .12)):
                o.location = p + Vector((0, 0, z))
                o.keyframe_insert("location", frame=f + t)
            E.vis(o, (f, f + vida))
            burst(n, p + Vector((0, 0, .1)), f + vida + 1, 5, .035, .075, seed=f, mats=(h, rnd.choice(ICHOR)), life=16, sprites=[f"ichor_splash_{k}" for k in range(4)])
            puestas += 1
        f += round(30 / gotas * rnd.uniform(.6, 1.4))
    return puestas


def motas(n, foco, cam, sprites, rgb, cuantas, alza=None, capas=5, semilla=0):
    """Partículas del juego que flotan en capas, planas y de cara a la cámara: muchas al fondo y pocas cerca del lente. rgb: un color, o varios para repartirlos.
    Se quitan las que en algún cuadro del plano quedarían a menos de 1,1 bloques de la cámara, porque taparían la escena.
    El campo `motas` acepta un grupo (sprites, rgb, cuantas[, alza]) o una tupla de grupos; alza: bloques mínimos por encima del foco."""
    colores = rgb if isinstance(rgb[0], tuple) else (rgb,)
    rnd, made, (a, b) = random.Random(n * 7 + semilla * 1009), [], E.SHOTS[n]
    m = cam.matrix_world.copy()
    lejos = (foco - m.translation).length
    alto = 18 / cam.data.lens
    curvas = {c.array_index: c for c in cam.animation_data.action.fcurves if c.data_path == "location"} if cam.animation_data and cam.animation_data.action else {}
    ojo = {f: Vector([curvas[k].evaluate(f) if k in curvas else cam.location[k] for k in range(3)]) for f in range(a, b + 1, 2)}
    for i in range(capas):
        d0, piezas = lejos * (.6 + .5 * i), []
        for _ in range(max(1, round(cuantas * (.08 + .12 * i)))):
            d = d0 * rnd.uniform(.8, 1.25)
            u, v = rnd.uniform(-.62, .62), rnd.uniform(-1.05, 1.05)
            while alza is not None and v < .9 and (m @ Vector((u * alto * d, v * alto * d, -d))).z < foco.z + alza:
                v += .05
            piezas.append((u * alto * d, v * alto * d, d0 - d, rnd.choice(sprites), colores[0] if len(colores) == 1 else rnd.choice(colores)))
        w = Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(.3, 1))) * .0035 * d0 ** .5
        deriva = lambda f: w * (f - E.KEY[n]) + Vector((math.sin((f - E.KEY[n]) * .045 + i), math.cos((f - E.KEY[n]) * .04 + i * 2), math.sin((f - E.KEY[n]) * .06 + i))) * .05
        piezas = [q for q in piezas if all((m @ Vector((q[0], q[1], q[2] - d0)) + deriva(f) - e).length > 1.1 for f, e in ojo.items())]
        if not piezas:
            continue
        o = bpy.data.objects.new(f"motas_{n:02d}_{i}", _laminas("motas", piezas))
        o.visible_shadow = False
        E.SH[n].objects.link(o)
        o.matrix_world = m @ Matrix.Translation((0, 0, -d0))
        p = o.location.copy()
        for f in range(a, b + 9, 8):
            o.location = p + deriva(f)
            o.keyframe_insert("location", frame=f)
        made.append(o)
    return made


def _niebla():
    """Amplía el grupo NIEBLA de mc_sift: caída exponencial y más luz hacia donde está el sol."""
    g = S.niebla()
    rng, em = g.nodes["TRAMO"], g.nodes["COLOR"]
    k = rng.outputs["Result"].links[0].to_node
    v = {}
    for x in ("INICIO", "LARGO", "TOPE", "FUERZA"):
        v[x] = _nodo(g, "ShaderNodeValue", name=x)
    mate = lambda op, *q: S._mate(g, op, *q)
    d = mate("MAXIMUM", mate("SUBTRACT", rng.inputs["Value"].links[0].from_socket, v["INICIO"].outputs[0]), 0)
    fac = mate("MULTIPLY", mate("SUBTRACT", 1, mate("EXPONENT", mate("MULTIPLY", mate("DIVIDE", d, v["LARGO"].outputs[0]), -1))), v["TOPE"].outputs[0])
    g.links.new(fac, k.inputs[0])
    geo, sol, dot = _nodo(g, "ShaderNodeNewGeometry"), _nodo(g, "ShaderNodeCombineXYZ", name="HACIA"), _nodo(g, "ShaderNodeVectorMath", operation="DOT_PRODUCT")
    g.links.new(geo.outputs["Incoming"], dot.inputs[0])
    g.links.new(sol.outputs[0], dot.inputs[1])
    cara = mate("POWER", mate("MAXIMUM", mate("MULTIPLY", dot.outputs["Value"], -1), 0), 3)
    g.links.new(mate("ADD", 1, mate("MULTIPLY", cara, v["FUERZA"].outputs[0])), em.inputs["Strength"])
    return dict(grupo=g, sol=sol, color=em, tramo=rng, **v)


def _tramo(nb, c, hacia, f):
    ini, largo, tope = c["tramo"]
    for k, x in (("INICIO", ini), ("LARGO", largo), ("TOPE", tope), ("FUERZA", c["resplandor"] if c["sol"] else 0)):
        _clava(nb[k].outputs[0], "default_value", x, f)
    for i in range(3):
        _clava(nb["sol"].inputs[i], "default_value", hacia[i], f)
    if c["niebla"]:
        _clava(nb["color"].inputs["Color"], "default_value", S.lineal(c["niebla"]), f)


def _compositor(sc):
    """Suma viñeta al montaje aprobado de mc_episode.look y deja sus nodos listos para dar valores por plano."""
    t = sc.node_tree
    de = lambda k: next(n for n in t.nodes if n.bl_idname == k)
    hs, cb, gl, out = (de("CompositorNode" + k) for k in ("HueSat", "ColorBalance", "Glare", "Composite"))
    y, x = np.mgrid[0:96, 0:54]
    r = np.hypot((x - 26.5) / 27, (y - 50) / 50 * .95)
    a = 1 - np.clip((r - .45) / .85, 0, 1) ** 1.5
    im = bpy.data.images.get("viñeta") or bpy.data.images.new("viñeta", 54, 96, float_buffer=True, is_data=True)
    im.pixels.foreach_set(np.dstack([a, a, a, np.ones_like(a)]).astype(np.float32).ravel())
    im.pack()
    img, esc, mul = _nodo(t, "CompositorNodeImage"), _nodo(t, "CompositorNodeScale", space="RENDER_SIZE", frame_method="STRETCH"), _nodo(t, "CompositorNodeMixRGB", blend_type="MULTIPLY")
    img.image = im
    for p, q in ((img.outputs[0], esc.inputs[0]), (gl.outputs[0], mul.inputs[1]), (esc.outputs[0], mul.inputs[2]), (mul.outputs[0], out.inputs[0])):
        t.links.new(p, q)
    return dict(hs=hs, cb=cb, gl=gl, vi=mul)


def _color(n, c, f, base=False):
    m = lambda a, b: a if base else tuple(p * q for p, q in zip(a, b))
    _clava(n["hs"].inputs["Saturation"], "default_value", c["saturacion"], f)
    for campo, v0, k in (("lift", (1, 1, 1.02), "levanta"), ("gamma", (1.03, 1.02, 1), "gamma"), ("gain", (1.05, 1.02, .98), "gana")):
        _clava(n["cb"], campo, m(v0, c[k]), f)
    for k, v in zip(("Threshold", "Strength", "Size"), c["brillo"]):
        _clava(n["gl"].inputs[k], "default_value", v, f)
    _clava(n["vi"].inputs[0], "default_value", c["vineta"], f)
