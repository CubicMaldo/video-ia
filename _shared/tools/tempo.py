#!/usr/bin/env python3
"""Locate long quiet passages and visual accents for an editorial second pass.

Adapted from Leonxlnx/cinetic (MIT License) as a self-contained local tool using
ffprobe + ffmpeg + numpy (no extra dependencies).

Usage:
    python _shared/tools/tempo.py path/to/video.mp4 [--out pace.json] [--tail 1.2] [--window 1.4]

Compares frames 200 ms apart sampled at 10 Hz (192 px max side). Differences say
where to look (tramos dormidos que freezedetect no atrapa), not whether a shot is good.
"""

from __future__ import annotations

import argparse
import json
import math
import subprocess
import sys
from collections import deque
from pathlib import Path

import numpy as np


def _probe(path: Path) -> tuple[int, int, float, float]:
    res = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-select_streams",
            "v:0",
            "-show_entries",
            "stream=width,height,r_frame_rate:format=duration",
            "-of",
            "json",
            str(path),
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=True,
    )
    data = json.loads(res.stdout)
    st = data["streams"][0]
    w, h = int(st["width"]), int(st["height"])
    num, _, den = str(st.get("r_frame_rate", "30/1")).partition("/")
    fps = float(num) / float(den) if float(den or 0) > 0 else 30.0
    dur = float(data["format"]["duration"])
    return w, h, fps, dur


def _measure(one: np.ndarray, two: np.ndarray) -> list[float]:
    # Ignore small code-value changes due to film grain / compression noise.
    changed = np.max(np.abs(one.astype(np.int16) - two.astype(np.int16)), axis=-1) > 16
    h, w = changed.shape
    inside = changed[h // 4 : h - h // 4, w // 4 : w - w // 4]
    outer = (changed.sum() - inside.sum()) / max(1, changed.size - inside.size)
    return [round(float(x), 5) for x in (changed.mean(), inside.mean(), outer)]


def _stream_samples(path: Path, size: tuple[int, int], fps: float) -> list[dict]:
    sw, sh = size
    cmd = [
        "ffmpeg",
        "-hide_banner",
        "-loglevel",
        "error",
        "-i",
        str(path),
        "-an",
        "-vf",
        f"fps=10,scale={sw}:{sh}:flags=area",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgb24",
        "-",
    ]
    frame_bytes = sw * sh * 3
    history: deque[tuple[float, np.ndarray]] = deque(maxlen=3)
    rows: list[dict] = []
    idx = 0
    with subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE) as proc:
        assert proc.stdout is not None
        while True:
            buf = proc.stdout.read(frame_bytes)
            if len(buf) < frame_bytes:
                break
            t = round(idx * 0.1, 1)
            pic = np.frombuffer(buf, dtype=np.uint8).reshape((sh, sw, 3))
            history.append((t, pic))
            if len(history) == 3:
                old_t, old_pic = history[0]
                area, core, outer = _measure(old_pic, pic)
                rows.append(
                    dict(
                        t=t,
                        frame=int(round(t * fps)),
                        previous=int(round(old_t * fps)),
                        area=area,
                        center=core,
                        outside=outer,
                    )
                )
            idx += 1
        stderr = proc.stderr.read().decode("utf-8", errors="replace") if proc.stderr else ""
        code = proc.wait()
    if code != 0:
        raise RuntimeError(f"ffmpeg fallo leyendo {path.name}: {stderr.strip()}")
    return rows


def summarize(rows: list[dict], duration: float, *, tail: float = 1.2, window: float = 1.4) -> dict:
    if not (
        math.isfinite(duration)
        and duration > 0
        and math.isfinite(tail)
        and 0 <= tail < duration
        and 0.4 <= window <= 30
    ):
        raise ValueError("Use 0 <= tail < duration and window in [0.4, 30].")
    body = [r for r in rows if r["t"] < duration - tail - 1e-8]
    if not body:
        raise ValueError("Need more than 200 ms of picture after subtracting --tail.")
    area = np.array([r["area"] for r in body])
    center = np.array([r["center"] for r in body])
    outside = np.array([r["outside"] for r in body])
    n = len(area)

    def passage(lo: int, hi: int) -> dict:
        return dict(
            start=round(max(0.0, body[lo]["t"] - 0.2), 1),
            end=body[hi - 1]["t"],
            first=body[lo]["previous"],
            last=body[hi - 1]["frame"],
            mean_area=round(float(area[lo:hi].mean()), 5),
            peak_area=round(float(area[lo:hi].max()), 5),
        )

    # Sustained low-activity stretches (what freezedetect misses when a clock/drift moves).
    quiet = (area < 0.035) & (center < 0.085)
    if n > 2:
        quiet[1:-1] |= quiet[:-2] & quiet[2:] & (area[1:-1] < 0.065)
    ends = np.flatnonzero(np.diff(np.r_[False, quiet, False]))
    spans = [(int(a), int(b)) for a, b in ends.reshape(-1, 2) if int(b) - int(a) >= 9]
    lulls = [passage(a, b) for a, b in sorted(spans, key=lambda x: x[0] - x[1])]

    width = min(n, max(1, round(10 * window) - 1))
    costs = np.convolve(0.72 * area + 0.28 * center, np.ones(width) / width, "valid")
    edits: list[int] = []
    for j in np.argsort(costs, kind="stable"):
        ji = int(j)
        if all(abs(ji - k) >= width + 1 for k in edits):
            edits.append(ji)
        if len(edits) == 3:
            break

    med = lambda x: round(float(np.median(x)), 5)
    return dict(
        body_seconds=round(duration - tail, 4),
        tail_ignored=tail,
        median_area=med(area),
        median_center=med(center),
        median_outside=med(outside),
        localized_fraction=round(float(np.mean(area < 0.01)), 5),
        broad_fraction=round(float(np.mean(area >= 0.08)), 5),
        quiet_runs=lulls,
        inspect=[passage(i, i + width) for i in edits],
        strongest=passage(int(costs.argmax()), int(costs.argmax()) + width),
    )


def analyze(path: Path, *, tail: float = 1.2, window: float = 1.4) -> dict:
    path = path.resolve(strict=True)
    w, h, fps, dur = _probe(path)
    # Even dimensions for clean ffmpeg rawvideo scaling.
    sw = max(2, int(round(w * 192 / max(w, h))) & ~1)
    sh = max(2, int(round(h * 192 / max(w, h))) & ~1)
    rows = _stream_samples(path, (sw, sh), fps)
    report = summarize(rows, dur, tail=tail, window=window)
    return dict(
        file=path.name,
        seconds=round(dur, 3),
        fps=round(fps, 3),
        preview=[sw, sh],
        **report,
        samples=rows,
    )


def main() -> int:
    ap = argparse.ArgumentParser(description="Detect quiet visual passages and strongest beats in a video.")
    ap.add_argument("files", nargs="+", type=Path)
    ap.add_argument("--out", type=Path, help="Output JSON path (overwrites if exists).")
    ap.add_argument("--tail", type=float, default=1.2, help="Final hold seconds excluded from analysis (default: 1.2).")
    ap.add_argument("--window", type=float, default=1.4, help="Review window seconds (default: 1.4).")
    args = ap.parse_args()

    data = []
    for f in args.files:
        r = analyze(f, tail=args.tail, window=args.window)
        data.append(r)
        print(f"{r['file']} ({r['seconds']:.2f}s @ {r['fps']:g} fps, last {args.tail:g}s excluded)")
        print(
            f"  median changed area {r['median_area']:.1%} | "
            f"<1% in {r['localized_fraction']:.1%} | >=8% in {r['broad_fraction']:.1%}"
        )
        for label, spans in (
            ("quiet", r["quiet_runs"][:4]),
            ("inspect", r["inspect"][:2]),
            ("strong", [r["strongest"]]),
        ):
            for s in spans:
                print(
                    f"  {label:7} {s['start']:5.1f}-{s['end']:5.1f}s "
                    f"(frames {s['first']}-{s['last']}) mean {s['mean_area']:.1%} peak {s['peak_area']:.1%}"
                )
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(data, indent=2), encoding="utf-8")
        print(f"JSON -> {args.out}")
    print("Inspect flagged passages muted alongside your strongest stretch.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
