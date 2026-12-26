"""El render con `quieto` da los mismos píxeles y deja la escena como estaba: blender -b --factory-startup --python-exit-code 1 -P _shared/tools/test_render_quieto.py"""
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bpy
import numpy as np

import render_quieto as Q

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.world = bpy.data.worlds.new("mundo")
sc.world.use_nodes = True
sc.render.engine, sc.eevee.taa_render_samples = "BLENDER_EEVEE_NEXT", 2
sc.render.resolution_x, sc.render.resolution_y = 64, 64
grupo = bpy.data.node_groups.new("tinte", "ShaderNodeTree")
grupo.interface.new_socket("Color", in_out="OUTPUT", socket_type="NodeSocketColor")
rgb, sale = grupo.nodes.new("ShaderNodeRGB"), grupo.nodes.new("NodeGroupOutput")
grupo.links.new(rgb.outputs[0], sale.inputs[0])


def clave(x, campo, pares):
    for f, v in pares:
        setattr(x, campo, v)
        x.keyframe_insert(campo, frame=f)


clave(rgb.outputs[0], "default_value", ((1, (1, 0, 0, 1)), (6, (1, 0, 0, 1)), (12, (0, 0, 1, 1))))


def cubo(nombre, x, padre=None):
    col = bpy.data.collections.new(nombre)
    sc.collection.children.link(col)
    me = bpy.data.meshes.new(nombre)
    me.from_pydata([(a, b, c) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)], [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])
    m = bpy.data.materials.new(nombre)
    m.use_nodes = True
    g = m.node_tree.nodes.new("ShaderNodeGroup")
    g.node_tree = grupo
    p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    m.node_tree.links.new(g.outputs[0], p.inputs["Base Color"])
    me.materials.append(m)
    o = bpy.data.objects.new(nombre, me)
    col.objects.link(o)
    o.location.x, o.parent = x, padre
    return o


oculto = cubo("padre_oculto", 0)
clave(oculto, "location", ((1, (0, 0, 1)), (12, (0, 0, 1))))
clave(oculto, "hide_render", ((1, True),))
hijo = cubo("hijo", -2, oculto)
gira = cubo("gira", 2)
clave(gira, "rotation_euler", ((1, (0, 0, 0)), (12, (0, 0, 1))))
aparece = cubo("aparece", 0)
clave(aparece, "hide_render", ((1, True), (4, False), (9, True)))
arrastra = cubo("arrastra_oculto", 0)
clave(arrastra, "location", ((1, (0, -3, 0)), (6, (1, -3, 0)), (7, (3, -3, 0)), (12, (3, -3, 0))))
clave(arrastra, "hide_render", ((1, True),))
arrastrado = cubo("arrastrado", 0, arrastra)
nunca, siempre = cubo("nunca", 0), cubo("siempre", 0)
nunca.location.y = siempre.location.y = 3
clave(nunca, "hide_render", ((1, True),))
comun = nunca.animation_data.action
siempre.animation_data_create().action = comun
siempre.animation_data.action_slot = comun.slots.new("OBJECT", "siempre")
clave(siempre, "hide_render", ((1, False),))
assert len(comun.slots) == 2, "la prueba necesita una acción con dos ranuras"
for i, f, z in ((1, 1, 14), (2, 7, 9)):
    cam = bpy.data.objects.new(f"CAM_{i}", bpy.data.cameras.new(f"cam{i}"))
    sc.collection.objects.link(cam)
    cam.location.z = z
    clave(cam.data, "lens", ((f, 40), (f + 5, 45)))
    sc.timeline_markers.new(f"{i:02d}", frame=f).camera = cam
sol = bpy.data.objects.new("sol", bpy.data.lights.new("sol", "SUN"))
sc.collection.objects.link(sol)
clave(sol.data, "energy", ((1, 3), (12, 3)))


def estado():
    return [(x.name, ad.action.name, ad.action_slot.identifier) for x, ad in Q._animados()], [c.exclude for c in Q._capas(bpy.context.view_layer.layer_collection)]


def lee(p):
    im = bpy.data.images.load(str(p))
    a = np.array(im.pixels[:])
    bpy.data.images.remove(im)
    return a


assert Q.tomas(sc, [1, 2, 6, 7, 12]) == [[1, 2, 6], [7, 12]]
antes, todos = estado(), list(range(1, 13))
with tempfile.TemporaryDirectory() as tmp:
    for f in todos:
        sc.frame_set(f)
        sc.render.filepath = f"{tmp}/normal{f}.png"
        bpy.ops.render.render(write_still=True)
    sueltas = []
    for cuadros in Q.tomas(sc, todos):
        with Q.quieto(sc, cuadros):
            sueltas.append(len(antes[0]) - len(estado()[0]))
            for f in cuadros:
                sc.frame_set(f)
                sc.render.filepath = f"{tmp}/quieto{f}.png"
                bpy.ops.render.render(write_still=True)
        assert estado()[0] == antes[0] and estado()[1] == antes[1], "no quedó como estaba"
    distintos = [f for f in todos if not np.array_equal(lee(f"{tmp}/normal{f}.png"), lee(f"{tmp}/quieto{f}.png"))]
    assert not distintos, f"cambian los cuadros {distintos}"
    assert len({lee(f"{tmp}/normal{f}.png").tobytes() for f in todos}) == 12, "la prueba necesita que todos los cuadros sean distintos"
assert min(sueltas) > 0, f"no soltó la animación quieta: {sueltas}"
print("bien")
