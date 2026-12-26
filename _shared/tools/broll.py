#!/usr/bin/env python3
"""Encuentra timestamps de frases en *.words.json y prepara/valida edit/broll.json para montaje.py.

Uso:
  py ../_shared/tools/broll.py find <words.json> "<frase>" [--occurrence N] [--json]
  py ../_shared/tools/broll.py prepare <episodes/ep> [--download] [--json]
  py ../_shared/tools/broll.py --self-test

Cada entrada en edit/broll.json (lista JSON):
  id                nombre corto (opcional; p. ej. "demo-landing")
  at / startSec     frase en voice.words.json (o segundo directo en el timeline)
  occurrence        ocurrencia 1-indexed de `at` (opcional, defecto 1)
  offset            ajuste en s sobre el inicio en el timeline (opcional, p. ej. -0.1)
  dur / endSec      duracion en s (opcional si `find` o `at` fijan el tramo)
  file              ruta relativa a edit/ (o absoluta). Con `url`, por defecto broll/<id>.mp4
  url               URL opcional para bajar con yt-dlp (solo al pasar --download)
  sourceStart       segundo de entrada en el clip fuente (opcional, defecto 0)
  sourceTranscript  *.words.json del clip fuente para resolver `find`
  find              frase a buscar dentro de `sourceTranscript`
  fit               "fill" (defecto) | "fit" | "none" en FilmCraft
  license           "propio" | "CC0" | "licenciado" | "fair-use" | "pendiente"
  source            credito o procedencia breve
"""
import argparse
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

IMAGE_EXT = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tif", ".tiff"}
FIT_MODES = {"fill", "fit", "none"}


def norm_tokens(text):
    clean = unicodedata.normalize("NFKD", text)
    clean = "".join(c for c in clean if unicodedata.category(c) != "Mn").lower()
    return re.findall(r"[a-z0-9]+", clean)


def find_phrase(words, phrase, occurrence=1):
    """Devuelve {start, end, matched, matchCount} de la ocurrencia N (1-indexed) en `words`."""
    needle = norm_tokens(phrase)
    if not needle:
        raise ValueError(f"Frase vacia al buscar: {phrase!r}")
    if occurrence < 1:
        raise ValueError(f"occurrence debe ser >= 1 (recibido {occurrence})")
    stream = []
    for idx, w in enumerate(words):
        for tok in norm_tokens(str(w["text"])):
            stream.append((tok, idx))
    n = len(needle)
    hits = [i for i in range(len(stream) - n + 1) if [t for t, _ in stream[i : i + n]] == needle]
    if not hits:
        raise ValueError(f"No se encontro la frase {phrase!r} en la transcripcion")
    if occurrence > len(hits):
        raise ValueError(f"Solo hay {len(hits)} coincidencia(s) de {phrase!r}; pedida #{occurrence}")
    pos = hits[occurrence - 1]
    i0, i1 = stream[pos][1], stream[pos + n - 1][1]
    return {
        "start": float(words[i0]["start"]),
        "end": float(words[i1]["end"]),
        "matched": " ".join(str(w["text"]) for w in words[i0 : i1 + 1]),
        "matchCount": len(hits),
    }


def sanitize_id(raw, fallback):
    s = re.sub(r"[^a-zA-Z0-9_-]", "-", str(raw or "")).strip("-")
    return s or fallback


def load_broll(path):
    data = json.loads(Path(path).read_text(encoding="utf-8-sig"))
    if not isinstance(data, list) or not data:
        raise ValueError(f"{path} debe ser una lista JSON no vacia")
    return data


def probe_duration(path):
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(path)],
        capture_output=True,
        text=True,
    )
    if r.returncode != 0 or not r.stdout.strip():
        raise ValueError(f"ffprobe no pudo leer la duracion de {path}: {r.stderr.strip()}")
    return float(r.stdout.strip())


def download_url(url, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "yt-dlp",
        "--no-playlist",
        "-f",
        "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]/b",
        "--merge-output-format",
        "mp4",
        "-o",
        str(target),
        url,
    ]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0 or not target.exists():
        raise ValueError(f"yt-dlp fallo para {url}:\n{r.stderr[-1200:]}")


def _resolve_path(edit_dir, raw):
    p = Path(raw)
    return p.resolve() if p.is_absolute() else (edit_dir / p).resolve()


def resolve_broll_item(item, idx, edit_dir, voice_words=None, time_map=None, download=False):
    """Valida y resuelve un item de broll.json. `time_map(t)` convierte s de voz -> s de timeline."""
    cid = sanitize_id(item.get("id"), f"broll-{idx:02d}")
    fit = item.get("fit", "fill")
    if fit not in FIT_MODES:
        raise ValueError(f"{cid}: fit invalido {fit!r} (usar fill, fit o none)")

    rel_file = item.get("file") or (f"broll/{cid}.mp4" if item.get("url") else "")
    if not rel_file:
        raise ValueError(f"{cid}: falta `file` (o `url`)")
    file_path = _resolve_path(edit_dir, rel_file)

    if not file_path.exists():
        if item.get("url"):
            if not download:
                raise ValueError(f"{cid}: falta {file_path}; pasa --download para bajar {item['url']}")
            download_url(item["url"], file_path)
        else:
            raise ValueError(f"{cid}: no existe {file_path}")

    is_image = file_path.suffix.lower() in IMAGE_EXT
    src_hit = None
    if item.get("find"):
        if not item.get("sourceTranscript"):
            raise ValueError(f"{cid}: `find` requiere `sourceTranscript`")
        src_words = json.loads(_resolve_path(edit_dir, item["sourceTranscript"]).read_text(encoding="utf-8-sig"))["words"]
        src_hit = find_phrase(src_words, item["find"], int(item.get("sourceOccurrence", 1)))
    src_start = float(item["sourceStart"]) if "sourceStart" in item else (src_hit["start"] if src_hit else 0.0)
    if src_start < 0:
        raise ValueError(f"{cid}: sourceStart negativo ({src_start})")
    if is_image:
        src_start = 0.0

    offset = float(item.get("offset", 0.0))
    voice_hit = None
    if item.get("at"):
        if voice_words is None:
            raise ValueError(f"{cid}: `at` requiere voice.words.json")
        voice_hit = find_phrase(voice_words, item["at"], int(item.get("occurrence", 1)))
        base_start = time_map(voice_hit["start"]) if time_map else voice_hit["start"]
        base_end = time_map(voice_hit["end"]) if time_map else voice_hit["end"]
        start = max(0.0, base_start + offset)
        anchor_dur = max(0.5, base_end - base_start)
    elif "startSec" in item:
        start = float(item["startSec"]) + offset
        anchor_dur = None
    else:
        raise ValueError(f"{cid}: falta `at` o `startSec`")

    if start < 0:
        raise ValueError(f"{cid}: inicio negativo en timeline ({start})")

    if "dur" in item:
        dur = float(item["dur"])
    elif "endSec" in item:
        dur = float(item["endSec"]) - start
    elif src_hit:
        dur = max(1.0, src_hit["end"] - src_hit["start"])
    elif anchor_dur is not None:
        dur = max(1.5, anchor_dur)
    else:
        raise ValueError(f"{cid}: falta `dur` o `endSec`")
    if dur <= 0.1:
        raise ValueError(f"{cid}: duracion invalida ({dur:.3f}s)")

    if not is_image:
        src_dur = probe_duration(file_path)
        if src_start + dur > src_dur + 0.05:
            raise ValueError(
                f"{cid}: tramo [{src_start:.2f}s..{src_start + dur:.2f}s] excede {file_path.name} ({src_dur:.2f}s)"
            )

    lic = str(item.get("license") or "").strip()
    warn = None
    if not lic or lic.lower() == "pendiente":
        warn = f"{cid}: licencia sin confirmar ({lic or 'vacia'})"
    elif lic.lower() == "fair-use" and not item.get("source"):
        warn = f"{cid}: fair-use sin `source` registrado"

    return {
        "id": cid,
        "file": file_path,
        "isImage": is_image,
        "start": round(start, 3),
        "end": round(start + dur, 3),
        "dur": round(dur, 3),
        "sourceStart": round(src_start, 3),
        "fit": fit,
        "license": lic or "pendiente",
        "source": str(item.get("source") or item.get("url") or ""),
        "anchor": voice_hit["matched"] if voice_hit else f"{start:.2f}s",
        "warning": warn,
    }


def check_overlaps(resolved):
    ordered = sorted(resolved, key=lambda r: (r["start"], r["end"]))
    for a, b in zip(ordered, ordered[1:]):
        if b["start"] < a["end"] - 0.001:
            raise ValueError(f"B-roll solapado en V2: {a['id']} ({a['start']:.2f}-{a['end']:.2f}s) y {b['id']} ({b['start']:.2f}-{b['end']:.2f}s)")
    return ordered


def cmd_find(args):
    words = json.loads(Path(args.words).read_text(encoding="utf-8-sig"))["words"]
    hit = find_phrase(words, args.phrase, args.occurrence)
    if args.json:
        print(json.dumps(hit, ensure_ascii=False))
    else:
        print(f"{hit['start']:.3f} -> {hit['end']:.3f} s ({hit['end'] - hit['start']:.2f} s) | «{hit['matched']}» [{args.occurrence}/{hit['matchCount']}]")


def cmd_prepare(args):
    ep = Path(args.episode).resolve()
    edit = ep / "edit"
    broll_path = edit / "broll.json"
    if not broll_path.exists():
        raise ValueError(f"Falta {broll_path}")
    items = load_broll(broll_path)
    cfg_path = edit / "montaje.json"
    cfg = json.loads(cfg_path.read_text(encoding="utf-8-sig")) if cfg_path.exists() else {}
    voice_words = None
    if cfg.get("palabras") and (edit / cfg["palabras"]).exists():
        voice_words = json.loads((edit / cfg["palabras"]).read_text(encoding="utf-8-sig"))["words"]
    elif (edit / "voice.words.json").exists():
        voice_words = json.loads((edit / "voice.words.json").read_text(encoding="utf-8-sig"))["words"]

    frases = cfg.get("frases")
    time_map = None
    if frases:
        def time_map(t):
            src, at = [pair for pair in frases if pair[0] - 0.25 <= t][-1]
            return at + max(t, src) - src

    resolved = [resolve_broll_item(it, i, edit, voice_words, time_map, download=args.download) for i, it in enumerate(items, 1)]
    resolved = check_overlaps(resolved)
    if args.json:
        out = [{**r, "file": r["file"].as_posix()} for r in resolved]
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return
    for r in resolved:
        tag = f" [AVISO: {r['warning']}]" if r["warning"] else ""
        src_info = "img" if r["isImage"] else f"in {r['sourceStart']:.2f}s"
        print(f"{r['id']}: {r['start']:.2f}–{r['end']:.2f}s ({r['dur']:.2f}s) | {r['file'].name} ({src_info}, {r['fit']}) | ancla «{r['anchor']}» | {r['license']}{tag}")
    warns = [r["warning"] for r in resolved if r["warning"]]
    print(f"{len(resolved)} clip(s) de B-roll listos." + (f" {len(warns)} aviso(s) de licencia." if warns else ""))


def self_test():
    import tempfile

    sample = [
        {"text": "Hoy", "start": 0.0, "end": 0.2},
        {"text": "vemos", "start": 0.2, "end": 0.5},
        {"text": "el", "start": 0.5, "end": 0.6},
        {"text": "diseño", "start": 0.6, "end": 1.0},
        {"text": "nuevo,", "start": 1.0, "end": 1.4},
        {"text": "y", "start": 1.4, "end": 1.5},
        {"text": "el", "start": 1.5, "end": 1.6},
        {"text": "diseno", "start": 1.6, "end": 2.0},
    ]
    h1 = find_phrase(sample, "el diseño nuevo", 1)
    assert (h1["start"], h1["end"], h1["matchCount"]) == (0.5, 1.4, 1), h1
    h2 = find_phrase(sample, "el diseno", 2)
    assert (h2["start"], h2["end"], h2["matchCount"]) == (1.5, 2.0, 2), h2
    try:
        find_phrase(sample, "no existe")
        raise AssertionError("Debio fallar sin coincidencia")
    except ValueError:
        pass
    with tempfile.TemporaryDirectory() as td:
        edit = Path(td)
        img = edit / "shot.png"
        img.write_bytes(b"png")
        r = resolve_broll_item(
            {"id": "t1", "at": "el diseno", "occurrence": 2, "offset": -0.1, "dur": 2.0, "file": "shot.png", "license": "propio"},
            1,
            edit,
            voice_words=sample,
            time_map=lambda t: t + 0.6,
        )
        assert r["start"] == 2.0 and r["end"] == 4.0 and r["isImage"] and r["warning"] is None, r
        try:
            check_overlaps([r, {**r, "id": "t2", "start": 3.5, "end": 5.0}])
            raise AssertionError("Debio detectar solape")
        except ValueError:
            pass
    print("broll.py self-test OK")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) == 2 and sys.argv[1] == "--self-test":
        self_test()
        return
    ap = argparse.ArgumentParser(description="B-roll anclado a transcripcion (*.words.json) para montaje.py")
    sub = ap.add_subparsers(dest="cmd", required=True)
    pf = sub.add_parser("find", help="Busca una frase en un *.words.json")
    pf.add_argument("words")
    pf.add_argument("phrase")
    pf.add_argument("--occurrence", type=int, default=1)
    pf.add_argument("--json", action="store_true")
    pp = sub.add_parser("prepare", help="Valida (y opcionalmente descarga) edit/broll.json")
    pp.add_argument("episode")
    pp.add_argument("--download", action="store_true")
    pp.add_argument("--json", action="store_true")
    args = ap.parse_args()
    try:
        (cmd_find if args.cmd == "find" else cmd_prepare)(args)
    except ValueError as e:
        sys.exit(f"B-roll error: {e}")


if __name__ == "__main__":
    main()
