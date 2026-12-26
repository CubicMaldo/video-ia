"""Rótulo plano del arranque (edit/rotulo-regla.png, 1080x1920) en la fuente del juego: python episodes/ep04-sift/edit/textos.py"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

EP = Path(__file__).resolve().parent.parent
HOJA = np.asarray(Image.open(EP.parent / "ep03-memoria-puerta/blender/texturas/ascii.png").convert("RGBA"))[..., 3] > 127
LINEAS, ESCALA, ARRIBA, CONTORNO = ["REGLA 1:", "LO BONITO MATA"], 11, 1400, 9
capa, c = np.zeros((1920, 1080), np.uint8), HOJA.shape[0] // 16
for i, t in enumerate(LINEAS):
    cols = []
    for ch in t:
        g = HOJA[ord(ch) // 16 * c:(ord(ch) // 16 + 1) * c, ord(ch) % 16 * c:(ord(ch) % 16 + 1) * c]
        xs = np.flatnonzero(g.any(0))
        cols.append(np.zeros((c, 4), bool) if ch == " " else np.pad(g[:, xs[0]:xs[-1] + 1], ((0, 0), (0, 1))))
    g = np.kron(np.concatenate(cols, 1)[:, :-1], np.ones((ESCALA, ESCALA), np.uint8)) * 255
    x, y = (1080 - g.shape[1]) // 2, ARRIBA + round(i * 11.5 * ESCALA)
    capa[y:y + g.shape[0], x:x + g.shape[1]] = g
borde = np.asarray(Image.fromarray(capa).filter(ImageFilter.MaxFilter(2 * CONTORNO + 1)))
im = Image.fromarray(np.dstack([capa, capa, capa, borde]))
im.save(EP / "edit/rotulo-regla.png")
print(im.getbbox())
