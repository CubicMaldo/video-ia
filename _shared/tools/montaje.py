"""Pone en FilmCraft lo que haya de un episodio: video, rótulos, voz por frases, cada sonido suelto y cada subtítulo, todo editable.

Uso: python ../_shared/tools/montaje.py episodes/<ep>   ->   episodes/<ep>/edit/<ep>.fcproj (no exporta video)
Se repite en cada etapa: la primera vez crea el proyecto y después solo rellena las pistas vacías. Lo que ya tiene clips no se toca,
y lo nuevo se coloca según los cortes que el usuario haya hecho en Render y Voz. Para rehacer una pista, vaciarla en FilmCraft,
guardar y repetir. La voz puede llegar la última: se añade su pista y los sonidos ya puestos bajan donde se habla. Antes de escribir deja una copia en edit/_backups. El proyecto tiene que estar guardado y se vuelve a abrir al terminar.
Con --tramo 2263-2585 (varios, con comas) cambia solo los sonidos cuyo golpe cae en esos cuadros del video; el resto del timeline no se toca (ver TRAMO en sfx_mix.py).
Entrada en episodes/<ep>/edit/:
  montaje.json     video (el borrador limpio y, al final, el render con el mismo nombre), voz (sin ella, quitar voz, palabras y frases), palabras, sonidos, fps, cuadros, tamano, `frases`: [segundo en la toma, segundo en el video] y opcional `broll` ("broll.json" o lista)
                   sonidos: {"pista": "capa.json"} de sfx_mix.py (un clip por sonido) o {"pista": "musica.wav"} (un clip seguido)
  broll.json       opcional; clips de B-roll anclados por `at` o `startSec` (ver broll.py) en pista V2 sin audio
  rotulos.json     opcional; [[primer cuadro, último, "imagen.png"], ...] del tamaño del video, en la pista Rótulos; los que coinciden en el tiempo, en Rótulos 2
  subtitulos.txt   opcional; un golpe por línea con el texto del guion; `!` = remate; `@296 ` = altura en px
Estilo de los subtítulos en <suite>/assets/subtitulos.json, uno por canal. Ejemplo: minecraft-video-suite.
"""
import json, os, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path

import numpy as np
from fontTools.ttLib import TTFont

from broll import check_overlaps, load_broll, resolve_broll_item
from paths import load_suite_config, resolve_artcraft
from sfx_mix import tramos

CLI = resolve_artcraft("FilmCraft", cli=True)
FONT_DIRS = [Path(os.environ["LOCALAPPDATA"]) / "Microsoft/Windows/Fonts", Path(os.environ["WINDIR"]) / "Fonts"]
TICKS, VOICE_LUFS, DUCK_DB, SILENCE_DB = 254016000000, -16, -5, -42
STYLE_KEYS = {"fuentes", "color", "remate", "contorno", "tamano", "tamano_remate", "altura", "golpe"}
norm = lambda s: re.findall(r"\w+", s.lower())


def cli(project, steps=None, *args):
    if steps is None:
        cmd = [CLI, "--project", str(project), *args]
    else:
        f = tempfile.NamedTemporaryFile("w", suffix=".jsonl", delete=False, encoding="utf-8")
        f.write("\n".join(json.dumps({"id": i, "params": p}) for i, p in steps))
        f.close()
        where = ["--project", str(project), "--save"] if Path(project).exists() else ["--save-as", str(project)]
        cmd = [CLI, *where, "--compact", "run", f.name]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if steps is not None:
        os.unlink(f.name)
    if r.returncode:
        sys.exit(f"FilmCraft falló:\n{r.stdout[-1500:]}\n{r.stderr[-1500:]}")
    return r.stdout


def voice_level(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", "48000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32)
    return 20 * np.log10(np.sqrt((x[:len(x) // 480 * 480].reshape(-1, 480) ** 2).mean(1)) + 1e-7)


def lufs(path):
    out = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128=framelog=quiet", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(out.split("I:")[-1].split("LUFS")[0])


def until_cut(path, fps, frames):
    """Cuadros del medio que entran en el montaje: `cuadros` manda si el archivo es más largo."""
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)], capture_output=True, text=True, check=True).stdout
    return {"frame": min(frames, round(float(out) * fps))}


def cut_voice(phrases, db, fps, frames):
    """(cuadro inicial, segundo en la toma, cuadros). Solo recorta silencio; si se comería voz, falla."""
    clips = []
    for k, (src, at) in enumerate(phrases):
        end = phrases[k + 1][0] if k + 1 < len(phrases) else len(db) / 100
        room = (round(phrases[k + 1][1] * fps) if k + 1 < len(phrases) else frames) - round(at * fps)
        n = min(int(np.ceil((end - src) * fps)), room)
        lost = db[int((src + n / fps) * 100):int(end * 100)]
        assert not len(lost) or lost.max() < SILENCE_DB, f"la frase {k + 1} pisa la siguiente: mover su segundo en el video"
        clips.append((round(at * fps), src, n))
    return clips


def speech(clips, db, fps):
    """Tramos de habla en segundos de video; une pausas menores de 0,35 s."""
    on = sorted({int(round(f / fps * 100)) + i for f, src, n in clips for i, v in enumerate(db[int(src * 100):int((src + n / fps) * 100)]) if v > SILENCE_DB})
    spans = []
    for i in on:
        if spans and i - spans[-1][1] <= 35:
            spans[-1][1] = i
        else:
            spans.append([i, i])
    return [(a / 100, (b + 1) / 100) for a, b in spans if b - a > 5]


def duck(spans, fps):
    keys = []
    for a, b in spans:
        a, b = round(a * fps), round(b * fps)
        keys += [(max(0, a - 3), 0)][:a] + [(a, DUCK_DB), (b, DUCK_DB), (b + 4, 0)]
    assert all(x[0] < y[0] for x, y in zip(keys, keys[1:])), "puntos de volumen encimados"
    return keys


def voice_time(t, clips, fps):
    f, src, _ = [c for c in clips if c[1] - .25 <= t][-1]
    return f / fps + max(t, src) - src


def captions(lines, words, clips, spans, fps, top):
    said = [w["text"] for w in words]
    groups = []
    for line in lines:
        m = re.match(r"(?:@(\d+)\s+)?(!?)(.+)", line.strip())
        groups.append((m[3].strip(), bool(m[2]), int(m[1] or top)))
        assert groups[-1][2] >= 250, f"«{m[3]}» está a {groups[-1][2]} px: arriba de 250 lo tapa la interfaz de Shorts"
    text = [w for g in groups for w in norm(g[0])]
    assert len(text) == len(said), f"los subtítulos tienen {len(text)} palabras y la voz {len(said)}"
    odd = [(a, b) for a, b in zip(text, said) if [a] != norm(b)]
    if odd:
        print("palabras que el ASR oyó distinto (revisar la voz):", odd)

    out, i = [], 0
    for g, hit, y in groups:
        n = len(norm(g))
        out.append([g, hit, y, round(voice_time(words[i]["start"], clips, fps) * fps), round(voice_time(words[i + n - 1]["end"] - .001, clips, fps) * fps)])
        i += n
    for a, b in zip(out, out[1:] + [None]):
        quiet = min((round(e * fps) for s, e in spans if e * fps > a[3]), default=a[4]) + 6
        a[4] = min(max(a[4], b[3]) if b and b[3] - a[4] < 8 else a[4], quiet)
        assert a[4] - a[3] >= .3 * fps - .5, f"«{a[0]}» dura {a[4] - a[3]} cuadros: unirlo con el golpe vecino"
    return out


def style(suite, lines):
    path = suite / "assets/subtitulos.json"
    if not path.exists():
        sys.exit(f"falta {path}: definir el estilo del canal con sus referencias ({', '.join(sorted(STYLE_KEYS))})")
    st = json.loads(path.read_text(encoding="utf-8"))
    assert STYLE_KEYS <= set(st), f"faltan en {path}: {sorted(STYLE_KEYS - set(st))}"
    chars = {c for l in lines for c in re.sub(r"^(@\d+\s+)?!?", "", l.strip())}
    for name, face, file in st["fuentes"]:
        font = next((TTFont(d / file) for d in FONT_DIRS if (d / file).exists()), None)
        if font and {ord(c) for c in chars} <= set(font.getBestCmap()):
            return st, name, face, font
    sys.exit("ninguna fuente del estilo está instalada y tiene todos los caracteres del guion")


def fits(subs, st, font, width):
    cmap, adv, unit = font.getBestCmap(), font["hmtx"], font["head"].unitsPerEm
    for text, hit, *_ in subs:
        w = sum(adv[cmap[ord(c)]][0] for c in text) / unit * st["tamano_remate" if hit else "tamano"]
        assert w <= width * .8, f"«{text}» mide {w:.0f} px de {width}: partirlo en dos golpes"


def saved(project):
    """El proyecto guardado manda: si hay un autoguardado posterior, faltan cambios del usuario."""
    auto = max((f.stat().st_mtime for f in (project.parent / "Auto-Save").glob("*") if f.is_file()), default=0)
    assert auto <= project.stat().st_mtime + 5, "FilmCraft tiene un autoguardado más nuevo que el proyecto: guardar en FilmCraft y repetir"
    copy = project.parent / "_backups" / f"{project.stem}_{time.strftime('%Y%m%d-%H%M%S')}.fcproj"
    copy.parent.mkdir(exist_ok=True)
    shutil.copy2(project, copy)


def items(project):
    """Archivos del panel Proyecto, también dentro de carpetas: nombre -> id."""
    out, stack = {}, [json.loads(cli(project, None, "inspect", "project"))["root"]]
    while stack:
        node = stack.pop()
        stack += node.get("children", [])
        if "item" in node:
            out[node["name"]] = node["item"]
    return out


def bring(project, folder, files):
    """Importa los archivos que falten; `folder` los agrupa en una carpeta del panel Proyecto."""
    have, new = items(project), {}
    for f in files:
        assert new.get(f.name, f) == f, f"dos archivos distintos se llaman {f.name}"
        if f.name not in have:
            new[f.name] = f
    if not new:
        return
    where = {}
    if folder:
        cli(project, [("file.newBin", {"name": folder})])
        root = json.loads(cli(project, None, "inspect", "project"))["root"]["children"]
        where = {"bin": next(c["id"] for c in root if c["name"] == folder and "item" not in c)}
    cli(project, [("file.import", {"paths": [f.as_posix() for f in new.values()], **where})])


def key(clip, effect, param, value, at):
    return ("effects.setParam", {"clip": clip, "effect": effect, "param": param, "value": value, "time": at, "keyframe": True})


def moved(sounds, pieces, total):
    """Cada sonido sigue al cuadro de su golpe a través de los cortes del render: (archivo, cuadro, cuadro de la fuente, cuadros, golpe)."""
    out, lost, last = [], [], max(pieces, key=lambda p: p[1])
    for c in sounds:
        hit = c["cuadro"] - 1
        at = next((start + hit - src for start, src, n in pieces if src <= hit < src + n), None)
        if at is None and last[1] + last[2] <= hit and last[0] + c["desde"] - last[1] < total == last[0] + last[2]:
            at = last[0] + hit - last[1]
        if at is None:
            lost.append(Path(c["archivo"]).stem)
            continue
        first = at - (hit - c["desde"])
        skip = max(0, -first)
        out.append((c["archivo"], first + skip, skip, min(c["cuadros"] - skip, total - first - skip), at))
    if lost:
        print("sonidos cuyo cuadro ya no está en el render, sin poner:", ", ".join(lost))
    return sorted(out, key=lambda x: x[1])


def lanes(sounds):
    """Reparte los sonidos en las pistas justas para que no se encimen."""
    rows = []
    for s in sounds:
        row = next((r for r in rows if r[-1][1] + r[-1][3] <= s[1]), None)
        if row is None:
            rows.append(row := [])
        row.append(s)
    return rows


def redo(project, name, path, tracks, pieces, total, level, tramo, look_at):
    """Cambia en el timeline los sonidos de una capa cuyo golpe cae en `tramo` por los que hay ahora en su json; los demás clips no se mueven."""
    hit = lambda f: any(a <= f <= b for a, b in tramo)
    inside = lambda file: hit(int(re.match(re.escape(path.stem) + r"_(\d{4})_", file)[1]))
    of_layer = lambda file: re.match(re.escape(path.stem) + r"_\d{4}_", file)
    mine = [t for n, t in tracks.items() if re.fullmatch(re.escape(name) + r"( \d+)?", n)]
    assert not any(c["name"] == name for t in mine for c in t["items"]), f"los sonidos de {name} están anidados: deshacer el anidado en FilmCraft antes de rehacer un tramo"
    old = [c["clip"] for t in mine for c in t["items"] if of_layer(c["name"]) and inside(c["name"])]
    if old:
        cli(project, [("timeline.delete", {"clips": old, "ripple": False})])
    gone = [i for file, i in items(project).items() if of_layer(file) and inside(file)]
    if gone:
        cli(project, [("project.delete", {"items": gone})])
    new = moved([c for c in json.loads(path.read_text(encoding="utf-8")) if hit(c["cuadro"])], pieces, total)
    now = {t["id"]: t for t in look_at()["audio"]}
    busy = [[(c["startFrame"], c["endFrame"]) for c in now[t["id"]]["items"]] for t in mine]
    rows = [[] for _ in mine]
    for s in new:
        k = next((k for k, b in enumerate(busy) if all(s[1] + s[3] <= x or y <= s[1] for x, y in b)), None)
        if k is None:
            k = len(busy)
            busy.append([])
            rows.append([])
        busy[k].append((s[1], s[1] + s[3]))
        rows[k].append(s)
    if len(rows) > len(mine):
        cli(project, [("sequence.addTracks", {"video": 0, "audio": len(rows) - len(mine)})])
        extra = look_at()["audio"][len(mine) - len(rows):]
        cli(project, [("timeline.setTrack", {"track": t["id"], "name": f"{name} {k}"}) for k, t in enumerate(extra, len(mine) + 1)])
        mine += extra
    root = json.loads(cli(project, None, "inspect", "project"))["root"]["children"]
    where = next(({"bin": c["id"]} for c in root if c["name"] == name and "item" not in c), {})
    cli(project, [("file.import", {"paths": [(project.parent / s[0]).as_posix() for s in new], **where})])
    found = items(project)
    cli(project, [("timeline.place", {"item": found[Path(f).name], "track": t["id"], "frame": at, "sourceIn": {"frame": src}, "duration": {"frame": n}}) for t, row in zip(mine, rows) for f, at, src, n, _ in row])
    got = {c["name"]: c for t in look_at()["audio"] for c in t["items"]}
    assert all((got[Path(f).name]["startFrame"], got[Path(f).name]["durationFrames"]) == (at, n) for f, at, _, n, _ in new), f"FilmCraft colocó los sonidos de {name} en otro sitio"
    steps = [("clip.audioGain", {"clips": [got[Path(x[0]).name]["clip"]], "mode": "set", "db": round(level(x[4]), 1)}) for x in new if level(x[4])]
    if steps:
        cli(project, steps)
    return f"{name}: {len(old)} clips fuera y {len(new)} puestos en {", ".join(f"{a}-{b}" for a, b in tramo)}"


def label_tracks(labels, fps):
    """Rótulos por pista: los que coinciden en el tiempo (corazones y un texto) van en «Rótulos 2», «Rótulos 3»…"""
    rows = lanes([(f, a - 1, 0, b - a + 1) for a, b, f in sorted(labels)])
    return {"Rótulos" if k == 1 else f"Rótulos {k}": [{"id": f"rotulo-{k}-{i}", "file": f, "startSec": at / fps, "dur": n / fps, "fit": "none", "license": "propio"} for i, (f, at, _, n) in enumerate(row, 1)] for k, row in enumerate(rows, 1)}


def main(ep, tramo=None):
    ep = Path(ep).resolve()
    edit = ep / "edit"
    cfg = json.loads((edit / "montaje.json").read_text(encoding="utf-8-sig"))
    suite_cfg = load_suite_config(ep)
    default_fps = int(suite_cfg.get("fps", 30))
    default_size = [int(suite_cfg.get("width", 1080)), int(suite_cfg.get("height", 1920))]
    out, fps = edit / f"{ep.name}.fcproj", cfg.get("fps", default_fps)
    video, voice = ((edit / cfg[k]).resolve() if cfg.get(k) else None for k in ("video", "voz"))
    layers = {n: edit / f for n, f in cfg["sonidos"].items() if (edit / f).exists()}
    media = [p for p in (video, voice) if p]
    for p in media:
        assert p.exists(), f"falta {p}"
    text = edit / "subtitulos.txt"
    lines = [l for l in text.read_text(encoding="utf-8").splitlines() if l.strip()] if text.exists() else []
    assert voice or not lines, "los subtítulos siguen a la voz y este episodio no tiene"
    width, height = cfg.get("tamano", default_size)
    broll_raw = cfg.get("broll")
    broll_src = load_broll(edit / broll_raw) if isinstance(broll_raw, str) else (broll_raw or [])
    labels = edit / "rotulos.json"
    labels = json.loads(labels.read_text(encoding="utf-8")) if labels.exists() else []
    images = {"B-roll": broll_src} | label_tracks(labels, fps)
    T = lambda f: f * TICKS // fps
    look_at = lambda: json.loads(cli(out, None, "inspect", "sequence"))
    done = []

    if out.exists():
        saved(out)
    else:
        names = ["Render", *(n for n, src in images.items() if src), "Subtítulos"]
        first = "Voz" if voice else next(iter(cfg["sonidos"]))
        cli(out, [("file.newProject", {"name": ep.name}),
                  ("file.newSequence", {"name": ep.name, "width": width, "height": height, "fps": fps, "sampleRate": 48000, "video": len(names), "audio": 1, "mix": "Stereo"}),
                  ("file.import", {"paths": [p.as_posix() for p in media]})])
        cli(out, [("timeline.place", {"item": items(out)[video.name], "track": "V1", "frame": 0, "duration": until_cut(video, fps, cfg["cuadros"]), "audio": False}),
                  *(("timeline.setTrack", {"track": f"V{k}", "name": n}) for k, n in enumerate(names, 1)), ("timeline.setTrack", {"track": "A1", "name": first})])
        done.append("proyecto nuevo con el render")

    seq = look_at()
    tracks = {t["name"]: t for t in seq["video"] + seq["audio"]}
    late = bool(voice) and "Voz" not in tracks and voice.name not in items(out)
    if late:
        bring(out, None, [voice])
        cli(out, [("sequence.addTracks", {"video": 0, "audio": 1})])
        cli(out, [("timeline.setTrack", {"track": look_at()["audio"][-1]["id"], "name": "Voz"})])
        tracks["Voz"] = look_at()["audio"][-1]
    assert {"Render"} | ({"Voz"} if voice else set()) <= set(tracks), "el proyecto no tiene las pistas Render y Voz"
    pieces = [(i["startFrame"], round(i["sourceIn"] * fps / TICKS), i["durationFrames"]) for i in tracks["Render"]["items"] if i["name"] == video.name]
    total = max(a + n for a, _, n in pieces)
    gain = round(VOICE_LUFS - lufs(voice), 1) if voice else 0
    db = voice_level(voice) + gain if voice else np.empty(0)

    if voice and not tracks["Voz"]["items"]:
        clips = cut_voice(cfg["frases"], db, fps, total)
        item = items(out)[voice.name]
        cli(out, [("timeline.place", {"item": item, "track": tracks["Voz"]["id"], "frame": f, "sourceIn": {"seconds": s}, "duration": {"frame": n}}) for f, s, n in clips])
        tracks["Voz"] = next(t for t in look_at()["audio"] if t["name"] == "Voz")
        cli(out, [("clip.audioGain", {"clips": [c["clip"] for c in tracks["Voz"]["items"]], "mode": "set", "db": gain})])
        done.append(f"{len(clips)} cortes de voz a {gain:+} dB")
    clips = sorted((i["startFrame"], i["sourceIn"] / TICKS, i["durationFrames"]) for i in tracks["Voz"]["items"] if i["name"] == voice.name) if voice else []
    spans = speech(clips, db, fps)
    words = json.loads((edit / cfg["palabras"]).read_text(encoding="utf-8-sig"))["words"] if lines or any(it.get("at") for it in broll_src) else None

    for layer, src in images.items():
        if not src or layer not in tracks or tracks[layer]["items"]:
            continue
        try:
            broll = check_overlaps([resolve_broll_item(it, i, edit, words, lambda t: voice_time(t, clips, fps)) for i, it in enumerate(src, 1)])
        except ValueError as e:
            raise AssertionError(str(e)) from e
        for b in broll:
            if b["warning"]:
                print("AVISO:", b["warning"])
            b["frame"], b["frames"] = round(b["start"] * fps), max(1, round(b["dur"] * fps))
            assert b["frame"] + b["frames"] <= total, f"{layer}: {b['id']} pasa del final ({b['frame'] + b['frames']} > {total} cuadros)"
        bring(out, None, [b["file"] for b in broll])
        found, steps = items(out), []
        for b in broll:
            place = {"item": found[b["file"].name], "track": tracks[layer]["id"], "frame": b["frame"], "duration": {"frame": b["frames"]}, "audio": False}
            steps.append(("timeline.place", place if b["isImage"] else place | {"sourceIn": {"seconds": b["sourceStart"]}}))
        cli(out, steps)
        placed = sorted(next(t for t in look_at()["video"] if t["name"] == layer)["items"], key=lambda x: x["startFrame"])
        fit = {"fill": "clip.fillFrame", "fit": "clip.fitToFrame"}
        steps = [(fit[b["fit"]], {"clips": [c["clip"]]}) for c, b in zip(placed, broll) if b["fit"] in fit]
        if steps:
            cli(out, steps)
        done.append(f"{len(broll)} clips en {layer}")

    if lines and "Subtítulos" in tracks and not tracks["Subtítulos"]["items"]:
        st, font, face, ttf = style(edit.parents[2], lines)
        subs = captions(lines, words, clips, spans, fps, st["altura"])
        fits(subs, st, ttf, width)
        n = [t["name"] for t in seq["video"]].index("Subtítulos")
        cli(out, [("graphics.newText", {"text": g, "position": [width / 2, y], "size": st["tamano_remate" if hit else "tamano"], "font": font, "fontStyle": face, "seconds": (b - a) / fps, "track": n, "time": T(a), "newClip": True}) for g, hit, y, a, b in subs])
        texts = look_at()["video"][n]["items"]
        assert [(t["name"], t["startFrame"], t["endFrame"]) for t in texts] == [(g, a, b) for g, _, _, a, b in subs], "FilmCraft colocó los subtítulos en otro sitio"
        hits = [t for t, x in zip(texts, subs) if x[1]]
        look = {"align": "center", "fill_color": st["color"], "stroke": bool(st["contorno"]), "stroke_width": 9, "shadow": bool(st["contorno"]), "shadow_blur": 0, "shadow_distance": 9, "shadow_opacity": 100, "shadow_angle": 135}
        steps = [("graphics.set", {"clips": [t["clip"] for t in texts], "layer": 0, "props": look | ({"stroke_color": st["contorno"]} if st["contorno"] else {})})]
        if hits:
            steps.append(("graphics.set", {"clips": [t["clip"] for t in hits], "layer": 0, "props": {"fill_color": st["remate"]}}))
        steps += [key(t["clip"], "graphic_text", "scale", v, t["start"] + T(f)) for t in hits if st["golpe"] for f, v in ((0, 78), (4, 100))]
        cli(out, steps)
        done.append(f"{len(subs)} subtítulos en {font}")

    ramp = duck(spans, fps)
    level = lambda f: float(np.interp(f, [x for x, _ in ramp], [y for _, y in ramp])) if ramp else 0.0
    for name, path in layers.items():
        mine = [t for n, t in tracks.items() if re.fullmatch(re.escape(name) + r"( \d+)?", n)]
        loose = path.suffix == ".json"
        placed = [c for t in mine for c in t["items"]]
        if tramo and placed:
            done.append(redo(out, name, path, tracks, pieces, total, level, tramo, look_at))
            continue
        if placed and late:
            lead = {Path(c["archivo"]).name: c["cuadro"] - 1 - c["desde"] for c in json.loads(path.read_text(encoding="utf-8"))} if loose else {}
            hits = [(c, level(c["startFrame"] - round(c["sourceIn"] * fps / TICKS) + lead[c["name"]])) for c in placed if c["name"] in lead]
            steps = [("clip.audioGain", {"clips": [c["clip"]], "mode": "set", "db": round(c["gainDb"] + db_, 1)}) for c, db_ in hits if db_]
            steps += [key(c["clip"], "volume", "level", v, T(f)) for c in placed if not loose for f, v in ramp if c["startFrame"] <= f < c["endFrame"]]
            if steps:
                cli(out, steps)
            done.append(f"{name}: volumen ajustado a la voz")
        if placed:
            continue
        sounds = moved(json.loads(path.read_text(encoding="utf-8")), pieces, total) if loose else [(path.name, 0, 0, until_cut(path, fps, total)["frame"], 0)]
        rows = lanes(sounds)
        bring(out, name if loose else None, [edit / x[0] for x in sounds])
        if len(rows) > len(mine):
            cli(out, [("sequence.addTracks", {"video": 0, "audio": len(rows) - len(mine)})])
            new = look_at()["audio"][len(mine) - len(rows):]
            cli(out, [("timeline.setTrack", {"track": t["id"], "name": name if k == 1 else f"{name} {k}"}) for k, t in enumerate(new, len(mine) + 1)])
            mine += new
        found = items(out)
        cli(out, [("timeline.place", {"item": found[Path(f).name], "track": t["id"], "frame": at, "sourceIn": {"frame": src}, "duration": {"frame": n}}) for t, row in zip(mine, rows) for f, at, src, n, _ in row])
        now = {t["id"]: t["items"] for t in look_at()["audio"]}
        steps = []
        for t, row in zip(mine, rows):
            got = sorted(now[t["id"]], key=lambda x: x["startFrame"])
            assert [(c["name"], c["startFrame"], c["durationFrames"]) for c in got] == [(Path(f).name, at, n) for f, at, _, n, _ in row], f"FilmCraft colocó los sonidos de {name} en otro sitio"
            if loose:
                steps += [("clip.audioGain", {"clips": [c["clip"]], "mode": "set", "db": round(level(x[4]), 1)}) for c, x in zip(got, row)]
            else:
                steps += [key(got[0]["clip"], "volume", "level", v, T(f)) for f, v in ramp]
        cli(out, steps)
        done.append(f"{name}: {len(sounds)} clips en {len(rows)} pistas")
    print(f"{out}\n{total} cuadros. " + ("; ".join(done) if done else "Nada que añadir: todas las pistas tienen contenido") + ". Sin exportar.")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        main(sys.argv[1], tramos(sys.argv[3]) if sys.argv[2:3] == ["--tramo"] else None)
    except AssertionError as e:
        sys.exit(f"No se armó el montaje: {e}")
