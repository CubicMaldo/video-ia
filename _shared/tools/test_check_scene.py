"""Prueba de las comprobaciones de cámara: blender -b --factory-startup --python-exit-code 1 -P _shared/tools/test_check_scene.py"""
import io
import math
import os
import sys
from contextlib import redirect_stdout, suppress
from pathlib import Path

import bpy
sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_scene as C

CARAS = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
sc = bpy.context.scene
for o in list(sc.objects):
    bpy.data.objects.remove(o)


def caja(nombre, a, b, caras=CARAS, padre=None):
    x, y, z, X, Y, Z = *a, *b
    me = bpy.data.meshes.new(nombre)
    me.from_pydata([(x, y, z), (X, y, z), (X, Y, z), (x, Y, z), (x, y, Z), (X, y, Z), (X, Y, Z), (x, Y, Z)], [], caras)
    o = bpy.data.objects.new(nombre, me)
    sc.collection.objects.link(o)
    o.parent = padre
    return o


def ve(o, *claves):
    for f, si in claves:
        o.hide_render = not si
        o.keyframe_insert("hide_render", frame=f)


caja("terreno", (-3, 0, -1), (3, 1, 2))
caja("pegada", (-2, -.5, 0), (-1, 0, 1), [c for c in CARAS if c != (1, 2, 6, 5)])
caja("buena", (0, -.5, 0), (.5, -.01, 1))
for i in range(C.MONTON):
    ve(caja(f"chispa.{i:03d}", (1 + i / 20, -1, 1.5), (1.02 + i / 20, -.98, 1.52)), (1, False), (37, True))
quien = bpy.data.objects.new("quien", None)
sc.collection.objects.link(quien)
for i in range(4):
    p = caja(f"pierna{i}", (1.2, -.4 + .15 * i, .2), (1.4, -.3 + .15 * i, .8), padre=quien)
    for f, g in ((1, 0), (9, 0), (13, .8)):
        p.rotation_euler.z = g
        p.keyframe_insert("rotation_euler", frame=f)
cam = bpy.data.objects.new("CAM", bpy.data.cameras.new("CAM"))
sc.collection.objects.link(cam)
cam.location, cam.rotation_euler = (1.5, -6, 1.2), (1.5, 0, .15)
sc.camera, sc.frame_start, sc.frame_end = cam, 1, 40
avisos = C.revisa(sc, "01", cam, 1, 40)
print("\n".join(avisos))
for t in ("pegada y terreno están en el mismo plano", "a pegada le falta una cara", "quien (", "12 piezas aparecen desde el cuadro 37", "arranque en falso"):
    assert any(t in a for a in avisos), t
assert not any("buena" in a for a in avisos)
for nombre, *claves in (("largo", (1, 178), (13, -80)), ("corto", (1, 178), (13, 280)), ("salto", (1, 178), (2, -178), (12, -80)), ("lento", (1, 0), (40, 200))):
    r = bpy.data.objects.new(nombre, None)
    sc.collection.objects.link(r)
    caja(f"cuerpo_{nombre}", (0, 0, 0), (1, 1, 1), padre=r)
    for f, g in claves:
        r.rotation_euler.z = math.radians(g)
        r.keyframe_insert("rotation_euler", frame=f)
assert set(giros := C.vueltas(sc, 1, 40)) == {"largo"} and giros["largo"][:2] == (1, 13), f"giro por el lado largo: {giros}"
bpy.data.objects["largo"]["gira_ok"] = "prueba"
assert not C.vueltas(sc, 1, 40), "giro con excepción"
for nombre in ("largo", "corto", "salto", "lento"):
    bpy.data.objects.remove(bpy.data.objects[f"cuerpo_{nombre}"])
    bpy.data.objects.remove(bpy.data.objects[nombre])


def patinador(nombre, *huesos):
    """Personaje de cuatro cajas que se desliza dos bloques sin mover las patas."""
    raiz = bpy.data.objects.new(nombre, None)
    arm = bpy.data.objects.new(f"{nombre}.rig", bpy.data.armatures.new(nombre))
    for o in (raiz, arm):
        sc.collection.objects.link(o)
    arm.parent = raiz
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="EDIT")
    for i, h in enumerate(huesos):
        b = arm.data.edit_bones.new(h)
        b.head, b.tail = (i * .2, -2, .4), (i * .2, -2, 0)
    bpy.ops.object.mode_set(mode="OBJECT")
    for i in range(4):
        caja(f"{nombre}.pata{i}", (i * .2, -2, 0), (i * .2 + .1, -1.9, .4), padre=raiz)
    for f, x in ((1, 0), (40, 2)):
        raiz.location.x = x
        raiz.keyframe_insert("location", frame=f)


patinador("jugador", "Leg:Left:Lower", "Leg:Right:Lower")
patinador("cerdo", "Leg:FL", "Leg:FR", "Leg:BL", "Leg:BR")
bpy.context.view_layer.update()
assert set(C.cuerpos(sc, 1, 40)[1]) == {"jugador"}, "resbala el jugador; un animal sin sus huesos no se mide ni detiene la revisión"


def nubes(nombre, f0, dura, talla=.3, sube=.02, paso=0):
    for i in range(6):
        o = caja(f"{nombre}{i}", (-.5, -.5, 0), (.5, .5, 0), [(0, 1, 2, 3)])
        o.scale = (talla,) * 3
        o.constraints.new("COPY_ROTATION")
        for f, z in ((f0, 0), (f0 + dura, sube * dura)):
            o.location = i, 0, z
            o.keyframe_insert("location", frame=f)
        ve(o, (1, False), (f0, True), (f0 + dura + i * paso, False))


nubes("de_golpe", 3, 10)
nubes("a_su_tiempo", 3, 15, paso=2)
nubes("mota", 3, 14, talla=.04)
nubes("cae", 3, 16, sube=-.02)
bpy.context.view_layer.update()
assert C.cortadas(1, 40) == {12: 6}, f"partículas que desaparecen a la vez: {C.cortadas(1, 40)}"
nubes("sigue", 13, 5, talla=.2)
for o in [o for o in sc.objects if o.name.startswith("sigue")]:
    o.location.z = .18
    for c in C.curves(o):
        if c.data_path == "location" and c.array_index == 2:
            for k in c.keyframe_points:
                k.co.y += .18
bpy.context.view_layer.update()
assert 12 not in C.cortadas(1, 40), "otra más pequeña sigue en su sitio"
for o in [o for o in sc.objects if o.constraints]:
    bpy.data.objects.remove(o)


def salida():
    texto = io.StringIO()
    with redirect_stdout(texto), suppress(SystemExit):
        C.main()
    return texto.getvalue()


charco = caja("C03.PRADERA.ichor.001", (1, -3, .5), (2, -2, .5), CARAS[1:2])
charco.data.materials.append(bpy.data.materials.new("ichor"))
assert C.ichor_mudo(sc, cam, 1, 40), "ichor a la vista que no suelta nada"
charco.location.y = 6
assert C.ichor_mudo(sc, cam, 1, 40) is None, "ichor detrás de una pared"
charco.location.y = 0
alma = caja("C03.ichor_soul", (1.4, -2.5, .6), (1.5, -2.5, .7))
assert C.ichor_mudo(sc, cam, 1, 40) is None, "ichor que suelta almas"
for o in (charco, alma):
    bpy.data.objects.remove(o)
haz = caja("haz_01", (1, 3, 1), (1.4, 3, 1.4), CARAS[2:3])
haz.data.clear_geometry()
haz.data.from_pydata([(1, 3, 1), (1.4, 3, 1), (1.4, 3, 5), (1, 3, 5)], [], [(0, 1, 2, 3)])
assert not C.rayos_sueltos(sc, cam, 1, 40), "la punta del rayo queda fuera de cuadro"
for f, zoom in ((1, 50), (21, 12), (40, 50)):
    cam.data.lens = zoom
    cam.data.keyframe_insert("lens", frame=f)
assert 1 < C.rayos_sueltos(sc, cam, 1, 40).get("haz_01", 0) < 21, "el zoom descubre la punta a mitad de la toma"
os.environ["REVISA"] = "0"
sc.timeline_markers.new("prueba", frame=1).camera = cam
assert "rayos de luz se cortan a la vista" in salida(), "el aviso sale también con REVISA=0, que es como se construye la escena final"
sc.timeline_markers.clear()
del os.environ["REVISA"]
for v in haz.data.vertices[2:]:
    v.co.z = 200
assert not C.rayos_sueltos(sc, cam, 1, 40), "rayo largo con el mismo zoom"
bpy.data.objects.remove(haz)
cam.data.animation_data_clear()
os.environ["REVISA"] = "0"
sc.timeline_markers.new("01", frame=1).camera = cam
cam.keyframe_insert("location", frame=1)
for f, zoom in ((1, 50), (20, 80)):
    cam.data.lens = zoom
    cam.data.keyframe_insert("lens", frame=f)
assert cam.animation_data.action == cam.data.animation_data.action, "la prueba necesita que el zoom comparta acción con su cámara"
assert "la cámara se detiene en el cuadro 20" in salida(), "zoom que se para antes del corte"
cam.data.lens = 90
cam.data.keyframe_insert("lens", frame=41)
assert "CAM se mueve a saltos" not in (t := salida()) and "se detiene" not in t, "zoom que llega al corte"
C.curves(cam.data)[0].modifiers.new("STEPPED")
assert "CAM se mueve a saltos" in salida(), "zoom a saltos"
agua = caja("agua.001", (0, 0, 3), (1, 1, 3.1))
m = bpy.data.materials.new("agua")
m.use_nodes = True
next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs["Alpha"].default_value = .5
agua.data.materials.append(m)
assert "agua.001 deja pasar la luz y da sombra" in salida(), "translúcido que da sombra"
agua.visible_shadow = False
assert "da sombra" not in salida(), "translúcido sin sombra"
agua.visible_shadow, m.use_transparent_shadow = True, False
C.sombras.alfa.cache_clear()
assert "da sombra" not in salida(), "translúcido con sombra opaca"
m.use_transparent_shadow, agua["sombra_ok"] = True, "prueba"
C.sombras.alfa.cache_clear()
assert "da sombra" not in salida(), "translúcido con excepción"
img = bpy.data.images.new("tabla", 16, 16)
m = bpy.data.materials.new("tabla")
m.use_nodes = True
nodo = m.node_tree.nodes.new("ShaderNodeTexImage")
nodo.image, nodo.interpolation = img, "Closest"
tabla = caja("tabla", (10, 0, 0), (13, 1, 1), caras=[CARAS[2]])
tabla.data.materials.append(m)
uv = tabla.data.uv_layers.new()
for i, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))):
    uv.data[i].uv = c
bpy.context.view_layer.update()
assert "textura estirada en 1 objetos (tabla 3.0x)" in salida(), "tabla de 3 bloques con una sola textura"
for i, c in enumerate(((0, 0), (3, 0), (3, 1), (0, 1))):
    uv.data[i].uv = c
assert "textura estirada" not in salida(), "tabla con la textura repetida"
print("bien")
