"""Quita trabajo repetido a un render de Blender sin cambiar un píxel. Se usa dentro de Blender y no guarda nada en el .blend.

    import render_quieto as Q
    for cuadros in Q.tomas(escena, [1, 2, 3, 40]):
        with Q.quieto(escena, cuadros):
            ...renderizar esos cuadros...

Un material o un grupo de nodos con claves de animación se reconstruye en cada cuadro, y con él todos los materiales que lo usan, aunque su valor no cambie en toda la toma.
`quieto` suelta durante el bloque la animación que da el mismo valor en todos los cuadros pedidos y apaga las colecciones donde no se ve nada; al salir lo deja como estaba.
Prueba: blender -b --factory-startup --python-exit-code 1 -P _shared/tools/test_render_quieto.py
"""
from bisect import bisect_right
from contextlib import contextmanager

import bpy

CON_ARBOL = "materials", "worlds", "lights", "scenes"


def tomas(sc, cuadros):
    """Los cuadros repartidos por toma, según los marcadores con cámara."""
    cortes, out = sorted(m.frame for m in sc.timeline_markers if m.camera), {}
    for f in cuadros:
        out.setdefault(bisect_right(cortes, f), []).append(f)
    return list(out.values())


def curva(x, campo):
    """La curva de esa propiedad en la ranura de x: action.fcurves solo da la primera, que puede ser la de otro objeto."""
    ad = x.animation_data
    if not (ad and ad.action and ad.action_slot):
        return None
    bolsas = (b for l in ad.action.layers for t in l.strips if (b := t.channelbag(ad.action_slot)))
    return next((c for b in bolsas for c in b.fcurves if c.data_path == campo and not c.mute), None)


def se_ve(o, cuadros):
    c = curva(o, "hide_render")
    return any(c.evaluate(f) < .5 for f in cuadros) if c else not o.hide_render


def _capas(capa):
    for c in capa.children:
        yield c
        yield from _capas(c)


def _animados():
    """Cada bloque de datos cuya única animación es una acción aplicada entera."""
    ids = [x for p in bpy.data.bl_rna.properties if p.type == "COLLECTION" for x in getattr(bpy.data, p.identifier) if hasattr(x, "animation_data")]
    ids += [x.node_tree for n in CON_ARBOL for x in getattr(bpy.data, n) if x.node_tree]
    for x in ids:
        ad = x.animation_data
        if ad and ad.action and len(ad.action.slots) == 1 and not ad.drivers and not ad.nla_tracks and ad.action_influence == 1 and ad.action_blend_type == "REPLACE":
            yield x, ad


def _coincide(x, c, f):
    """Si la propiedad tiene ya el valor de su curva en el cuadro f."""
    try:
        v = x.path_resolve(c.data_path)
    except ValueError:
        return True
    v, e = v[c.array_index] if hasattr(v, "__len__") and not isinstance(v, str) else v, c.evaluate(f)
    if isinstance(v, bool):
        return v == (e > .999999)
    return isinstance(v, (int, float)) and abs(v - e) <= 1e-5 * max(1, abs(e))


@contextmanager
def quieto(sc, cuadros):
    r = sc.render
    if r.use_motion_blur or r.frame_map_old != r.frame_map_new:
        yield
        return
    capas = [(c, c.exclude) for c in _capas(bpy.context.view_layer.layer_collection)]
    camaras = {m.camera for m in sc.timeline_markers if m.camera} | {sc.camera}
    for c in bpy.context.view_layer.layer_collection.children:
        if not c.exclude and not any(se_ve(o, cuadros) for o in c.collection.all_objects):
            c.exclude = not any(o in camaras and se_ve(o, cuadros) for o in c.collection.all_objects)
    sc.frame_set(cuadros[0])
    fijas, sueltas = {}, []
    for x, ad in _animados():
        k = ad.action.name
        if k not in fijas:
            fijas[k] = all(all(c.evaluate(f) == v for f in cuadros[1:]) for c in ad.action.fcurves for v in [c.evaluate(cuadros[0])])
        if not fijas[k]:
            continue
        if isinstance(x, bpy.types.Object) and not se_ve(x, cuadros):
            sueltas.append((ad, ad.action, ad.action_slot, x))
        elif all(c.mute or _coincide(x, c, cuadros[0]) for c in ad.action.fcurves):
            sueltas.append((ad, ad.action, ad.action_slot, None))
    for ad, _, _, oculto in sueltas:
        ad.action = None
        if oculto:
            oculto.hide_render = True
    try:
        yield
    finally:
        for ad, accion, hueco, _ in sueltas:
            ad.action, ad.action_slot = accion, hueco
        for c, antes in capas:
            c.exclude = antes
