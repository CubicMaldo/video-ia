"""Recorta fotos reales para el reel de fotos.

  python tools/recorte.py episodes/<ep> foto1.jpg foto2.jpg ... [--descargar-modelo]

Escribe motion/assets/img/<nombre>.png (con transparencia) y qa/recortes.jpg, una hoja sobre verde
para revisar bordes. El modelo (BiRefNet lite, licencia MIT, 224 MB) se guarda una sola vez en
~/.cache/recorte y solo se descarga con --descargar-modelo.
"""
import argparse
import sys
import urllib.request
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps

MODEL = Path.home() / ".cache" / "recorte" / "birefnet-general-lite.onnx"
URL = "https://github.com/danielgatis/rembg/releases/download/v0.0.0/BiRefNet-general-bb_swin_v1_tiny-epoch_232.onnx"
SIDE = 1024
MEAN = np.array([0.485, 0.456, 0.406], np.float32)
STD = np.array([0.229, 0.224, 0.225], np.float32)


def fetch_model():
    MODEL.parent.mkdir(parents=True, exist_ok=True)
    part = MODEL.with_suffix(".part")
    urllib.request.urlretrieve(URL, part)
    part.replace(MODEL)


def mask_of(session, rgb):
    x = np.asarray(rgb.resize((SIDE, SIDE), Image.LANCZOS), np.float32)
    x = (x / max(float(x.max()), 1e-6) - MEAN) / STD
    pred = session.run(None, {session.get_inputs()[0].name: x.transpose(2, 0, 1)[None]})[0][0, 0]
    pred = 1 / (1 + np.exp(-pred))
    pred = (pred - pred.min()) / max(float(pred.max() - pred.min()), 1e-6)
    return Image.fromarray((pred * 255).astype(np.uint8)).resize(rgb.size, Image.LANCZOS)


def clean_edge(rgb, a):
    """Cambia el color del borde, contaminado por el fondo, por el del interior del objeto."""
    reach = max(2, round(max(rgb.size) / 700))
    opaque = Image.fromarray(((a > 0.97) * 255).astype(np.uint8))
    inner = opaque.filter(ImageFilter.MinFilter(2 * reach + 1))
    blur = ImageFilter.GaussianBlur(reach * 1.5)
    weight = np.asarray(inner.filter(blur), np.float32)[..., None] / 255
    spread = Image.composite(rgb, Image.new("RGB", rgb.size), inner).filter(blur)
    color = np.asarray(spread, np.float32) / np.maximum(weight, 1e-3)
    edge = (np.asarray(inner) == 0)[..., None] & (weight > 0.02)
    return Image.fromarray(np.where(edge, np.clip(color, 0, 255), np.asarray(rgb)).astype(np.uint8))


def cut(rgb, mask, max_side=1600, pad=12):
    a = np.clip((np.asarray(mask, np.float32) / 255 - 0.12) / 0.8, 0, 1)
    ys, xs = np.where(a > 0.05)
    if not len(ys):
        return None, []
    h, w = a.shape
    edges = dict(arriba=ys.min() < 3, abajo=ys.max() > h - 4, izquierda=xs.min() < 3, derecha=xs.max() > w - 4)
    out = clean_edge(rgb, a).convert("RGBA")
    out.putalpha(Image.fromarray((a * 255).astype(np.uint8)))
    out = out.crop((max(xs.min() - pad, 0), max(ys.min() - pad, 0), min(xs.max() + pad, w), min(ys.max() + pad, h)))
    out.thumbnail((max_side, max_side), Image.LANCZOS)
    return out, [side for side, touches in edges.items() if touches]


def check_sheet(cutouts, path):
    cols = min(4, len(cutouts))
    rows = -(-len(cutouts) // cols)
    sheet = Image.new("RGB", (cols * 320, rows * 380), (40, 220, 90))
    draw = ImageDraw.Draw(sheet)
    for i, (name, image) in enumerate(cutouts):
        thumb = image.copy()
        thumb.thumbnail((300, 340))
        x, y = i % cols * 320, i // cols * 380
        sheet.paste(thumb, (x + (320 - thumb.width) // 2, y + (350 - thumb.height) // 2), thumb)
        draw.text((x + 8, y + 358), name, fill="black")
    sheet.thumbnail((1280, 1280))
    path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(path, quality=82)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("episode", type=Path)
    parser.add_argument("photos", type=Path, nargs="+")
    parser.add_argument("--descargar-modelo", action="store_true")
    args = parser.parse_args()

    if not (args.episode / "motion").is_dir():
        sys.exit(f"No existe {args.episode / 'motion'}")
    missing = [str(p) for p in args.photos if not p.is_file()]
    if missing:
        sys.exit(f"No existen: {', '.join(missing)}")
    if not MODEL.exists():
        if not args.descargar_modelo:
            sys.exit(f"Falta el modelo de recorte (224 MB). Para bajarlo una vez: --descargar-modelo\n{URL}")
        print("Bajando el modelo (224 MB)...", flush=True)
        fetch_model()

    import onnxruntime

    session = onnxruntime.InferenceSession(str(MODEL), providers=["CPUExecutionProvider"])
    target = args.episode / "motion" / "assets" / "img"
    target.mkdir(parents=True, exist_ok=True)
    done = []
    for photo in args.photos:
        rgb = ImageOps.exif_transpose(Image.open(photo)).convert("RGB")
        out, touched = cut(rgb, mask_of(session, rgb))
        if out is None:
            print(f"{photo.name}: no se encontró nada que recortar")
            continue
        out.save(target / f"{photo.stem}.png")
        done.append((photo.stem, out))
        note = f"  OJO: toca el borde ({', '.join(touched)}); deja ese lado fuera de cuadro" if touched else ""
        print(f"{photo.stem}: {out.width}x{out.height}{note}", flush=True)
    if not done:
        sys.exit(1)
    check_sheet(done, args.episode / "qa" / "recortes.jpg")
    print(f"Revisa {args.episode / 'qa' / 'recortes.jpg'}")


if __name__ == "__main__":
    main()
