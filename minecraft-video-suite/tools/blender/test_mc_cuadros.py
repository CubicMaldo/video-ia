"""Cada cambio que se ve altera la huella de los cuadros donde se ve, y solo de esos: blender -b --factory-startup --python-exit-code 1 -P tools/blender/test_mc_cuadros.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bpy

import mc_cuadros as C

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.world = bpy.data.worlds.new("mundo")
sc.world.use_nodes = sc.use_nodes = True
PLANOS = {"1": [1, 20, 1, "p1"], "2": [21, 40, 21, "p2"]}


def nuevo(nombre, dato, padre=None):
    o = bpy.data.objects.new(nombre, dato)
    sc.collection.objects.link(o)
    o.parent = padre
    return o


def clave(x, campo, pares, interp="LINEAR", dueño=None):
    for f, v in pares:
        setattr(x, campo, v)
        x.keyframe_insert(campo, frame=f)
    o = dueño or x.id_data
    for c in C.curvas(o):
        if c.data_path.endswith(campo):
            for k in c.keyframe_points:
                k.interpolation = interp


im = bpy.data.images.new("textura", 4, 4)
grupo = bpy.data.node_groups.new("grupo", "ShaderNodeTree")
suma = grupo.nodes.new("ShaderNodeMath")
mat = bpy.data.materials.new("material")
mat.use_nodes = True
tex, usa = mat.node_tree.nodes.new("ShaderNodeTexImage"), mat.node_tree.nodes.new("ShaderNodeGroup")
tex.image, usa.node_tree = im, grupo
principled = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
mat.node_tree.links.new(tex.outputs[0], principled.inputs["Base Color"])
me = bpy.data.meshes.new("malla")
me.from_pydata([(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)], [], [(0, 1, 2, 3)])
me.uv_layers.new(name="uv")
me.color_attributes.new("color", "FLOAT_COLOR", "POINT")
me.materials.append(mat)
padre = nuevo("padre", None)
o = nuevo("objeto", me, padre)
peso = o.vertex_groups.new(name="hueso")
peso.add([0, 1], .5, "REPLACE")
forma = o.shape_key_add(name="base"), o.shape_key_add(name="forma")
luz = nuevo("luz", bpy.data.lights.new("luz", "POINT"))
oculto = nuevo("oculto", bpy.data.meshes.new("otra"))
clave(o, "hide_render", ((1, False), (11, True)), "CONSTANT")
clave(oculto, "hide_render", ((1, True),), "CONSTANT")
clave(padre, "location", ((1, (0, 0, 0)), (10, (1, 0, 0))))
for i, f in ((1, 1), (2, 21)):
    cam = nuevo(f"CAM_{i}", bpy.data.cameras.new(f"cam{i}"))
    clave(cam, "location", ((f, (0, 0, 5)), (f + 9, (0, 0, 6))))
    clave(cam.data, "lens", ((f, 50), (f + 5, 60)), dueño=cam.data)
    sc.timeline_markers.new(f"{i:02d}", frame=f).camera = cam
cam1 = bpy.data.objects["CAM_1"]


def mira():
    return [h for v in C.huellas(sc, PLANOS).values() for h in v]


base = mira()
assert base == mira(), "la huella no es estable"
assert len(set(base[10:20])) == 1 and len(set(base[30:])) == 1 and len(set(base[:11])) == 11, "cuadros quietos con huellas distintas, o cuadros distintos con la misma"


def cambia(que, hace, deshace, donde):
    global base
    hace()
    ahora = mira()
    cambio = {i + 1 for i, (x, y) in enumerate(zip(base, ahora)) if x != y}
    assert cambio == set(donde), f"{que}: cambiaron {sorted(cambio)} y se esperaba {sorted(donde)}"
    deshace()
    assert mira() == base, f"{que}: al deshacerlo no vuelve la huella"


def pone(x, campo, v):
    """Cambia x.campo y devuelve cómo hacerlo y deshacerlo."""
    antes = getattr(x, campo)
    antes = tuple(antes) if hasattr(antes, "__len__") and not isinstance(antes, str) else antes
    return lambda: setattr(x, campo, v), lambda: setattr(x, campo, antes)


VISTO, TODO, NADA = range(1, 11), range(1, 41), ()
key = next(c for c in C.curvas(padre) if c.array_index == 0).keyframe_points[1]
lente = next(c for c in C.curvas(cam1.data) if c.data_path == "lens").keyframe_points[1]
for que, (hace, deshace), donde in (
    ("un vértice", pone(me.vertices[0], "co", (0, 0, .001)), VISTO),
    ("una coordenada de textura", pone(me.uv_layers[0].data[0], "uv", (.1, .2)), VISTO),
    ("un color de vértice", pone(me.color_attributes[0].data[0], "color", (.5, 0, 0, 1)), VISTO),
    ("un peso de hueso", (lambda: peso.add([0], .6, "REPLACE"), lambda: peso.add([0], .5, "REPLACE")), VISTO),
    ("una forma", pone(forma[1], "value", .5), VISTO),
    ("un vértice de una forma", pone(forma[1].data[0], "co", (0, 0, 1)), VISTO),
    ("un píxel", pone(im, "pixels", [1.] * 64), VISTO),
    ("la rugosidad", pone(principled.inputs["Roughness"], "default_value", .9), VISTO),
    ("el filtro de la textura", pone(tex, "interpolation", "Closest"), VISTO),
    ("un nodo dentro de un grupo", pone(suma, "operation", "MULTIPLY"), VISTO),
    ("un enlace", (lambda: mat.node_tree.links.new(tex.outputs[1], principled.inputs["Alpha"]), lambda: mat.node_tree.links.remove(principled.inputs["Alpha"].links[0])), VISTO),
    ("un modificador", (lambda: o.modifiers.new("grosor", "SOLIDIFY"), lambda: o.modifiers.clear()), VISTO),
    ("la escala del padre", pone(padre, "scale", (2, 1, 1)), VISTO),
    ("la sombra del objeto", pone(o, "visible_shadow", False), VISTO),
    ("la luz", pone(luz.data, "energy", 99), TODO),
    ("el mundo", pone(sc.world.node_tree.nodes[0].inputs[0], "default_value", (1, 0, 0, 1)) if sc.world.node_tree.nodes[0].inputs else pone(sc.world, "color", (1, 0, 0)), TODO),
    ("un ajuste de EEVEE", pone(sc.eevee, "use_shadows", not sc.eevee.use_shadows), TODO),
    ("el color de la vista", pone(sc.view_settings, "exposure", 1.), TODO),
    ("el final de un movimiento", pone(key, "co", (10, 2)), range(2, 11)),
    ("el zoom", pone(lente, "co", (6, 70)), range(2, 21)),
    ("la apertura de una cámara", pone(cam1.data.dof, "aperture_fstop", 9.), range(1, 21)),
    ("un objeto que no se ve", pone(oculto, "location", (1, 2, 3)), NADA),
):
    cambia(que, hace, deshace, donde)

d = luz.data.driver_add("energy")
d.driver.expression = "frame"
assert mira() == [f"p{1 + (f > 20)}:{f}" for f in range(1, 41)], "con un driver hay que volver a la huella del plano"
print("bien")
