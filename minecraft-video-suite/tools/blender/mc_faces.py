"""Expresiones 2D del Simple Rig: solo píxeles de la skin, sin geometría.

    from mc_faces import face
    p = ch(4, "player")
    face(p, 128, "neutral"); face(p, 137, "golpe")

El cambio es en seco y dura hasta la siguiente llamada; antes de la primera, la cara es neutral.
Vive fuera de mc_lib.py porque su código entra en la huella de todos los planos (mc_episode.prints).
Prueba: tools/blender/test_faces.py.
Hoja de revisión, sin Blender: python tools/blender/mc_faces.py <salida.png>
"""
import hashlib
import sys
from pathlib import Path

import numpy as np

EYES = {
    "neutral": {},
    "parpadeo": {4: ".ll..ll."},
    "mirar_izq": {4: ".pw..pw."},
    "mirar_der": {4: ".wp..wp."},
    "sorpresa": {3: ".ww..ww.", 4: ".wp..pw."},
    "enojado": {2: ".b....b.", 3: "..b..b.."},
    "triste": {2: "..b..b..", 3: ".b....b."},
    "feliz": {3: ".l....l.", 4: "lslsslsl"},
    "golpe": {3: ".l....l.", 4: "sslsslss", 5: ".l....l."},
    "aburrido": {3: ".ll..ll."},
    "asombro": {2: ".bb..bb.", 3: ".ww..ww.", 4: ".wp..pw."},
    "un_ojo": {4: ".wp..ll."},
}


def draw(a, expr):
    """Copia de la skin (64x64x4, 0..1, fila 0 arriba) con la cara `expr`: solo ojos y cejas, la boca no cambia. Toma los colores de la propia skin."""
    a = a.copy()
    face = a[8:16, 8:16]
    skin, white, pupil, hair = (face[y, x].copy() for y, x in ((5, 1), (4, 1), (4, 2), (6, 2)))
    if np.abs(hair - skin).max() < .1:
        hair = a[8, 8] * (.5, .5, .5, 1)
    ink = {"s": skin, "w": white, "p": pupil, "b": hair * .65 + skin * .35, "l": skin * (.55, .5, .5, 1)}
    for y, row in EYES[expr].items():
        for x, c in enumerate(row):
            if c != ".":
                face[y, x] = ink[c]
    return a


def face(ch, f, expr):
    """Pone la cara `expr` (ver EYES) en `ch`, un Char "player", desde el cuadro f."""
    if ch.kind != "player":
        raise ValueError(f"{ch.name}: las caras son solo para jugadores, no para {ch.kind}")
    x = list(EYES).index(expr) / len(EYES)
    if not hasattr(ch, "face_slide"):
        ch.face_slide = _own_material(ch)
        _key(ch.face_slide, 0, 0)
    _key(ch.face_slide, f, x)


def _key(slide, f, x):
    loc = slide.inputs["Location"]
    loc.default_value[0] = x
    loc.keyframe_insert("default_value", index=0, frame=f)
    for c in slide.id_data.animation_data.action.fcurves:
        for k in c.keyframe_points:
            k.interpolation = "CONSTANT"


def _own_material(ch):
    """Copia el material de la skin solo para `ch`, con todas las caras en una tira. Devuelve el nodo que la desliza."""
    base = ch.meshes[0].material_slots[0].material
    m = base.copy()
    m.name = f"{base.name}@{ch.name}"
    nt = m.node_tree
    image = next(n for n in nt.nodes if n.type == "TEX_IMAGE")
    image.image = _strip(image.image)
    uv, slide = nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeMapping")
    slide.inputs["Scale"].default_value[0] = 1 / len(EYES)
    nt.links.new(uv.outputs["UV"], slide.inputs["Vector"])
    nt.links.new(slide.outputs["Vector"], image.inputs["Vector"])
    for o in ch.meshes:
        for s in o.material_slots:
            if s.material == base:
                s.material = m
    return slide


def _strip(im):
    """Tira empaquetada con la skin entera por cara. El nombre lleva el hash del contenido: la huella del plano solo mira el nombre."""
    import bpy
    from mc_lib import save_img
    w, h = im.size
    a = np.array(im.pixels[:], np.float32).reshape(h, w, 4)[::-1]
    strip = np.concatenate([draw(a, e) for e in EYES], axis=1)
    name = f"caras_{im.name}_{hashlib.md5((strip * 255).round().astype(np.uint8).tobytes()).hexdigest()[:8]}"
    return bpy.data.images.get(name) or save_img(name, strip)


def sheet(out):
    from PIL import Image, ImageDraw, ImageFont
    root = Path(__file__).resolve().parents[2] / "assets/texturepacks/BareBones/assets/minecraft/textures/entity/player/wide"
    load = lambda n: np.asarray(Image.open(root / f"{n}.png").convert("RGBA"), np.float32) / 255
    steve, alex = load("steve"), load("alex")
    bald = steve.copy()
    head = bald[:16, :32]
    brown = (head[..., 0] < .5) & (head[..., 2] < .25) & (head[..., 3] > .5)
    brown[12:, 8:16] = False
    head[brown] = steve[4, 20]
    K, G, W, H = 18, 14, 500, 226
    im = Image.new("RGB", (W * 3 + G, H * -(-len(EYES) // 3) + G), (74, 84, 96))
    d, font = ImageDraw.Draw(im), ImageFont.truetype("arialbd.ttf", 24)
    for i, e in enumerate(EYES):
        x, y = G + W * (i % 3), G + H * (i // 3)
        d.text((x, y), e, font=font, fill="white")
        for j, s in enumerate((steve, alex, bald)):
            new = draw(s, e)
            assert (new[14:] == s[14:]).all(), f"{e} toca la boca"
            px = Image.fromarray((new[8:16, 8:16, :3] * 255).round().astype(np.uint8))
            im.paste(px.resize((8 * K,) * 2, Image.NEAREST), (x + j * (8 * K + G), y + 36))
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    im.save(out)


if __name__ == "__main__":
    sheet(sys.argv[1])
