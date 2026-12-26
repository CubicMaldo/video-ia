"""Render local para revisar, no para entregar: blender -b escena.blend -P mc_render.py -- lamina|borrador|final <carpeta> <1-84,905-960> [<turnos> <k/n>]

Con `turnos`, una carpeta vacía, varios Blender se reparten los mismos cuadros: cada uno empieza por su parte k de n y al terminar sigue con lo que nadie ha cogido.
"""
import os
import sys
from pathlib import Path

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "_shared/tools"))
import render_quieto as Q
import sombras

PARTE = 60
mode, out, ranges, *reparto = sys.argv[sys.argv.index("--") + 1:]
s = bpy.context.scene
s.render.image_settings.file_format = "JPEG"
s.render.image_settings.quality = 92
s.render.use_persistent_data = True
if mode == "lamina":
    s.render.resolution_percentage, s.eevee.taa_render_samples = 40, 24
elif mode == "final":
    s.render.resolution_percentage = 50
else:
    s.render.resolution_percentage, s.eevee.taa_render_samples, s.eevee.use_raytracing = 34, 6, False
s.render.filepath = out + "/a"


def mio(cuadros):
    if not reparto:
        return True
    try:
        os.close(os.open(os.path.join(reparto[0], str(cuadros[0])), os.O_CREAT | os.O_EXCL))
        return True
    except FileExistsError:
        return False


pedidos = [f for r in ranges.split(",") for a, b in [map(int, r.split("-"))] for f in range(a, b + 1)]
if mode == "final":
    for p in (*Path(out).glob("_toma_*"), *(Path(out, f"a{f:04d}.jpg") for f in pedidos)):
        p.unlink(missing_ok=True)
    sombras.dibuja(pedidos, out + "/a%04d.jpg")
    pedidos = []
tomas = Q.tomas(s, pedidos)
partes = [t[i:i + PARTE] for t in tomas for i in range(0, len(t), PARTE)]
if reparto:
    k, n = map(int, reparto[1].split("/"))
    k = len(partes) * k // n
    partes = partes[k:] + partes[:k]
for cuadros in partes:
    if not mio(cuadros):
        continue
    with Q.quieto(s, cuadros):
        for f in cuadros:
            if f - 1 not in cuadros:
                s.frame_start = f
            if f + 1 not in cuadros:
                s.frame_end = f
                bpy.ops.render.render(animation=True)
