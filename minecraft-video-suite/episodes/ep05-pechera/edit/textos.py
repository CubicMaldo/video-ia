"""Rótulos de texto (PNG de 1080x1920) y rotulos.json; los corazones los graba corazones.py: python episodes/ep05-pechera/edit/textos.py"""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from corazones import rangos

EDIT = Path(__file__).resolve().parent
RAIZ = EDIT.parents[2]
FUENTE = str(RAIZ / "assets/fonts/MinecraftES-Bold.otf")
TEXTOS = {"netherite-no": (["NETHERITE NO"], 116, 1440), "absorcion": (["Absorción de almas II"], 74, 470), "cta": (["Comenta FRIJOL", "Sigue para ver más"], 80, 1330)}
ROTULOS = [(1, 83, "netherite-no"), (1536, 1661, "absorcion"), (3512, 3593, "cta")]


def texto(lineas, cuerpo, y):
    im, letra = Image.new("RGBA", (1080, 1920)), ImageFont.truetype(FUENTE, cuerpo)
    d = ImageDraw.Draw(im)
    for i, t in enumerate(lineas):
        d.text((540, y + round(i * cuerpo * 1.25)), t, font=letra, anchor="mm", fill="white", stroke_width=round(cuerpo * .11), stroke_fill="black")
    caja = im.getbbox()
    assert caja[0] >= 60 and caja[2] <= 1020, (lineas, caja)
    return im


for nombre, x in TEXTOS.items():
    texto(*x).save(EDIT / f"rotulo-{nombre}.png")
tabla = [[a, b, f"corazones/corazones_{k}.mov"] for k, (a, b) in enumerate(rangos(), 1)] + [[a, b, f"rotulo-{n}.png"] for a, b, n in ROTULOS]
(EDIT / "rotulos.json").write_text(json.dumps(sorted(tabla)), encoding="utf-8")
print(len(tabla), "tramos")
