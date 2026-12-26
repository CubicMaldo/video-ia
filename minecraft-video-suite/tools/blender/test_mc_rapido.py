"""mc_rapido da lo mismo que las funciones que sustituye: blender -b --factory-startup --python-exit-code 1 -P tools/blender/test_mc_rapido.py"""
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bpy
import numpy as np

import mc_rapido as R

lee, guarda = R._originales
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.world = bpy.data.worlds.new("mundo")
sc.world.use_nodes = sc.use_nodes = True

azar = np.random.default_rng(1).random((5, 7, 4)).astype(np.float32)
with tempfile.TemporaryDirectory() as tmp:
    a, b = guarda("vieja", azar), R.save_img("nueva", azar)
    assert np.array_equal(np.array(a.pixels[:]), np.array(b.pixels[:])) and tuple(a.size) == tuple(b.size) and a.packed_file.data == b.packed_file.data
    a.filepath_raw, a.file_format = str(Path(tmp, "a.png")), "PNG"
    a.save()
    x, y = lee(a.filepath_raw), R.pixels(a.filepath_raw)
    assert x.dtype == y.dtype and np.array_equal(x, y)
    y[:] = 0
    assert np.array_equal(x, R.pixels(a.filepath_raw)), "quien recibe los píxeles no puede cambiar los de los demás"


def objeto(nombre, claves, interp="CONSTANT"):
    me = bpy.data.meshes.new(nombre)
    me.from_pydata([(0, 0, 0), (1, 0, 0), (1, 1, 0)], [], [(0, 1, 2)])
    o = bpy.data.objects.new(nombre, me)
    sc.collection.objects.link(o)
    for f, v in claves:
        o.hide_render = v
        o.keyframe_insert("hide_render", frame=f)
    if claves:
        for k in o.animation_data.action.fcurves[0].keyframe_points:
            k.interpolation = interp
    return o


R.E.SHOTS.clear()
R.E.SHOTS.update({1: (1, 10), 2: (11, 20), 3: (21, 30)})
casos = [objeto("siempre", ()), objeto("plano1", ((0, True), (1, False), (11, True))), objeto("un_cuadro", ((0, True), (15, False), (16, True))), objeto("entre_claves", ((0, True), (20.5, False), (21.5, True))),
         objeto("nunca", ((1, True),)), objeto("curva", ((1, True), (30, False)), "BEZIER"), objeto("antes", ((40, False), (41, True)))]
visible = lambda o, a, b: any(c.evaluate(f) < .5 for c in o.animation_data.action.fcurves for f in range(a, b + 1)) if o.animation_data else not o.hide_render
for o in casos:
    for a, b in R.E.SHOTS.values():
        assert R.puede_verse(o, a, b) or not visible(o, a, b), f"{o.name} se ve entre {a} y {b} y se descartaba"
assert R.prints(sc) == R._prints(sc)
print("bien")
