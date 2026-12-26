"""Textos de ep03 en la fuente del juego: rótulos planos (edit/rotulo-*.png, 1080x1920) y texto espejado de la escena (blender/texturas/texto-*.png).

    python episodes/ep03-memoria-puerta/edit/textos.py
ascii.png es la fuente del juego: tools/mc-assets.ps1 -Get 'font/ascii$' -Kind texture -Scale 1
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

EP = Path(__file__).resolve().parent.parent
LINEAS = ["Tu memoria cuando", "sales de tu casa", "a farmear madera:"]
ESCALA, ARRIBA, SALTO, CONTORNO = 9, 1140, 11.5, 9
GRANO, MARGEN, BORROSO, SOMBRA = 16, 64, .62, .75
HOJA = np.asarray(Image.open(EP / "blender/texturas/ascii.png").convert("RGBA"))[..., 3] > 127


def linea(t):
    c, cols = HOJA.shape[0] // 16, []
    for ch in t:
        g = HOJA[ord(ch) // 16 * c:(ord(ch) // 16 + 1) * c, ord(ch) % 16 * c:(ord(ch) % 16 + 1) * c]
        xs = np.flatnonzero(g.any(0))
        cols.append(np.zeros((c, 4), bool) if ch == " " else np.pad(g[:, xs[0]:xs[-1] + 1], ((0, 0), (0, 1))))
    return np.concatenate(cols, 1)[:, :-1]


def bloque(lineas, caja, e, arriba):
    capa = np.zeros(caja[::-1], np.uint8)
    for i, t in enumerate(lineas):
        g = np.kron(linea(t), np.ones((e, e), np.uint8)) * 255
        x, y = (caja[0] - g.shape[1]) // 2, arriba + round(i * SALTO * e)
        capa[y:y + g.shape[0], x:x + g.shape[1]] |= g
    return Image.fromarray(capa)


def une(blanco, negro, fuerza=1.0):
    w, n = np.asarray(blanco, float) / 255, np.asarray(negro, float) / 255 * fuerza
    a = 1 - (1 - w) * (1 - n)
    c = np.divide(w, a, out=np.ones_like(w), where=a > 0)
    return Image.fromarray((np.dstack([c, c, c, a]) * 255).round().astype(np.uint8))


for nombre, lineas in (("completo", LINEAS), ("corto", LINEAS[:2])):
    b = bloque(lineas, (1080, 1920), ESCALA, ARRIBA)
    im = une(b, b.filter(ImageFilter.MaxFilter(2 * CONTORNO + 1)))
    im.save(EP / f"edit/rotulo-{nombre}.png")
    ancho = max(linea(t).shape[1] for t in lineas) * GRANO
    b = bloque(lineas, (ancho + 2 * MARGEN, round(((len(lineas) - 1) * SALTO + 8) * GRANO) + 2 * MARGEN), GRANO, MARGEN)
    borra = lambda x, k: x.filter(ImageFilter.GaussianBlur(BORROSO * GRANO * k))
    fondo = une(borra(b, 1), borra(b.filter(ImageFilter.MaxFilter(2 * GRANO + 1)), 1.4), SOMBRA)
    fondo.save(EP / f"blender/texturas/texto-{nombre}.png")
    print(nombre, "rótulo", im.getbbox(), f"{(im.getbbox()[2] - im.getbbox()[0]) / 10.8:.0f} % del ancho; escena", fondo.size)
