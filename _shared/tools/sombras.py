"""Hace fijas las sombras de la escena abierta: EEVEE las calcula una vez por cuadro y no una por muestra.

EEVEE rehace en cada muestra las sombras de todo objeto que tenga un material con alfa, por si es translúcido. En texturas de píxeles el alfa es 0 o 1 y todas las muestras salen iguales, así que la sombra de esos objetos la da una copia invisible, opaca y con los huecos recortados. Lo que se ve no se toca: solo deja de dar sombra.
Lo que sí es translúcido (vidrio, humo) sigue dando la suya como siempre.

    blender -b escena.blend -P sombras.py        con CUADROS=1-50,61-80 y SALIDA=carpeta/f_%04d.png, o .jpg

Se pueden lanzar varios a la vez con los mismos cuadros: cada uno salta los que otro ya apartó con un archivo vacío. No guarda el .blend.
"""
import contextlib
import ctypes
import functools
import hashlib
import os
import sys
import tempfile
from pathlib import Path

import bmesh
import bpy
import numpy as np

_DIR = str(Path(__file__).resolve().parent)
if _DIR not in sys.path:
    sys.path.insert(0, _DIR)
try:
    import render_quieto as Q
except ImportError:
    Q = None

FIJA, RECORTE, OTRA = range(3)


def lee(serie, campo, ancho, tipo):
    a = np.empty(len(serie) * ancho, tipo)
    serie.foreach_get(campo, a)
    return a.reshape(-1, ancho) if ancho > 1 else a


def nodos(arbol):
    for n in arbol.nodes:
        yield n
        if n.type == "GROUP" and n.node_tree:
            yield from nodos(n.node_tree)


def curvas(x, campo=""):
    """Las curvas de la ranura de x que contienen ese campo: action.fcurves solo da la primera ranura, que puede ser la de otro."""
    ad = x.animation_data
    if not (ad and ad.action and ad.action_slot):
        return []
    return [c for l in ad.action.layers for t in l.strips if (b := t.channelbag(ad.action_slot)) for c in b.fcurves if campo in c.data_path]


def tira(arbol, n):
    """Cuántas copias de la textura hay en la tira por la que se desliza el nodo Mapping (las caras del jugador), o 0 si hace otra cosa."""
    l = n.inputs["Vector"].links
    k = round(1 / max(n.inputs["Scale"].default_value[0], 1e-6))
    ad, mueve = arbol.animation_data, curvas(arbol, f'nodes["{n.name}"]')
    pasos = [n.inputs["Location"].default_value[0]] + [p.co[1] for c in mueve for p in c.keyframe_points]
    recta = l and l[0].from_node.type == "TEX_COORD" and l[0].from_socket.name == "UV" and n.vector_type == "POINT" and not any(i.links for i in n.inputs if i.name != "Vector")
    quieta = np.allclose(n.inputs["Scale"].default_value, (1 / k, 1, 1)) and not any(n.inputs["Rotation"].default_value) and not any(n.inputs["Location"].default_value[1:])
    salta = all(c.array_index == 0 and c.data_path.endswith("inputs[1].default_value") and {p.interpolation for p in c.keyframe_points} == {"CONSTANT"} for c in mueve) and not (ad and ad.drivers)
    return k if recta and quieta and salta and np.allclose(np.array(pasos) * k % 1 % (1 - 1e-4), 0, atol=1e-3) else 0


@functools.lru_cache(None)
def alfa(m):
    """None si el material nunca es transparente; (imagen, copias) si su alfa sale directo de una textura de píxeles con 0 y 1; False en otro caso."""
    if not m or not m.use_transparent_shadow or not m.use_nodes:
        return None
    ns = list(nodos(m.node_tree))
    sueltos = [n for n in ns if n.type in ("BSDF_TRANSPARENT", "HOLDOUT")]
    pide = [n.inputs["Alpha"] for n in ns if n.type == "BSDF_PRINCIPLED" and (n.inputs["Alpha"].links or n.inputs["Alpha"].default_value < 1)]
    if not sueltos and not pide:
        return None
    if sueltos or len(pide) > 1 or not pide[0].links:
        return False
    l = pide[0].links[0]
    n = l.from_node
    if n.type != "TEX_IMAGE" or l.from_socket.name != "Alpha" or n.interpolation != "Closest" or n.extension != "REPEAT" or not n.image or n.image.source not in ("FILE", "GENERATED"):
        return False
    v = n.inputs["Vector"].links
    k = 1 if not v else tira(m.node_tree, v[0].from_node) if v[0].from_node.type == "MAPPING" else 0
    return (n.image, k) if k and llenos(n.image, k) is not None else False


@functools.lru_cache(None)
def llenos(im, k):
    w, h = im.size
    a = np.empty(w * h * 4, np.float32)
    im.pixels.foreach_get(a)
    a = a[3::4].reshape(h, w)
    if w % k or not ((a < 1e-3) | (a > .999)).all():
        return None
    copias = np.split(a > .5, k, axis=1)
    return copias[0] if all((c == copias[0]).all() for c in copias) else None


def rectangulos(lleno):
    """Zonas llenas de la rejilla como rectángulos (x0, y0, x1, y1) que no se pisan."""
    libre, out = lleno.copy(), []
    for y, x in np.argwhere(lleno):
        if not libre[y, x]:
            continue
        x1 = x
        while x1 < libre.shape[1] and libre[y, x1]:
            x1 += 1
        y1 = y
        while y1 < libre.shape[0] and libre[y1, x:x1].all():
            y1 += 1
        libre[y:y1, x:x1] = False
        out.append((x, y, x1, y1))
    return np.array(out, float).reshape(-1, 4)


@functools.lru_cache(None)
def zona(im, k, u0, v0, u1, v1):
    """Rectángulos llenos dentro de ese trozo de la textura, en fracciones del trozo. La textura se repite fuera de 0 a 1."""
    lleno = llenos(im, k)
    h, w = lleno.shape
    a, b, c, d = u0 * w, v0 * h, u1 * w, v1 * h
    xs, ys = (np.arange(np.floor(i + 2e-3), max(np.ceil(j - 2e-3), np.floor(i + 2e-3) + 1)).astype(int) for i, j in ((a, c), (b, d)))
    parte = lleno[np.ix_(ys % h, xs % w)]
    r = min(rectangulos(parte), rectangulos(parte.T)[:, [1, 0, 3, 2]], key=len) + (xs[0], ys[0], xs[0], ys[0])
    ancho = np.array((max(c - a, 1e-9), max(d - b, 1e-9)) * 2)
    r = (r - (a, b, a, b)) / ancho
    cerca = 4e-3 / ancho
    return np.where(r < cerca, 0, np.where(r > 1 - cerca, 1, r))


def clases(o):
    """Clase de cada cara y, para las que tienen huecos: caras, esquina, dos lados y rectángulos llenos."""
    me = o.data
    a = [alfa(s.material) for s in o.material_slots]
    cual = np.minimum(lee(me.polygons, "material_index", 1, np.int32), len(a) - 1)
    clase = np.array([FIJA if x is None else OTRA for x in a])[cual]
    con = np.flatnonzero(np.array([bool(x) for x in a])[cual] & (lee(me.polygons, "loop_total", 1, np.int32) == 4))
    if not len(con) or not me.uv_layers:
        return clase, []
    esq = lee(me.polygons, "loop_start", 1, np.int32)[con][:, None] + np.arange(4)
    uv = lee(next(u for u in me.uv_layers if u.active_render).data, "uv", 2, np.float32)[esq].astype(float)
    p = lee(me.vertices, "co", 3, np.float32)[lee(me.loops, "vertex_index", 1, np.int32)[esq]].astype(float)
    lo, hi = uv.min(1), uv.max(1)
    k = [np.abs(uv - np.stack([x[:, 0], y[:, 1]], 1)[:, None]).max(2) < 1e-5 for x, y in ((lo, lo), (hi, lo), (hi, hi), (lo, hi))]
    f = np.arange(len(con))
    q = [p[f, x.argmax(1)] for x in k]
    bien = np.all([x.sum(1) == 1 for x in k], 0) & (np.abs(q[0] + q[2] - q[1] - q[3]).max(1) < 1e-4)
    grupos, de = np.unique(np.column_stack([cual[con], np.column_stack([lo, hi]).round(6)])[bien], axis=0, return_inverse=True)
    partes = []
    for i, g in enumerate(grupos):
        c, r = f[bien][de.ravel() == i], zona(*a[int(g[0])], *g[1:])
        entera = len(r) == 1 and (r[0] == (0, 0, 1, 1)).all()
        clase[con[c]] = FIJA if entera else RECORTE
        if not entera:
            partes.append((con[c], q[0][c], (q[1] - q[0])[c], (q[3] - q[0])[c], r))
    return clase, partes


@functools.lru_cache(None)
def huella(me):
    """Lo que decide la sombra de una malla sin modificadores: dos copias de la misma malla dan la misma."""
    h = hashlib.blake2b()
    for serie, campo, ancho, tipo in ((me.vertices, "co", 3, np.float32), (me.loops, "vertex_index", 1, np.int32), (me.polygons, "loop_total", 1, np.int32), (me.polygons, "material_index", 1, np.int32), *((u.data, "uv", 2, np.float32) for u in me.uv_layers if u.active_render)):
        h.update(lee(serie, campo, ancho, tipo).tobytes() + b"|")
    return h.digest()


def opaco():
    m = bpy.data.materials.get("sombra_fija") or bpy.data.materials.new("sombra_fija")
    m.use_transparent_shadow = False
    return m


def quieta(me, clase, partes):
    """Las caras sin huecos tal cual y un rectángulo por cada zona llena de las demás."""
    ini, tot = lee(me.polygons, "loop_start", 1, np.int32)[clase == FIJA], lee(me.polygons, "loop_total", 1, np.int32)[clase == FIJA]
    esq = np.repeat(ini - (np.cumsum(tot) - tot), tot) + np.arange(tot.sum())
    v = [lee(me.vertices, "co", 3, np.float32)[lee(me.loops, "vertex_index", 1, np.int32)[esq]]]
    v += [(o[:, None, None] + e1[:, None, None] * r[None, :, [0, 2, 2, 0], None] + e2[:, None, None] * r[None, :, [1, 1, 3, 3], None]).reshape(-1, 3) for _, o, e1, e2, r in partes]
    v = np.concatenate(v).astype(np.float32)
    tot = np.concatenate([tot, np.full((len(v) - len(esq)) // 4, 4)]).astype(np.int32)
    s = bpy.data.meshes.new(f"{me.name}.sombra")
    s.vertices.add(len(v))
    s.loops.add(len(v))
    s.polygons.add(len(tot))
    s.attributes["position"].data.foreach_set("vector", v.ravel())
    s.attributes[".corner_vert"].data.foreach_set("value", np.arange(len(v), dtype=np.int32))
    s.polygons.foreach_set("loop_start", (np.cumsum(tot) - tot).astype(np.int32))
    s.update(calc_edges=True)
    s.materials.append(opaco())
    return s


@functools.lru_cache(None)
def texeles(im, k, x0, y0, x1, y1):
    """Rectángulos llenos entre esos texeles, en texeles; los que tocan el borde del trozo no acaban, para que un redondeo no se coma el canto."""
    lleno = llenos(im, k)
    r = rectangulos(lleno[np.ix_(np.arange(y0, y1) % lleno.shape[0], np.arange(x0, x1) % lleno.shape[1])]) + (x0, y0, x0, y0)
    return [(-np.inf if a == x0 else a, -np.inf if b == y0 else b, np.inf if c == x1 else c, np.inf if d == y1 else d) for a, b, c, d in r]


def recorta(p, r):
    """El polígono p, con u y v en las dos primeras columnas, dentro del rectángulo r."""
    for eje, lado, signo in ((0, r[0], 1), (1, r[1], 1), (0, r[2], -1), (1, r[3], -1)):
        if np.isinf(lado) or not p:
            continue
        q = []
        for a, b in zip(p, p[1:] + p[:1]):
            da, db = signo * (a[eje] - lado), signo * (b[eje] - lado)
            if da >= 0:
                q.append(a)
            if da * db < 0:
                q.append(a + (b - a) * da / (da - db))
        p = q
    return p


def movida(o):
    """La malla con el bisel puesto y sin los huecos. El esqueleto, que va después, la mueve igual que a la original."""
    a = [alfa(s.material) for s in o.material_slots]
    q = o.copy()
    q.animation_data_clear()
    q.parent, q.hide_viewport = None, False
    for m in [m for m in q.modifiers if m.type != "BEVEL"]:
        q.modifiers.remove(m)
    bpy.context.scene.collection.objects.link(q)
    ve = bpy.context.evaluated_depsgraph_get()
    s = bpy.data.meshes.new_from_object(q.evaluated_get(ve), preserve_all_data_layers=True, depsgraph=ve)
    bpy.data.objects.remove(q)
    bm = bmesh.new()
    bm.from_mesh(s)
    uv, peso = bm.loops.layers.uv[next(u.name for u in s.uv_layers if u.active_render)], bm.verts.layers.deform.active
    quien = lambda f: a[min(f.material_index, len(a) - 1)]

    def trozo(f):
        lleno = llenos(*quien(f))
        p = np.array([l[uv].uv for l in f.loops]) * lleno.shape[::-1]
        lo = np.floor(p.min(0) + 2e-3)
        return p, texeles(*quien(f), *lo.astype(int), *np.maximum(np.ceil(p.max(0) - 2e-3), lo + 1).astype(int))
    entera = [(-np.inf, -np.inf, np.inf, np.inf)]
    mixtas = [f for f in bm.faces if quien(f) and trozo(f)[1] != entera]
    for f in bmesh.ops.triangulate(bm, faces=mixtas, quad_method="FIXED")["faces"] if mixtas else []:
        p, r = trozo(f)
        if r == entera:
            continue
        v = [l.vert for l in f.loops]
        for z in r:
            nuevos = []
            for *_, x, y, w in recorta(list(np.hstack([p, np.eye(3)])), z):
                n = bm.verts.new(v[0].co * x + v[1].co * y + v[2].co * w)
                for vieja, cuanto in zip(v, (x, y, w)):
                    for g, c in vieja[peso].items() if peso else ():
                        n[peso][g] = n[peso].get(g, 0) + c * cuanto
                nuevos.append(n)
            if len(nuevos) > 2:
                bm.faces.new(nuevos)
        bm.faces.remove(f)
    for f in bm.faces:
        f.material_index = 0
    bm.to_mesh(s)
    bm.free()
    s.name = f"{o.data.name}.sombra"
    s.materials.clear()
    s.materials.append(opaco())
    return s


def solo(me, caras):
    """Copia de la malla con solo esas caras."""
    bm = bmesh.new()
    bm.from_mesh(me)
    bm.faces.ensure_lookup_table()
    bmesh.ops.delete(bm, geom=[bm.faces[i] for i in np.flatnonzero(~caras)], context="FACES")
    s = me.copy()
    bm.to_mesh(s)
    bm.free()
    return s


def copia(o, me):
    q = o.copy()
    q.data = me
    q.visible_shadow, q.visible_camera = True, False
    for c in o.users_collection:
        c.objects.link(q)
    return q


def sale(o, cuadros):
    """Si el objeto se renderiza en alguno de esos cuadros."""
    curva = curvas(o, "hide_render")
    return any(curva[0].evaluate(f) < .5 for f in cuadros) if curva else not o.hide_render


def fija(cuadros):
    """Crea las copias que dan sombra y devuelve los objetos que dejan de darla y las copias."""
    hechas, callados, copias, iguales = {}, [], [], []
    for o in [o for o in bpy.context.scene.objects if o.type == "MESH" and o.visible_shadow and len(o.data.polygons) and sale(o, cuadros)]:
        materiales = tuple(s.material for s in o.material_slots)
        a = [alfa(m) for m in materiales]
        if not any(a):
            continue
        mods = [m.type for m in o.modifiers]
        clave = (o.data, materiales, tuple(mods)) if mods or False in a else (huella(o.data), tuple(a))
        if clave not in hechas:
            clase, partes = clases(o)
            translucido = (clase == OTRA).any()
            if o.data.shape_keys or mods not in ([], ["BEVEL"], ["ARMATURE"], ["BEVEL", "ARMATURE"]) or mods and translucido:
                hechas[clave] = None
            elif mods:
                hechas[clave] = movida(o), None
            else:
                hechas[clave] = quieta(o.data, clase, partes), solo(o.data, clase == OTRA) if translucido else None
        if not hechas[clave]:
            iguales.append(o.name)
            continue
        sombra, resto = hechas[clave]
        if len(sombra.polygons):
            q = copia(o, sombra)
            copias.append(q)
            for s in q.material_slots:
                s.link = "DATA"
            for m in [m for m in q.modifiers if m.type == "BEVEL"]:
                q.modifiers.remove(m)
        if resto:
            copias.append(copia(o, resto))
        o.visible_shadow = False
        callados.append(o)
    print(f"I| sombras fijas en {len(callados)} objetos" + (f"; {len(iguales)} siguen como estaban" if iguales else ""), flush=True)
    return callados, copias


def dice(hacer):
    """Lo que Blender escribe mientras tanto, también desde C."""
    c = ctypes.CDLL("ucrtbase" if os.name == "nt" else None)
    sys.stdout.flush()
    c.fflush(None)
    antes = os.dup(1), os.dup(2)
    with tempfile.TemporaryFile() as t:
        try:
            for fd in (1, 2):
                os.dup2(t.fileno(), fd)
            hacer()
        finally:
            sys.stdout.flush()
            c.fflush(None)
            for fd, a in zip((1, 2), antes):
                os.dup2(a, fd)
                os.close(a)
        t.seek(0)
        return t.read().decode(errors="replace")


def _orden_cuadros(toma, modo):
    if modo == "rev":
        return list(reversed(toma))
    if modo.startswith("rot:"):
        k, n = map(int, modo[4:].split("/"))
        i = len(toma) * k // max(n, 1)
        return toma[i:] + toma[:i]
    return list(toma)


def dibuja(cuadros, salida):
    sc = bpy.context.scene
    sc.render.use_persistent_data = True
    if sc.use_nodes and sc.render.engine == "BLENDER_EEVEE_NEXT" and os.environ.get("GPU_COMPOSITOR", "1") != "0":
        if hasattr(sc.render, "compositor_device"):
            sc.render.compositor_device = "GPU"
        if hasattr(sc.render, "compositor_precision"):
            sc.render.compositor_precision = "FULL"
    callados, copias = fija(cuadros) if sc.render.engine == "BLENDER_EEVEE_NEXT" else ([], [])
    puestas = bool(callados)
    modo = os.environ.get("ORDEN_CUADROS", "fwd")
    grupos = Q.tomas(sc, cuadros) if Q else [list(cuadros)]
    for toma in grupos:
        if not any(not Path(salida % f).exists() for f in toma):
            continue
        with (Q.quieto(sc, toma) if Q else contextlib.nullcontext()):
            for f in _orden_cuadros(toma, modo):
                p = Path(salida % f)
                try:
                    p.open("xb").close()
                except FileExistsError:
                    continue
                parcial = p.with_name(f"_{p.name}")
                # Los Blender que comparten una toma usan todos las mismas sombras.
                nota = p.with_name(f"_toma_{max((m.frame for m in sc.timeline_markers if m.frame <= f), default=0)}")
                es_jpg = p.suffix.lower() == ".jpg"
                sc.render.image_settings.file_format = "JPEG" if es_jpg else "PNG"
                if not es_jpg and not sc.render.film_transparent:
                    sc.render.image_settings.color_mode = "RGB"
                sc.render.filepath = str(parcial)
                sc.frame_set(f)
                while True:
                    if callados and puestas == nota.exists():
                        puestas = not puestas
                        for o in callados:
                            o.visible_shadow = not puestas
                        for o in copias:
                            o.visible_shadow = puestas
                    if "Shadow buffer full" not in dice(lambda: bpy.ops.render.render(write_still=True)) or not puestas:
                        break
                    # Sin sitio para todas, EEVEE deja algunas a baja resolución: rehechas en cada muestra se promedian, pero fijas se ven como rayas.
                    nota.touch()
                    print(f"I| cuadro {f}: las sombras no caben en la memoria; la toma sigue con las de siempre, más lentas", flush=True)
                os.replace(parcial, p)


if __name__ == "__main__":
    dibuja([f for r in os.environ["CUADROS"].split(",") for a, _, b in [r.partition("-")] for f in range(int(a), int(b or a) + 1)], os.environ["SALIDA"])
