#!/usr/bin/env python3
"""Genera voz guia con Gemini TTS: un WAV por voz con el mismo texto.

Uso: python voice-guide.py --text guion.txt --out carpeta [--voices id1,id2] [--style "..."] [--model ...]
Clave: GEMINI_API_KEY en el entorno o en .env de la raiz.
"""
import argparse, base64, json, os, sys, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
API = "https://generativelanguage.googleapis.com/v1beta/interactions"
GUIDE_VOICE = "es-419-commercial-4"
GUIDE_STYLE = "narrador joven de YouTube, natural y cercano, con intriga y ritmo ágil, sin sonar a locutor de radio"
NO_BREATH = "sin inhalaciones audibles: la frase corta limpio, queda silencio y sigue la próxima"


def api_key():
    env = ROOT / ".env"
    if not os.environ.get("GEMINI_API_KEY") and env.exists():
        for line in env.read_text(encoding="utf-8-sig").splitlines():
            k, _, v = line.partition("=")
            if k.strip() == "GEMINI_API_KEY":
                return v.strip().strip("\"'")
    return os.environ.get("GEMINI_API_KEY") or sys.exit("falta GEMINI_API_KEY en .env")


def synth(key, model, text, voice, style):
    content = {"type": "text", "text": text}
    if style:
        content["annotations"] = [{"type": "speech_metadata", "style": f"{style}, {NO_BREATH}"}]
    body = {"model": model, "input": [{"type": "user_input", "content": [content]}],
            "response_format": {"type": "audio"}, "generation_config": {"speech_config": [{"voice": voice}]}}
    req = urllib.request.Request(API, json.dumps(body).encode(), {"x-goog-api-key": key, "Content-Type": "application/json"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                steps = json.load(r)["steps"]
            audio = [c for s in steps if s["type"] == "model_output" for c in s["content"] if c["type"] == "audio"]
            wav = base64.b64decode(audio[-1]["data"])
            if wav[:4] != b"RIFF":
                raise RuntimeError("la respuesta no es WAV")
            return wav
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 503) or attempt == 2:
                raise RuntimeError(f"HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:300]}")
            time.sleep(8 * (attempt + 1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--text", type=Path, required=True)
    ap.add_argument("--voices", default=GUIDE_VOICE)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--style", default=GUIDE_STYLE)
    ap.add_argument("--model", default="gemini-3.8-flash-tts")
    a = ap.parse_args()
    key, text = api_key(), a.text.read_text(encoding="utf-8").strip()
    a.out.mkdir(parents=True, exist_ok=True)

    def run(voice):
        try:
            path = a.out / f"{voice}.wav"
            path.write_bytes(synth(key, a.model, text, voice, a.style))
            return f"OK {path}", True
        except Exception as e:
            return f"ERROR {voice}: {e}", False

    with ThreadPoolExecutor(3) as ex:
        results = list(ex.map(run, a.voices.split(",")))
    print("\n".join(m for m, _ in results))
    sys.exit(0 if all(ok for _, ok in results) else 1)


if __name__ == "__main__":
    main()
