"""Prueba de mc_faces: dos Steve con caras distintas en el mismo cuadro, y un tercero sin face() que no cambia.

    blender -b --factory-startup --python-exit-code 1 -P tools/blender/test_faces.py -P ../_shared/tools/check_scene.py -- <salida.blend>
Deja junto al .blend los cuadros caras_*.png.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from mc_episode import *
from mc_faces import EYES, face
import mc_sets

begin({1: (1, 48, 24)}, lugares=[(mc_sets.meadow, "pradera", (1, 48))])
a, b, libre, calvo, alex = (ch(1, "player", v, (x, 0, 0)) for x, v in ((-2.8, None), (-1.4, None), (0, None), (1.4, "bald"), (2.8, "alex")))
base = libre.meshes[0].material_slots[0].material
face(a, 12, "enojado")
face(a, 24, "sorpresa")
face(b, 12, "triste")
face(b, 24, "feliz")
face(calvo, 12, "golpe")
face(calvo, 24, "mirar_izq")
face(alex, 12, "mirar_der")
face(alex, 24, "parpadeo")
camera(1, [(1, (0, -9.4, 1.7), (0, 0, 1.4), 50), (48, (0, -9, 1.7), (0, 0, 1.4), 50)], "LINEAR")
finish(__file__)

mats = lambda c: {s.material for o in c.meshes for s in o.material_slots}
assert mats(libre) == {base} and not base.node_tree.animation_data, "la skin compartida cambió"
assert len(mats(a) | mats(b) | {base}) == 3, "los Steve comparten material"
assert all(o.data == p.data for o, p in zip(a.meshes, libre.meshes)), "la geometría cambió"
seen = lambda c, f: list(EYES)[round(c.face_slide.id_data.animation_data.action.fcurves[0].evaluate(f) * len(EYES))]
assert [seen(a, f) for f in (1, 11.9, 12, 23.9, 24, 48)] == ["neutral", "neutral", "enojado", "enojado", "sorpresa", "sorpresa"], "no cambia en seco"
assert (seen(a, 24), seen(b, 24)) == ("sorpresa", "feliz")
assert all(n.interpolation == "Closest" for c in (a, b, calvo, alex) for m in mats(c) for n in m.node_tree.nodes if n.type == "TEX_IMAGE")
assert not [i.name for i in bpy.data.images if i.source == "FILE" and not i.packed_file], "imágenes sin empacar"
try:
    face(ch(1, "pig"), 1, "feliz")
    raise SystemExit("face() aceptó un cerdo")
except ValueError:
    pass

bpy.ops.wm.open_mainfile(filepath=bpy.data.filepath)
sc = bpy.context.scene
sc.render.resolution_x, sc.render.resolution_y, sc.eevee.taa_render_samples = 1600, 700, 16
for f in (11, 12, 24):
    sc.frame_set(f)
    sc.render.filepath = str(Path(bpy.data.filepath).with_name(f"caras_{f:02d}.png"))
    bpy.ops.render.render(write_still=True)
print("I| caras: todo correcto")
