#!/usr/bin/env python3
"""Generate full-video contact sheets (spritesheets), 1-fps intro sheets, and analysis.csv."""

from __future__ import annotations

import argparse
import csv
import json
import math
import re
import subprocess
import sys
from pathlib import Path

VIDEO_EXTS = {".mp4", ".mov", ".mkv", ".webm", ".m4v"}
FONT_PATH = Path(r"C:\Windows\Fonts\consola.ttf")


def run(cmd: list[str], capture_stderr: bool = False) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        text=True,
        encoding="utf-8",
        errors="replace",
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE if capture_stderr else subprocess.STDOUT,
        check=False,
    )


def probe_video(path: Path) -> dict:
    res = subprocess.run(
        ["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(path)],
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
        check=True,
    )
    data = json.loads(res.stdout)
    v = next((s for s in data.get("streams", []) if s.get("codec_type") == "video"), None)
    a = next((s for s in data.get("streams", []) if s.get("codec_type") == "audio"), None)
    if not v:
        raise RuntimeError(f"Sin pista de video: {path}")
    num, _, den = str(v.get("r_frame_rate", "0/1")).partition("/")
    fps = round(float(num) / float(den), 3) if float(den or 0) > 0 else 0.0
    duration = float(data["format"]["duration"])
    return {
        "width": int(v["width"]),
        "height": int(v["height"]),
        "fps": fps,
        "duration": duration,
        "has_audio": a is not None,
    }


def stamp_filter() -> str:
    if not FONT_PATH.is_file():
        return ""
    ff_font = FONT_PATH.as_posix().replace(":", r"\:")
    return (
        f",drawtext=fontfile='{ff_font}':text='%{{pts\\:hms}}':x=16:y=h-th-16:"
        "fontsize=max(16\\,h/22):fontcolor=white:box=1:boxcolor=black@0.72:boxborderw=8"
    )


def build_sheet(video: Path, out: Path, cols: int, rows: int, rate: float, tile_w: int, duration_limit: float | None = None) -> None:
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(video)]
    if duration_limit is not None:
        cmd += ["-t", f"{duration_limit:.3f}"]
    vf = f"fps={rate:.6f}{stamp_filter()},scale={tile_w}:-2,tile={cols}x{rows}:padding=6:margin=6:color=0x111315"
    cmd += ["-frames:v", "1", "-vf", vf, "-q:v", "3", str(out)]
    res = run(cmd)
    if res.returncode != 0 or not out.is_file():
        raise RuntimeError(f"ffmpeg fallo creando {out.name}: {res.stdout.strip()}")


def measure_cuts_and_audio(video: Path, has_audio: bool, scene_thr: float) -> dict:
    # ponytail: scene > 0.18 matches dimaxxing-style.md calibration; full decode may be slow on >1h videos.
    sc = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(video), "-an", "-vf", f"select='gt(scene,{scene_thr})',showinfo", "-f", "null", "-"], capture_stderr=True)
    cuts = len(re.findall(r"pts_time:\s*[\d.]+", sc.stderr))
    lufs_i = true_peak = lra = ""
    silences = 0
    if has_audio:
        au = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(video), "-vn", "-af", "ebur128=peak=true,silencedetect=n=-40dB:d=1.0", "-f", "null", "-"], capture_stderr=True)
        summary = au.stderr.split("Summary:")[-1] if "Summary:" in au.stderr else au.stderr
        mi = re.findall(r"I:\s*(-?\d+(?:\.\d+)?)\s*LUFS", summary)
        mp = re.findall(r"Peak:\s*(-?\d+(?:\.\d+)?)\s*dBFS", summary)
        ml = re.search(r"LRA:\s*(-?\d+(?:\.\d+)?)\s*LU", summary)
        if mi:
            lufs_i = mi[-1]
        if mp:
            true_peak = mp[-1]
        if ml:
            lra = ml.group(1)
        silences = len(re.findall(r"silence_start:", au.stderr))
    return {"cuts": cuts, "lufs_i": lufs_i, "true_peak_db": true_peak, "lra_lu": lra, "silences": silences}


def process_video(video: Path, out_dir: Path, tiles: int, intro_sec: float, scene_thr: float) -> dict:
    meta = probe_video(video)
    dur = max(meta["duration"], 0.5)
    is_portrait = meta["height"] > meta["width"]
    cols = 8
    rows = math.ceil(tiles / cols)
    tile_w = 270 if is_portrait else 400
    full_sheet = out_dir / f"{video.stem}_full-sheet.jpg"
    build_sheet(video, full_sheet, cols=cols, rows=rows, rate=tiles / dur, tile_w=tile_w)

    intro_dur = min(dur, intro_sec)
    intro_count = max(1, math.ceil(intro_dur))
    intro_cols = 5
    intro_rows = math.ceil(intro_count / intro_cols)
    intro_sheet = out_dir / f"{video.stem}_intro-1fps.jpg"
    build_sheet(video, intro_sheet, cols=intro_cols, rows=intro_rows, rate=1.0, tile_w=tile_w, duration_limit=intro_dur)

    m = measure_cuts_and_audio(video, meta["has_audio"], scene_thr)
    cuts_per_min = round(m["cuts"] / (dur / 60.0), 1)
    return {
        "file": video.name,
        "duration_s": round(meta["duration"], 2),
        "width": meta["width"],
        "height": meta["height"],
        "fps": meta["fps"],
        "has_audio": meta["has_audio"],
        "cuts_gt_018": m["cuts"],
        "cuts_per_min": cuts_per_min,
        "lufs_i": m["lufs_i"],
        "true_peak_db": m["true_peak_db"],
        "lra_lu": m["lra_lu"],
        "silences_ge_1s": m["silences"],
        "full_sheet": full_sheet.name,
        "intro_sheet": intro_sheet.name,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Build timestamped full-video spritesheets + analysis.csv")
    ap.add_argument("target", type=Path, help="Video file or folder containing videos")
    ap.add_argument("--out", type=Path, required=True, help="Output folder for sheets and analysis.csv")
    ap.add_argument("--tiles", type=int, default=48, help="Frames across full video (default: 48)")
    ap.add_argument("--intro-sec", type=float, default=20.0, help="Seconds for 1-fps intro sheet (default: 20)")
    ap.add_argument("--scene-thr", type=float, default=0.18, help="Scene-cut threshold (default: 0.18)")
    args = ap.parse_args()

    if not args.target.exists():
        print(f"No existe: {args.target}", file=sys.stderr)
        return 1
    videos = [args.target] if args.target.is_file() else sorted(p for p in args.target.iterdir() if p.is_file() and p.suffix.lower() in VIDEO_EXTS)
    if not videos:
        print(f"Sin videos ({', '.join(sorted(VIDEO_EXTS))}) en {args.target}", file=sys.stderr)
        return 1

    args.out.mkdir(parents=True, exist_ok=True)
    rows = []
    for v in videos:
        row = process_video(v, args.out, tiles=args.tiles, intro_sec=args.intro_sec, scene_thr=args.scene_thr)
        rows.append(row)
        print(f"OK {v.name}: {row['duration_s']}s | {row['cuts_gt_018']} cuts ({row['cuts_per_min']}/min) | LUFS={row['lufs_i'] or 'n/a'} -> {row['full_sheet']}, {row['intro_sheet']}")

    csv_path = args.out / "analysis.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    print(f"CSV -> {csv_path} ({len(rows)} videos)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
