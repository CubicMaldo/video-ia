"""Recorrido de cada plano para la lámina: dónde está cada personaje y la cámara, en coordenadas del juego si el terreno sale de un save.

    blender -b escena.blend -P tools/blender/mc_planta.py -- planos.json salida.json
Salida: {plano: {lugar, camara: [[x, y, mira_x, mira_y, medio ángulo], ...], suelo: {ichor|portal: [[x0, y0, x1, y1], ...]}, quien: {nombre: [[cuadro, x, y, alto, giro, pantalla], ...]}}}
x crece al este e y al norte; `pantalla` es la posición horizontal en el cuadro (0 izquierda, 1 derecha, None detrás de la cámara)."""
import json, math, sys
from pathlib import Path

import bpy
from mathutils import Euler, Matrix, Vector

PASO, CERCA = 6, 32
planos, salida = map(Path, sys.argv[sys.argv.index("--") + 1:])
sc = bpy.context.scene
camaras = {m.name: m.camera for m in sc.timeline_markers if m.camera}


def curvas(o, campo):
    ad = o.animation_data
    return {c.array_index: c for c in ad.action.fcurves if c.data_path == campo} if ad and ad.action else {}


def valor(o, campo, f):
    c, v = curvas(o, campo), getattr(o, campo)
    return [c[i].evaluate(f) if i in c else x for i, x in enumerate(v)] if hasattr(v, "__len__") else c[0].evaluate(f) if c else v


def matriz(o, f):
    return Matrix.Translation(valor(o, "location", f)) @ Euler(valor(o, "rotation_euler", f)).to_matrix().to_4x4()


out = {}
for n, (a, b, *_) in json.loads(planos.read_text(encoding="utf-8")).items():
    col = bpy.data.collections[f"C{int(n):02d}"]
    suelo = next((o for o in col.objects if o.name.endswith(".terreno") or ".terreno." in o.name), None)
    juego = suelo.matrix_basis.inverted() if suelo else Matrix()
    piezas = {}
    for o in col.all_objects:
        r = o
        while r.parent:
            r = r.parent
        if o.type == "MESH" and r is not o and r.type == "EMPTY":
            piezas.setdefault(r, []).append(o)
    cam, cuadros = camaras.get(f"{int(n):02d}"), sorted({*range(a, b + 1, PASO), b})
    quien, vista = {}, []
    for f in cuadros:
        m = matriz(cam, f)
        ojo, eje = juego @ m.translation, (juego.to_3x3() @ m.to_3x3() @ Vector((0, 0, -1)))
        medio = math.atan(cam.data.sensor_width * sc.render.resolution_x / sc.render.resolution_y / 2 / valor(cam.data, "lens", f))
        vista.append([round(v, 2) for v in (ojo.x, ojo.y, eje.x, eje.y, medio)])
        for r, ms in piezas.items():
            tipo = r.name.split(".")[1].rstrip("0123456789") if r.name.startswith("C") and "." in r.name else ""
            if not tipo or all(valor(o, "hide_render", f) > .5 for o in ms):
                continue
            p = Vector(valor(r, "location", f))
            q, g, v = juego @ p, math.degrees(valor(r, "rotation_euler", f)[2]), m.inverted() @ p
            x = None if v.z > -.05 else round(.5 + v.x / -v.z / (2 * math.tan(medio)), 3)
            quien.setdefault(r.name.split(".")[1], []).append([f, round(q.x, 2), round(q.y, 2), round(q.z, 2), round(g + math.degrees(juego.to_euler().z), 1), x])
    centro = [p for v in quien.values() for p in v]
    celdas = {}
    if suelo and centro:
        cx, cy = (sum(p[k] for p in centro) / len(centro) for k in (1, 2))
        for o in col.objects:
            t = next((t for t in ("ichor", "portal") if o.name.split(".")[1:3] == [suelo.name.split(".")[1], t]), None)
            if t:
                c = [[o.data.vertices[i].co for i in p.vertices] for p in o.data.polygons]
                c = [(min(v.x for v in q), min(v.y for v in q), max(v.x for v in q), max(v.y for v in q)) for q in c]
                celdas[t] = sorted({tuple(round(v, 1) for v in q) for q in c if q[0] < cx + CERCA and q[2] > cx - CERCA and q[1] < cy + CERCA and q[3] > cy - CERCA})
    out[n] = dict(lugar=suelo.name.split(".")[1] if suelo else "", camara=vista, suelo=celdas, quien=quien)
salida.write_text(json.dumps(out), encoding="utf-8")
print("I| planta de", len(out), "planos")
