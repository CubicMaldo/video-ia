"""Foto y banner de CubicTron con su skin (brazos delgados). Uso: blender -b --factory-startup -P build.py -- avatar|banner [escala %]"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent.as_posix() + "/"
sys.path.insert(0, HERE + "../../tools/blender")
from mc_lib import *
import mc_sets

args = sys.argv[sys.argv.index("--") + 1:]
WHAT, PCT = args[0], int(args[1]) if len(args) > 1 else 100
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
col = sc.collection

LIMBS = {
    "head": ((0, 0, 24), (-4, -4, 24), (8, 8, 8), (0, 0), (32, 0), .5),
    "body": ((0, 0, 12), (-4, -2, 12), (8, 4, 12), (16, 16), (16, 32), .25),
    "ar": ((-5, 0, 22), (-7, -2, 12), (3, 4, 12), (40, 16), (40, 32), .25),
    "al": ((5, 0, 22), (4, -2, 12), (3, 4, 12), (32, 48), (48, 48), .25),
    "lr": ((-2, 0, 12), (-4, -2, 0), (4, 4, 12), (0, 16), (0, 32), .25),
    "ll": ((2, 0, 12), (0, -2, 0), (4, 4, 12), (16, 48), (0, 48), .25),
}


def hero(loc, rz, **pose):
    mat = material("skin", save_img("skin", pixels(HERE + "skin-cubictron.png")), alpha=True)
    root = bpy.data.objects.new("CubicTron", None)
    root.location, root.rotation_euler.z = loc, math.radians(rz)
    col.objects.link(root)
    for n, (piv, lo, size, uv, uv2, grow) in LIMBS.items():
        P0 = Vector(piv)
        for layer, (t, g) in enumerate(((uv, 0), (uv2, grow))):
            a = tuple(Vector(lo) - P0)
            me = java_box(f"{n}{layer}", [(a, size, t)], Matrix(), 64, 64, 1 / 16)
            c = (Vector(a) + Vector(size) / 2) / 16
            for v in me.vertices:
                v.co = c + Vector((v.co - c)[i] * (1 + 2 * g / size[i]) for i in range(3))
            me.materials.append(mat)
            o = bpy.data.objects.new(me.name, me)
            o.parent, o.location = root, P0 / 16
            o.rotation_euler = [math.radians(d) for d in pose.get(n, (0, 0, 0))]
            col.objects.link(o)


def letters(text, x, y, z, k):
    """Nombre en minibloques: cara crema y canto verde azulado, los colores de la skin."""
    glyph = {"C": "01110 11011 11000 11000 11000 11011 01110", "U": "11011 11011 11011 11011 11011 11011 01110",
             "B": "11110 11011 11011 11110 11011 11011 11110", "I": "11 11 11 11 11 11 11",
             "T": "111111 111111 001100 001100 001100 001100 001100", "R": "11110 11011 11011 11110 11011 11011 11011",
             "O": "01110 11011 11011 11011 11011 11011 01110", "N": "110011 111011 111111 110111 110011 110011 110011"}
    b, cx, on_cells = Build("nombre"), 0, set()
    for ch in text:
        rows = glyph[ch].split()
        for r, row in enumerate(rows):
            for c, on in enumerate(row):
                if on == "1":
                    on_cells.add((cx + c, 7 - r))
        cx += len(rows[0]) + 1
    rim = {(i, j) for i in range(-1, cx) for j in range(9)}
    for cells, y0, y1, t in ((rim, y, y + 3 * k, "#013B3E"), (on_cells, y - k, y, "#FFF3D6")):
        for i, j in cells:
            b.box((x + i * k, y0, z + j * k), (x + (i + 1) * k, y1, z + (j + 1) * k), t)
    b.done(col)


world(sc)
r = sc.render
if WHAT == "avatar":
    hero((0, 0, 0), 24, head=(0, 0, -6), ar=(0, 0, 0), al=(0, 0, 0))
    b = Build("fondo")
    b.box((-9, 6, -5), (9, 6.1, 9), "#2F9BE0")
    b.done(col).visible_shadow = False
    c = cam(1, 1, (0, -7, 1.70), (0, 0, 1.63), 225)
    r.resolution_x = r.resolution_y = 1024
else:
    mc_sets.meadow(col)
    hero((-1.72, 0, 0), 16, head=(0, 0, -4), ar=(-8, 142, 0), al=(10, -8, 0), lr=(-10, 0, 0), ll=(10, 0, 0))
    b = Build("repisa")
    b.fill(0, 7, 0, 1, 0, 0, "grass")
    b.done(col, loc=(-1.12, 0, 0))
    letters("CUBICTRON", -.98, .3, 1, .069)
    c = cam(1, 1, (0, -14, 1.75), (0, 0, 1.42), 50)
    r.resolution_x, r.resolution_y = 2560, 1440
sc.camera = c
r.engine = "BLENDER_EEVEE_NEXT"
r.resolution_percentage = PCT
sc.eevee.taa_render_samples, sc.eevee.use_raytracing, sc.eevee.use_shadows = 64, True, True
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = "AgX - Medium High Contrast"
r.image_settings.file_format = "PNG"
r.filepath = HERE + WHAT + ".png"
bpy.ops.render.render(write_still=True)
