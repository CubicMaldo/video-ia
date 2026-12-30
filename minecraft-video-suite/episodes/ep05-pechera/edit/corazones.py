"""Barra de corazones animada: un ProRes 4444 con transparencia por tramo en edit/corazones/: python episodes/ep05-pechera/edit/corazones.py

`capa(cuadro)` devuelve la imagen RGBA de 1080x1920 de ese cuadro del video, o None fuera de los tramos.
`rangos()` son los cuadros que ocupa cada .mov: el tramo más VIAJE cuadros quietos antes y después, donde los keyframes de posición de FilmCraft meten y sacan la barra.
"""
import random
import subprocess
from functools import lru_cache
from pathlib import Path

from PIL import Image

SPRITES = Path(__file__).resolve().parents[3] / "assets/texturepacks/BareBones/assets/minecraft/textures/gui/sprites/hud/heart"
PIXEL, ARRIBA, PASO = 9, 250, 72
IZQUIERDA = (1080 - 81 * PIXEL) // 2
TRAMOS = [
    (1, 113, 10, [(21, 8), (34, 6), (48, 4), (61, 2), (72, 0)]),
    (521, 617, 10, [(542, 9)]),
    (1336, 1426, 9, [(1358, 6)]),
    (2122, 2422, 6, [(2272, 7), (2311, 8), (2344, 9), (2377, 10)]),
]
CORTE = (4, 4, 5, 4, 3, 4, 5, 4, 4)
PARPADEO, FOGONAZO, ROTURA = 24, 3, 20
VIAJE, OLA = 11, 3


@lru_cache(None)
def sprite(nombre):
    return Image.open(SPRITES / f"{nombre}.png").convert("RGBA")


def pon(im, pieza, x, y, escala=PIXEL, alfa=1.0):
    grande = pieza.resize((pieza.width * escala, pieza.height * escala), Image.NEAREST)
    if alfa < 1:
        grande.putalpha(grande.getchannel("A").point(lambda v: round(v * alfa)))
    centro = lambda v, n: v + (n * PIXEL - n * escala) // 2
    im.alpha_composite(grande, (centro(x, pieza.width), centro(y, pieza.height)))


@lru_cache(None)
def suelto():
    return Image.alpha_composite(sprite("container"), sprite("full"))


@lru_cache(None)
def mitades():
    lleno = suelto()
    out = []
    for lado in (0, 1):
        m = lleno.copy()
        for y in range(9):
            for x in range(9):
                if (x >= CORTE[y]) != bool(lado):
                    m.putpixel((x, y), (0, 0, 0, 0))
        out.append(m)
    return out


def parte(im, x, y, edad):
    t = edad - FOGONAZO
    for lado, pieza in zip((-1, 1), mitades()):
        dura = ROTURA - (lado > 0) * 2
        if t < dura:
            dx, dy = round(lado * .42 * t), round(-1.1 * t + .15 * t * t)
            pon(im, pieza, x + dx * PIXEL, y + dy * PIXEL, alfa=min(1, (dura - t) / 6))


def estalla(im, x, y, edad, semilla):
    azar, t = random.Random(semilla), edad - FOGONAZO
    lleno = suelto()
    for py in range(9):
        for px in range(9):
            color = lleno.getpixel((px, py))
            vx, vy, dura = (px - 4) * .22 + azar.uniform(-.5, .5), (py - 5) * .2 - azar.uniform(.4, 1.4), azar.randint(12, 24)
            if color[3] and t < dura:
                cae = vy * t + .09 * t * t
                trozo = Image.new("RGBA", (1, 1), (*color[:3], round(255 * min(1, (dura - t) / 5))))
                pon(im, trozo, x + round(px + vx * t) * PIXEL, y + round(py + cae) * PIXEL)


def rangos():
    return [(a - VIAJE if a > 1 else a, b + VIAJE) for a, b, *_ in TRAMOS]


def capa(f):
    tramo = next((t for t in TRAMOS if t[0] <= f <= t[1]), None)
    if not tramo:
        return None
    _, _, n, cambios = tramo
    golpes, curas = [], []
    for cuadro, nuevo in cambios:
        if cuadro <= f:
            (golpes if nuevo < n else curas).append((f - cuadro, n, nuevo))
            n = nuevo
    im = Image.new("RGBA", (1080, 1920))
    golpe = golpes[-1][0] if golpes else 999
    parpadea = golpe < PARPADEO and golpe // 4 % 2 == 0
    destello = bool(curas) and curas[-1][0] < 4
    llena = curas[-1][0] if curas and n == 10 else -1
    nuevos = {i: edad for edad, antes, despues in curas for i in range(antes, despues)}
    lugar = []
    for i in range(10):
        x, y = IZQUIERDA + i * PASO, ARRIBA
        if golpe < 10:
            y += PIXEL * (1 if (golpe // 2 + i) % 2 else -1)
        if 0 <= llena - 8 - 2 * i < 4:
            y -= 2 * PIXEL
        if tramo[0] > 1 and 0 <= f - tramo[0] - OLA - i < 3:
            y -= PIXEL
        lugar.append((x, y))
        pon(im, sprite("container_blinking" if parpadea or destello else "container"), x, y)
        edad = nuevos.get(i)
        if i < n and (edad is None or edad >= 9):
            pon(im, sprite("full"), x, y)
    for i, edad in nuevos.items():
        if edad < 9:
            x, y = lugar[i]
            salto = (-3, -3, -3, -2, -1, 0, -1, -1, 0)[edad]
            pon(im, sprite("full_blinking" if edad < 3 else "full"), x, y + salto * PIXEL, escala=13 if edad < 3 else 11 if edad < 5 else PIXEL)
    for edad, antes, despues in golpes:
        for i in range(despues, antes):
            x, y = lugar[i]
            if edad < FOGONAZO:
                pon(im, sprite("full_blinking"), x, y, escala=11)
            elif despues == 0:
                estalla(im, x, y, edad, i)
            else:
                parte(im, x, y, edad)
    return im


def graba():
    carpeta = Path(__file__).resolve().parent / "corazones"
    carpeta.mkdir(exist_ok=True)
    for k, ((a, b, *_), (desde, hasta)) in enumerate(zip(TRAMOS, rangos()), 1):
        cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", "1080x1920", "-r", "30", "-i", "-",
               "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", "-vendor", "apl0", str(carpeta / f"corazones_{k}.mov")]
        subprocess.run(cmd, input=b"".join(capa(min(max(f, a), b)).tobytes() for f in range(desde, hasta + 1)), check=True)
        print(f"corazones_{k}.mov", desde - 1, hasta)


if __name__ == "__main__":
    graba()
