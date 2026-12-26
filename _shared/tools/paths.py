"""Resolución centralizada de binarios (Blender 4.5 / ArtCraft) y configuración suite.json."""

from __future__ import annotations

import json
import os
import re
import shutil
from pathlib import Path


def _parse_version(name: str) -> tuple[int, ...]:
    m = re.search(r"(\d+(?:\.\d+)+)", name)
    if not m:
        return (0,)
    return tuple(int(p) for p in m.group(1).split("."))


def resolve_blender(preferred_prefix: str = "4.5") -> str:
    """Devuelve ruta a blender.exe prefiriendo BLENDER env var y luego la mayor 4.5.x instalada."""
    env_bin = os.environ.get("BLENDER")
    if env_bin and Path(env_bin).is_file():
        return env_bin

    roots = [
        Path(os.environ.get("LOCALAPPDATA", "")) / "Programs" / "Blender Foundation",
        Path(r"C:\Program Files\Blender Foundation"),
    ]
    candidates: list[tuple[bool, tuple[int, ...], str]] = []
    for root in roots:
        if not root.is_dir():
            continue
        for exe in root.glob("*/blender.exe"):
            folder = exe.parent.name
            candidates.append((preferred_prefix in folder, _parse_version(folder), str(exe)))
    if candidates:
        candidates.sort(reverse=True)
        return candidates[0][2]

    found = shutil.which("blender")
    if found:
        return found
    return str(roots[0] / "blender-4.5.18-windows-x64" / "blender.exe")


def resolve_artcraft(app: str, *, cli: bool = True) -> str:
    """Devuelve ruta a EffectCraft / FigCraft / FilmCraft (.exe o -cli.exe)."""
    base = Path(os.environ.get("ARTCRAFT_DIR") or r"C:\Program Files\ArtCraft")
    exe = f"{app.lower()}-cli.exe" if cli else f"{app.lower()}.exe"
    return str(base / app / exe)


def load_suite_config(start_path: str | Path) -> dict:
    """Busca suite.json hacia arriba desde start_path y devuelve su diccionario (o {})."""
    cur = Path(start_path).resolve()
    if cur.is_file():
        cur = cur.parent
    for directory in (cur, *cur.parents):
        cfg = directory / "suite.json"
        if cfg.is_file():
            return json.loads(cfg.read_text(encoding="utf-8"))
    return {}
