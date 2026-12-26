"""Mismos resultados que mc_lib y mc_episode, en menos tiempo. mc_shots.py lo importa antes de shots.py y al final le pide `anota()`.

Va aparte porque el código de mc_lib.py y mc_episode.py entra en la huella de cada plano: optimizarlos allí obligaría a repetir los planos de todos los episodios.
Prueba, que compara cada función con la original: blender -b --factory-startup --python-exit-code 1 -P tools/blender/test_mc_rapido.py
"""
import functools
import math
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bpy
import numpy as np

import mc_lib as L


leidos = set()


def _apunta(evento, args):
    if evento == "open" and isinstance(args[0], str) and not set(str(args[1])) & set("wax+"):
        leidos.add(args[0])


def anota():
    """Imprime `D|archivo` por cada archivo que leyó la construcción, para que mc_shots.py sepa cuándo hay que repetirla."""
    todos = {os.path.abspath(p) for p in leidos | {bpy.path.abspath(i.filepath) for i in bpy.data.images if i.filepath}}
    for p in sorted(p for p in todos if os.path.isfile(p) and not p.startswith((sys.prefix, sys.base_prefix)) and "__pycache__" not in p):
        print("D|" + p)


@bpy.app.handlers.persistent
def _biblioteca(*_):
    leidos.update(bpy.path.abspath(l.filepath) for l in bpy.data.libraries)


sys.addaudithook(_apunta)
bpy.app.handlers.blend_import_post.append(_biblioteca)


@functools.lru_cache(None)
def _pixeles(path, fecha, peso):
    im = bpy.data.images.load(path, check_existing=True)
    w, h = im.size
    a = np.empty(w * h * 4, np.float32)
    im.pixels.foreach_get(a)
    return a.reshape(h, w, 4)[::-1].copy()


def pixels(path):
    s = os.stat(path)
    return _pixeles(path, s.st_mtime_ns, s.st_size).copy()


def save_img(name, a):
    old = bpy.data.images.get(name)
    if old:
        bpy.data.images.remove(old)
    h, w = a.shape[:2]
    im = bpy.data.images.new(name, w, h, alpha=True)
    im.pixels.foreach_set(a[::-1].astype(np.float32).ravel())
    im.pack()
    return im


_originales = L.pixels, L.save_img
L.pixels, L.save_img = pixels, save_img
import mc_episode as E


def puede_verse(o, a, b):
    """Falso solo si `o` está oculto en todos los cuadros enteros de a a b: mira el primero y los que rodean cada clave, porque entre claves constantes el valor no cambia."""
    ad = o.animation_data
    c = next((c for c in ad.action.fcurves if c.data_path == "hide_render"), None) if ad and ad.action else None
    if not c:
        return not o.hide_render
    if len(c.modifiers) or any(k.interpolation != "CONSTANT" for k in c.keyframe_points):
        return True
    return any(c.evaluate(f) < .5 for f in {a, b} | {f for k in c.keyframe_points for f in (math.floor(k.co.x), math.ceil(k.co.x)) if a <= f <= b})


class _Escena:
    """La escena para `prints`, que pide sus objetos una vez por plano: en cada vuelta entrega solo los que pueden verse en ese plano."""

    def __init__(self, sc):
        self._sc, self._planos = sc, iter(E.SHOTS.values())

    def __getattr__(self, n):
        return getattr(self._sc, n)

    @property
    def objects(self):
        a, b = next(self._planos)
        return [o for o in self._sc.objects if puede_verse(o, a, b)]


_prints = E.prints


def prints(sc):
    e = _Escena(sc)
    out = _prints(e)
    assert next(e._planos, None) is None, "mc_episode.prints ya no pide los objetos una vez por plano: revisar mc_rapido._Escena"
    return out


E.prints = prints
