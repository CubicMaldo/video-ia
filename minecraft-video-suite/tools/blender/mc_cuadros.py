"""Huella de cada cuadro: resume todo lo que se ve en él, para repetir solo los cuadros que cambian y reutilizar los que solo cambiaron de sitio.

mc_shots.py lo pasa después de shots.py y deja en el archivo de la variable CUADROS {plano: [huella del plano, [huella de cada cuadro]]}.
Entra el contenido entero de los datos (propiedades, mallas, pesos, imágenes, nodos, mundo, compositor y ajustes de render) con cada
animación evaluada en ese cuadro. Si el plano usa algo que depende del tiempo por otra vía (drivers, simulaciones, desenfoque de
movimiento), sus cuadros valen solo con la huella del plano entero, como antes.
Prueba: blender -b --factory-startup --python-exit-code 1 -P tools/blender/test_mc_cuadros.py
"""
import hashlib
import json
import os
import struct
import sys
from bisect import bisect_right
from pathlib import Path

import bpy
import numpy as np

T = bpy.types
IGNORA = {
    "rna_type", "name_full", "users", "use_fake_user", "use_extra_user", "is_evaluated", "original", "session_uid", "tag", "is_embedded_data", "is_missing",
    "is_library_indirect", "is_runtime_data", "library", "library_weak_reference", "asset_data", "override_library", "preview", "animation_data", "id_type",
    "matrix_world", "matrix_local", "matrix_basis", "matrix_channel", "matrix", "dimensions", "bound_box", "hide_render", "hide_viewport", "hide_select",
    "select", "is_active", "active_shape_key", "active_shape_key_index", "active_material", "active_material_index", "filepath", "filepath_raw", "frame_start",
    "frame_end", "frame_current", "color_tag", "execution_time", "is_registered_node_type", "internal_links", "motion_path", "is_updated", "is_updated_data",
}
SIN_IMAGEN = "ARMATURE", "CAMERA", "LATTICE", "SPEAKER"
CON_TIEMPO = {
    "PARTICLE_SYSTEM", "PARTICLE_INSTANCE", "CLOTH", "COLLISION", "FLUID", "SOFT_BODY", "DYNAMIC_PAINT", "OCEAN", "WAVE", "BUILD", "EXPLODE", "MESH_CACHE",
    "MESH_SEQUENCE_CACHE", "NODES", "SURFACE"}


def md5(*x):
    h = hashlib.md5()
    for y in x:
        h.update(y if isinstance(y, bytes) else repr(y).encode())
    return h.digest()


def _tabla(col, campo, tipo, ancho=1):
    a = np.empty(len(col) * ancho, tipo)
    col.foreach_get(campo, a)
    return a.tobytes()


CAMPOS = {"FLOAT": ("value", "f4", 1), "INT": ("value", "i4", 1), "INT8": ("value", "i4", 1), "BOOLEAN": ("value", "?", 1), "FLOAT_VECTOR": ("vector", "f4", 3), "FLOAT2": ("vector", "f4", 2),
          "FLOAT_COLOR": ("color", "f4", 4), "BYTE_COLOR": ("color", "f4", 4), "INT32_2D": ("value", "i4", 2), "INT16_2D": ("value", "i4", 2), "QUATERNION": ("value", "f4", 4)}


def curvas(x):
    """Las curvas de x en su ranura de la acción: un objeto y sus datos comparten acción. `action.fcurves` solo da las de la primera."""
    ad = getattr(x, "animation_data", None)
    if not ad or not ad.action or not ad.action_slot:
        return []
    return [c for capa in ad.action.layers for tira in capa.strips if (b := tira.channelbag(ad.action_slot)) for c in b.fcurves if not c.mute]


def valores(c, cuadros):
    """El valor de la curva en cada cuadro."""
    ks = c.keyframe_points
    xy = np.empty(len(ks) * 2, np.float32)
    ks.foreach_get("co", xy)
    x, y = xy[::2], xy[1::2]
    if c.extrapolation != "CONSTANT" or len(c.modifiers) or not len(ks) or (x != np.round(x)).any() or any(k.interpolation != "CONSTANT" for k in ks):
        return [c.evaluate(f) for f in cuadros]
    return y[np.maximum(np.searchsorted(x, cuadros, "right") - 1, 0)].tolist()


def quieta(c):
    """Si la curva da siempre el mismo valor."""
    ks = c.keyframe_points
    return c.extrapolation == "CONSTANT" and not len(c.modifiers) and all(k.interpolation in ("BEZIER", "LINEAR", "CONSTANT") for k in ks) and len(
        {v for k in ks for v in ((k.co.y, k.handle_left.y, k.handle_right.y) if k.interpolation == "BEZIER" else (k.co.y,))}) == 1


def _malla(me, pesos):
    partes = [len(me.vertices), len(me.edges), len(me.loops), _tabla(me.polygons, "loop_start", "i4")]
    for a in me.attributes:
        partes += [(a.name, a.domain, a.data_type), _tabla(a.data, *CAMPOS[a.data_type]) if a.data_type in CAMPOS else [str(getattr(d, "value", d)) for d in a.data]]
    if pesos:
        partes.append([[(g.group, g.weight) for g in v.groups] for v in me.vertices])
    return md5(*partes)


def _limpio(v):
    """Blender deja sin inicializar el cuarto valor de algunos colores: esos restos, de 1e-43, cuentan como cero."""
    return 0. if isinstance(v, float) and abs(v) < 1e-30 else v


def _imagen(im):
    """Los píxeles, no el archivo: un EXR lleva dentro la fecha."""
    a = np.empty(len(im.pixels), np.float32)
    im.pixels.foreach_get(a)
    return md5(a.tobytes())


class Escena:
    def __init__(self, sc):
        self.sc, self.fijo, self.usa, self.anima, self.raro, self.cierres = sc, {}, {}, {}, set(), {}
        self.pesos = {o.data for o in bpy.data.objects if o.type == "MESH" and len(o.vertex_groups)}
        self.props = {}

    def _props(self, x):
        k = type(x)
        if k not in self.props:
            self.props[k] = [(p.identifier, p.type, getattr(p, "is_array", False) or getattr(p, "is_enum_flag", False)) for p in x.bl_rna.properties if p.identifier not in IGNORA]
        return self.props[k]

    def _curvas(self, x):
        """Las curvas de x, y las propiedades que mandan: su valor guardado no cuenta."""
        ad = getattr(x, "animation_data", None)
        if ad and (ad.drivers or ad.nla_tracks or ad.action and (ad.action_influence != 1 or ad.action_blend_type != "REPLACE")):
            self.raro.add(self._clave(x))
        propias, mandan = [c for c in curvas(x) if c.data_path not in ("hide_render", "hide_viewport")], set()
        for c in propias:
            dueño, _, campo = c.data_path.rpartition(".")
            try:
                mandan.add(((x.path_resolve(dueño) if dueño else x).as_pointer(), campo, c.array_index))
            except ValueError:
                self.raro.add(self._clave(x))
        return propias, mandan

    def _clave(self, x):
        return type(x).__name__, x.name_full if not x.is_embedded_data else "", x.as_pointer()

    def _valor(self, x, mandan, visto, usa):
        """Todas las propiedades de x; a los bloques de datos ajenos solo los nombra y los apunta en `usa`."""
        p = x.as_pointer()
        if (type(x), p) in visto:
            return type(x).__name__, getattr(x, "name", "")
        visto.add((type(x), p))
        if isinstance(x, T.NodeLink):
            return x.from_node.name, x.from_socket.identifier, x.to_node.name, x.to_socket.identifier, x.is_muted
        out = [type(x).__name__]
        for campo, tipo, lista in self._props(x):
            try:
                v = getattr(x, campo)
            except (AttributeError, RuntimeError):
                continue
            if tipo == "POINTER":
                if isinstance(v, T.ID):
                    if not isinstance(v, T.Scene):
                        usa.append(v)
                        out.append((campo, type(v).__name__, "" if v.is_embedded_data else v.name_full))
                elif v is not None:
                    out.append((campo, self._valor(v, mandan, visto, usa)))
            elif tipo == "COLLECTION":
                partes = []
                for y in v:
                    if isinstance(y, T.ID):
                        usa.append(y)
                        partes.append(y.name_full)
                    elif y is not None:
                        partes.append(self._valor(y, mandan, visto, usa))
                out.append((campo, partes))
            elif lista:
                v = sorted(v) if isinstance(v, set) else [y for fila in v for y in (fila if hasattr(fila, "__len__") else (fila,))]
                out.append((campo, [None if (p, campo, i) in mandan else _limpio(y) for i, y in enumerate(v)]))
            elif (p, campo, 0) not in mandan:
                out.append((campo, _limpio(v)))
        return out

    def dato(self, x):
        """Apunta la huella fija de un bloque de datos, sus curvas y los bloques que usa."""
        k = self._clave(x)
        if k in self.fijo:
            return k
        self.fijo[k] = b""
        propias, mandan = self._curvas(x)
        usa = []
        if isinstance(x, T.Mesh):
            h = _malla(x, x in self.pesos)
            usa += [m for m in x.materials if m] + ([x.shape_keys] if x.shape_keys else [])
            h = md5(h, [m.name_full if m else "" for m in x.materials], x.shape_keys.name if x.shape_keys else "")
        elif isinstance(x, T.Image):
            h = md5(_imagen(x), x.source, x.colorspace_settings.name, x.alpha_mode, tuple(x.size), x.use_view_as_render)
            if x.source in ("SEQUENCE", "MOVIE"):
                self.raro.add(k)
        else:
            h = md5(self._valor(x, mandan, set(), usa))
        if isinstance(x, T.Object) and any(m.type in CON_TIEMPO for m in x.modifiers) or isinstance(x, T.NodeTree) and any(n.type == "SCENE_TIME" for n in x.nodes):
            self.raro.add(k)
        self.anima[k] = [c for c in propias if not quieta(c)]
        self.fijo[k] = md5(h, [(c.data_path, c.array_index, quieta(c) and c.evaluate(0)) for c in propias])
        self.usa[k] = [self.dato(y) for y in usa]
        return k

    def cierre(self, x):
        """x y todo lo que alcanza: padres, materiales, texturas, esqueleto."""
        raiz = self.dato(x)
        if raiz not in self.cierres:
            hechos, cola = set(), [raiz]
            while cola:
                k = cola.pop()
                if k not in hechos:
                    hechos.add(k)
                    cola += self.usa[k]
            self.cierres[raiz] = frozenset(hechos)
        return self.cierres[raiz]


def huellas(sc, planos):
    """{plano: [huella de cada cuadro]}, o la huella del plano con el número de cuadro donde no se puede afinar."""
    e, capa = Escena(sc), bpy.context.view_layer
    fuera = {o for c in _capas(capa.layer_collection) if c.exclude or c.collection.hide_render for o in c.collection.all_objects} - {
        o for c in _capas(capa.layer_collection) if not (c.exclude or c.collection.hide_render) for o in c.collection.objects}
    ojos = {o: next((c for c in curvas(o) if c.data_path == "hide_render"), None) for o in sc.objects}
    objetos = sorted((o for o in sc.objects if o not in fuera and o.type not in SIN_IMAGEN and (o.type != "EMPTY" or o.instance_type != "NONE")), key=lambda o: o.name)
    marcas = sorted((m.frame, m.name, m.camera) for m in sc.timeline_markers if m.camera)
    comun, usa = [], []
    for x in (sc.render, sc.eevee, sc.view_settings, sc.display_settings, capa.eevee):
        comun.append(e._valor(x, set(), set(), usa))
    comun += [(p.identifier, getattr(capa, p.identifier)) for p in capa.bl_rna.properties if p.type == "BOOLEAN"]
    base = frozenset().union(*(e.cierre(x) for x in (sc.world, sc.node_tree if sc.use_nodes else None, capa.material_override, *usa) if x))
    comun, out = md5(comun), {}
    for n, (a, b, _, plano) in planos.items():
        cuadros = range(a, b + 1)
        ve = {o: [v < .5 for v in valores(c, cuadros)] if (c := ojos[o]) else [not o.hide_render] * len(cuadros) for o in objetos}
        ve = {o: v for o, v in ve.items() if any(v)}
        vivos, juntos, lista = {}, {}, []

        def vivo(k):
            if k not in vivos:
                vivos[k] = [struct.pack(f"{len(v)}d", *v) for v in zip(*(valores(c, cuadros) for c in e.anima[k]))]
            return vivos[k]

        raro = sc.render.use_motion_blur
        for i, f in enumerate(cuadros):
            cam = marcas[max(0, bisect_right([m[0] for m in marcas], f) - 1)][2] if marcas else sc.camera
            clave = cam, tuple(o for o, v in ve.items() if v[i])
            if clave not in juntos:
                todos = base.union(e.cierre(cam), *(e.cierre(o) for o in clave[1]))
                raro = raro or bool(todos & e.raro)
                orden = sorted(todos, key=lambda k: (k[:2], e.fijo[k]))
                juntos[clave] = md5(cam.name, [o.name for o in clave[1]], *(e.fijo[k] for k in orden)), [vivo(k) for k in orden if e.anima[k]]
            quien, filas = juntos[clave]
            lista.append(hashlib.md5(comun + quien + b"".join([v[i] for v in filas])).hexdigest()[:20])
        out[n] = [f"{plano}:{f}" for f in cuadros] if raro else lista
    return out


def _capas(capa):
    yield capa
    for c in capa.children:
        yield from _capas(c)


if __name__ == "__main__":
    planos = json.loads(Path(sys.argv[sys.argv.index("--") + 1]).with_name("planos.json").read_text(encoding="utf-8"))
    Path(os.environ["CUADROS"]).write_text(json.dumps({n: [planos[n][3], v] for n, v in huellas(bpy.context.scene, planos).items()}), encoding="utf-8")
