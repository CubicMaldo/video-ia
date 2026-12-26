"""blender -b --factory-startup --python-exit-code 1 -P _shared/tools/test_sombras.py"""
import sys
import tempfile
from pathlib import Path

import bpy
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sombras

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE_NEXT"
sc.render.resolution_x = sc.render.resolution_y = 128
sc.eevee.taa_render_samples = 32
sc.view_settings.view_transform = "Standard"

hoja = bpy.data.images.new("hoja", 4, 4, alpha=True)
lleno = np.array([[1, 0, 1, 1], [0, 1, 1, 0], [1, 1, 0, 1], [1, 0, 1, 1]], bool)
px = np.ones((4, 4, 4), np.float32)
px[..., 3] = lleno
hoja.pixels.foreach_set(px.ravel())


def material(nombre, alfa):
    m = bpy.data.materials.new(nombre)
    m.use_nodes = True
    p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    if alfa is hoja:
        t = m.node_tree.nodes.new("ShaderNodeTexImage")
        t.image, t.interpolation = hoja, "Closest"
        m.node_tree.links.new(t.outputs["Alpha"], p.inputs["Alpha"])
    else:
        p.inputs["Alpha"].default_value = alfa
    return m


def plano(nombre, lado, z, x=0, alfa=1):
    bpy.ops.mesh.primitive_plane_add(size=lado, location=(x, 0, z))
    o = bpy.context.object
    o.name = nombre
    o.data.materials.append(material(nombre, alfa))
    return o


plano("suelo", 10, 0)
planta, vidrio = plano("planta", 2, 1, -1.2, hoja), plano("vidrio", 1.5, 1, 1.2, .5)
bpy.ops.mesh.primitive_cube_add(size=1.4, location=(0, 2.4, 1))
casco = bpy.context.object
casco.data.materials.append(planta.data.materials[0])
bisel = casco.modifiers.new("bisel", "BEVEL")
bisel.width, bisel.segments = .12, 2
bpy.ops.object.light_add(type="SUN", rotation=(.5, .3, 0))
bpy.context.object.data.energy = 3
bpy.ops.object.camera_add(location=(0, 0, 9))
sc.camera = bpy.context.object


def imagen(ruta):
    im = bpy.data.images.load(str(ruta))
    a = np.empty(len(im.pixels), np.float32)
    im.pixels.foreach_get(a)
    return a.reshape(128, 128, 4)[..., :3] * 255


assert {o.name: sombras.alfa(o.data.materials[0]) for o in (planta, vidrio)} == {"planta": (hoja, 1), "vidrio": False}
cubre = np.zeros((4, 4), int)
for x0, y0, x1, y1 in sombras.rectangulos(lleno).astype(int):
    cubre[y0:y1, x0:x1] += 1
assert (cubre == lleno).all(), "los rectángulos cubren lo lleno, una vez y nada más"

accion = bpy.data.actions.new("compartida")
for o, oculto in ((planta, True), (vidrio, False)):
    ad = o.animation_data_create()
    ad.action, ad.action_slot = accion, accion.slots.new("OBJECT", o.name)
    o.hide_render = oculto
    o.keyframe_insert("hide_render", frame=1)
assert not sombras.sale(planta, [1]) and sombras.sale(vidrio, [1]), "cada objeto lee su ranura de una acción compartida"
planta.animation_data_clear()
vidrio.animation_data_clear()
planta.hide_render = False

with tempfile.TemporaryDirectory() as tmp:
    d = Path(tmp)
    sc.render.image_settings.file_format, sc.render.filepath = "PNG", str(d / "normal.png")
    bpy.ops.render.render(write_still=True)
    planta.visible_shadow = casco.visible_shadow = False
    sc.render.filepath = str(d / "sin.png")
    bpy.ops.render.render(write_still=True)
    planta.visible_shadow = casco.visible_shadow = True
    (d / "f_0002.png").touch()
    sombras.dibuja([1, 2], f"{d}/f_%04d.png")
    assert not planta.visible_shadow and not casco.visible_shadow and vidrio.visible_shadow, "solo la planta y el casco dejan de dar su sombra; el vidrio sigue igual"
    assert not (d / "f_0002.png").stat().st_size, "un cuadro que ya apartó otro Blender no se toca"
    normal, fija, sin = (imagen(d / n) for n in ("normal.png", "f_0001.png", "sin.png"))
    assert np.abs(normal - sin).mean() > 1, "la prueba no vale: la sombra de la planta no se nota"
    dif = np.abs(normal - fija)
    print(f"diferencia media {dif.mean():.4f}, máxima {dif.max():.0f} de 255")
    assert dif.mean() < .01 and dif.max() < 8, "la sombra fija no es igual a la normal"
    sombras.fija = lambda _: ([], [])
    sombras.dibuja([1], f"{d}/a%04d.jpg")
    assert (d / "a0001.jpg").read_bytes()[:2] == b"\xff\xd8", "con .jpg sale JPEG"
print("bien")
