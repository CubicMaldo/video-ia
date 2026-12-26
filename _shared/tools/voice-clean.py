#!/usr/bin/env python3
"""Silencia las respiraciones de una toma de voz sin mover ningún tiempo.

Uso: python voice-clean.py voice.wav [--check]
Se guía por el nivel, no por la transcripción: el ASR alarga la última palabra sobre el soplo.
Guarda el original en tomas/<nombre>_con_respiraciones.wav.
--check no escribe y sale con código 1 si quedan respiraciones.
"""
import argparse, json, shutil, subprocess, sys
from pathlib import Path

import numpy as np

GAP, LONG, HOP, RAMP = .3, .2, .01, .015
SPEECH, QUIET, NOISE = 18, 36, 6


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=codec_name,channels,sample_rate", "-of", "json", str(path)], capture_output=True, text=True, check=True).stdout
    s = json.loads(out)["streams"][0]
    return s["codec_name"], s["channels"], int(s["sample_rate"])


def read(path, ch):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64).reshape(-1, ch)


def level(x, sr):
    h = int(HOP * sr)
    return 20 * np.log10(np.sqrt((x[:len(x) // h * h].reshape(-1, h) ** 2).mean(1)) + 1e-7)


def breaths(x, sr):
    """Soplos de al menos LONG s entre un silencio y la frase siguiente, siempre más bajos que la voz.

    Los umbrales salen del nivel de la propia toma: SPEECH y QUIET dB bajo la voz, y NOISE dB sobre el ruido de fondo."""
    db, out = level(x, sr), []
    top = np.percentile(db, 90)
    speech = top - SPEECH
    floor = min(max(top - QUIET, np.percentile(db, 5) + NOISE), speech - 8)
    voice = np.flatnonzero(db > speech)
    for a, b in zip(voice, voice[1:]):
        if (b - a) * HOP < GAP:
            continue
        quiet = np.flatnonzero(np.convolve(db[a:b] < floor, np.ones(5), "valid") == 5)
        if not len(quiet):
            continue
        i = a + quiet[0]
        if (db[i:b - 3] > floor).sum() * HOP >= LONG:
            i += int(np.argmax(db[i:b] > floor))
            out.append((i * HOP, (b - 3) * HOP, db[i:b - 3].max()))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("wav", type=Path)
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    codec, ch, sr = probe(a.wav)
    if not codec.startswith("pcm_"):
        sys.exit("se espera un WAV sin comprimir")
    x = read(a.wav, ch)
    found = breaths(x.mean(1), sr)
    for s, e, d in found:
        print(f"respiración {s:.2f}-{e:.2f} s ({d:.0f} dB)")
    if a.check or not found:
        print("quedan respiraciones" if found else "sin respiraciones")
        sys.exit(1 if found else 0)
    g, k = np.ones(len(x)), int(RAMP * sr)
    for s, e, _ in found:
        i, j = int(s * sr), int(e * sr)
        g[i:j] = 0
        g[i:i + k], g[j - k:j] = np.linspace(1, 0, k), np.linspace(0, 1, k)
    keep = a.wav.parent / "tomas" / f"{a.wav.stem}_con_respiraciones.wav"
    if keep.exists():
        sys.exit(f"ya existe {keep}; no se sobrescribe")
    keep.parent.mkdir(exist_ok=True)
    shutil.copy2(a.wav, keep)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f64le", "-ar", str(sr), "-ac", str(ch), "-i", "-", "-c:a", codec, str(a.wav)], input=(x * g[:, None]).tobytes(), check=True)
    print(f"{len(found)} silenciadas; original en {keep}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
