"""Fuente TTF con los glifos vanilla del jar local (ASCII, tildes y europeo), un pixel = 100 unidades.

  python tools/mc_font.py -o assets/hud-templates/_hf-base/fonts/MinecraftVanilla-Regular.ttf
"""
import argparse, io, json
import numpy as np
from PIL import Image
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from mc_iso import client_jar

PX = 100


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("-o", "--out", required=True)
    out = ap.parse_args().out
    jar = client_jar()
    glyphs, metrics, cmap = {".notdef": TTGlyphPen(None).glyph(), "space": TTGlyphPen(None).glyph()}, {".notdef": (600, 0), "space": (400, 0)}, {32: "space", 160: "space"}
    for provider in json.loads(jar.read("assets/minecraft/font/include/default.json"))["providers"]:
        if provider["type"] != "bitmap":
            continue
        name = provider["file"].split(":")[1]
        sheet = np.array(Image.open(io.BytesIO(jar.read(f"assets/minecraft/textures/{name}"))).convert("RGBA"))[..., 3] > 0
        rows = provider["chars"]
        h, w = sheet.shape[0] // len(rows), sheet.shape[1] // len(rows[0])
        for r, row in enumerate(rows):
            for c, ch in enumerate(row):
                cell = sheet[r * h:(r + 1) * h, c * w:(c + 1) * w]
                if ord(ch) in cmap or not cell.any():
                    continue
                pen = TTGlyphPen(None)
                for y, line in enumerate(cell):
                    edges = np.flatnonzero(np.diff(np.r_[0, line.astype(int), 0]))
                    for x0, x1 in edges.reshape(-1, 2).tolist():
                        top = (provider["ascent"] - y) * PX
                        pen.moveTo((x0 * PX, top - PX))
                        pen.lineTo((x0 * PX, top))
                        pen.lineTo((x1 * PX, top))
                        pen.lineTo((x1 * PX, top - PX))
                        pen.closePath()
                glyph = f"uni{ord(ch):04X}"
                cols = np.flatnonzero(cell.any(0))
                glyphs[glyph], cmap[ord(ch)] = pen.glyph(), glyph
                metrics[glyph] = (int(cols[-1] + 2) * PX, int(cols[0]) * PX)
    missing = [ch for ch in "AZaz09áéíóúüñÁÉÍÓÚÜÑ¡!¿?" if ord(ch) not in cmap]
    assert not missing, f"faltan glifos: {missing}"
    fb = FontBuilder(1000, isTTF=True)
    fb.setupGlyphOrder(list(glyphs))
    fb.setupCharacterMap(cmap)
    fb.setupGlyf(glyphs)
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=1000, descent=-200)
    fb.setupNameTable({"familyName": "Minecraft Vanilla", "styleName": "Regular"})
    fb.setupOS2(sTypoAscender=1000, sTypoDescender=-200, usWinAscent=1000, usWinDescent=200)
    fb.setupPost()
    fb.save(out)
    print(f"{len(cmap)} glifos -> {out}")


if __name__ == "__main__":
    main()
