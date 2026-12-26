"""«Place», de Playboi Carti (archivo del usuario, edit/place.mp3), en dos tramos seguidos. SIN LICENCIA: resolver antes de publicar (ver brief.md).
La canción trae su propio silencio, de 2,8 a 7,4 s, y la primera línea entra en 8,80 s.
Uso: python musica.py -> musica.json"""
import json, os, subprocess

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
TEMA, SR, FPS, DB = f"{AQUI}/place.mp3", 48000, 24, -6.5

# nombre, cuadro, segundo del tema, cuadros que dura, apagado final en s
TRAMOS = [("place-inicio", 1, .138, 65, .004),
          ("place-voz-0720", 189, 8.785, 88, .004)]

raw = subprocess.run(["ffmpeg", "-v", "error", "-i", TEMA, "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
x = np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)
os.makedirs(f"{AQUI}/clips/musica", exist_ok=True)
capa = []
for nombre, cuadro, desde, cuadros, sale in TRAMOS:
    n = cuadros * SR // FPS
    y = x[round(desde * SR):][:n] * 10 ** (DB / 20)
    assert len(y) == n and cuadro - 1 + cuadros <= 276, f"{nombre}: no cabe o el tema no llega"
    e, s = round(.003 * SR), round(sale * SR)
    y[:e] *= np.linspace(0, 1, e)[:, None]
    y[-s:] *= np.linspace(1, 0, s)[:, None]
    archivo = f"clips/musica/musica_{cuadro:04}_{nombre}.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s24le", f"{AQUI}/{archivo}"], input=y.tobytes(), check=True)
    capa.append({"archivo": archivo, "cuadro": cuadro, "desde": cuadro - 1, "cuadros": cuadros})
json.dump(capa, open(f"{AQUI}/musica.json", "w", encoding="utf-8"), indent=1)
