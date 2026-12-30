"""Mezcla de sonidos por cuadro, en capas separadas: primero los del mundo del video, después los externos.

En episodes/<ep>/edit/sfx_mundo.py:
    sys.path.insert(0, "<ruta a _shared/tools>")
    from sfx_mix import World
    m = World(__file__, frames=960, fps=24); cue, steps = m.cue, m.steps
    cue(12, "puerta", -7)
    m.render()
render() deja dos cosas: <capa>.json con un WAV por sonido en edit/clips/ (lo que montaje.py pone suelto en el timeline)
y <capa>.wav con la mezcla, solo para comparar.
Para rehacer un tramo sin tocar los demás clips: TRAMO=2263-2585 en el entorno al correr la capa, y después montaje.py --tramo 2263-2585. Varios, con comas: 600-600,2263-2585.
External toma los sonidos de _shared/assets/sfx (sfx-find.mjs --free) y falla si alguno no es de uso libre.
Para proyectos HyperFrames se usa motion/cues.json con sfx-cues.mjs, no esto.
Ejemplo completo: minecraft-video-suite/episodes/test-1.0-mc/edit.
"""
import glob, json, os, random, re, subprocess
from concurrent.futures import ThreadPoolExecutor

import numpy as np

SR = 48000
HILOS = os.cpu_count()
LIB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../assets/sfx")


def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).astype(np.float64)
    on = np.flatnonzero(np.abs(x) > np.abs(x).max() * .06)[0]
    x = x[max(0, on - int(.002 * SR)):]
    w = int(.05 * SR)
    p = np.convolve(x ** 2, np.ones(w) / w, "same")
    return x / np.sqrt(p.max())


def resample(x, a, b):
    n = int(len(x) / ((a + b) / 2))
    r = np.cumsum(np.linspace(a, b, n))
    return np.interp(r[r < len(x) - 1], np.arange(len(x)), x)


def fft_size(n):
    """Menor tamaño 2^a·3^b·5^c que cubre n: con otros tamaños la FFT tarda varias veces más."""
    return min(m << max(0, (-(-n // m) - 1).bit_length()) for m in (3 ** b * 5 ** c for b in range(4) for c in range(3)))


def room(wet):
    n = int(1.1 * SR)
    g = np.random.default_rng(1)
    ir = g.standard_normal((n, 2)) * np.exp(-np.arange(n) / SR * 6.5)[:, None]
    ir[:int(.012 * SR)] = 0
    ir /= np.sqrt((ir ** 2).sum(0))
    size = fft_size(len(wet) + n)
    return np.fft.irfft(np.fft.rfft(wet, size, 0) * np.fft.rfft(ir, size, 0), size, 0)


def write(x, out):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "aresample=192000,alimiter=limit=0.75:level=false:latency=true,aresample=48000", "-c:a", "pcm_s24le", out], input=x.tobytes(), check=True)


def tramos(text):
    """«600-600,2263-2585» -> [(600, 600), (2263, 2585)]"""
    return [tuple(map(int, t.split("-"))) for t in text.split(",")]


def split(sounds, out, fps, tramo=None):
    """Un WAV por sonido, alineado a cuadro entero, y <capa>.json: archivo, cuadro del golpe y cuadro (desde 0) donde empieza el archivo.
    Con `tramo` = [(primero, último), …] solo escribe los sonidos cuyo golpe cae ahí y conserva los demás clips del <capa>.json anterior."""
    base, layer = os.path.dirname(out), os.path.splitext(os.path.basename(out))[0]
    os.makedirs(f"{base}/clips/{layer}", exist_ok=True)
    step, seen, files = SR // fps, {}, []
    for c, *_ in sounds:
        event = re.sub(r"(_[0-9a-f]{8})?(\.(mp3|wav|ogg|flac))?$", "", os.path.basename(c["event"]))
        name = f"{c['f']:04}_{event}"
        seen[name] = seen.get(name, 0) + 1
        files.append(f"clips/{layer}/{layer}_{name}{'_' + str(seen[name]) if seen[name] > 1 else ''}.wav")

    kept, todo = [], list(zip(sounds, files))
    if tramo:
        inside = lambda f: any(a <= f <= b for a, b in tramo)
        with open(f"{base}/{layer}.json", encoding="utf-8") as f:
            kept = [i for i in json.load(f) if not inside(i["cuadro"]) and i["archivo"] in files]
        todo = [(s, f) for s, f in todo if inside(s[0]["f"])]

    def clip(sound, file):
        c, st, i = sound
        if c["room"]:
            st = np.concatenate([st, np.zeros((int(1.1 * SR), 2))]) + room(st * c["room"])[:len(st) + int(1.1 * SR)]
        if i < 0:
            st, i = st[-i:], 0
        first = i // step
        st = np.concatenate([np.zeros((i - first * step, 2)), st])
        st = st[:np.flatnonzero(np.abs(st).max(1) > 10 ** (-70 / 20))[-1] + 1]
        n = -(-len(st) // step)
        write(np.concatenate([st, np.zeros((n * step - len(st), 2))]), f"{base}/{file}")
        return {"archivo": file, "cuadro": c["f"], "desde": first, "cuadros": n}

    with ThreadPoolExecutor(HILOS) as pool:
        items = sorted(kept + list(pool.map(clip, *zip(*todo))), key=lambda i: i["cuadro"])
    with open(f"{base}/{layer}.json", "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=1)


def render(cues, find, out, fps, frames):
    """find: evento -> archivos; con `pre` en el sonido, su pico cae en el cuadro y se conservan `pre` segundos antes."""
    total = int(frames / fps * SR)
    dry, wet = np.zeros((total + 4 * SR, 2)), np.zeros((total + 4 * SR, 2))
    last, pick, sounds = {}, random.Random(3), []
    files = {ev: find(ev) for ev in dict.fromkeys(c["event"] for c in cues)}
    lost = [ev for ev, fs in files.items() if not fs]
    assert not lost, f"falta {lost}"
    paths = list(dict.fromkeys(p for fs in files.values() for p in fs))
    with ThreadPoolExecutor(HILOS) as pool:
        ready = dict(zip(paths, pool.map(load, paths)))
    bank = {ev: [ready[p] for p in fs] for ev, fs in files.items()}
    for c in cues:
        ev = c["event"]
        opts = [i for i in range(len(bank[ev])) if i != last.get(ev)] or [0]
        last[ev] = pick.choice(opts)
        x = resample(bank[ev][last[ev]], c["pitch"], c["to"] or c["pitch"])
        lead = 0
        if "pre" in c:
            w = int(.02 * SR)
            top = int(np.argmax(np.convolve(x ** 2, np.ones(w) / w, "same")))
            lead = min(top, int(c["pre"] * SR))
            x = x[top - lead:].copy()
            k = max(1, lead // 3)
            x[:k] *= np.linspace(0, 1, k)
        if c["cut"]:
            x = x[:int(c["cut"] * SR)].copy()
            k = min(len(x), int(c["fade"] * SR))
            x[-k:] *= np.linspace(1, 0, k)
        if "entra" in c:
            assert len(x) == int(c["cut"] * SR), f"{ev} dura {len(x) / SR:.1f} s y el fondo pide {c['cut']:.1f}"
            k = max(1, int(c["entra"] * SR))
            x[:k] *= np.linspace(0, 1, k)
        x = x * 10 ** ((c["db"] - 8) / 20)
        a = (c["pan"] + 1) * np.pi / 4
        st = np.stack([x * np.cos(a), x * np.sin(a)], 1) * 1.2
        i = int((c["f"] - 1) / fps * SR) - lead
        st = st[:len(dry) - i]
        sounds.append((c, st, i))
        dry[i:i + len(st)] += st
        wet[i:i + len(st)] += st * c["room"]
    mix = (dry + room(wet)[:len(wet)])[:total]
    mix[-int(.004 * SR):] *= np.linspace(1, 0, int(.004 * SR))[:, None]
    write(mix, out)
    tramo = os.environ.get("TRAMO")
    split(sounds, out, fps, tramos(tramo) if tramo else None)
    print(len(cues), "sonidos de", len(bank), "eventos")


class Layer:
    name = None

    def __init__(self, script, frames, fps=24):
        self.here, self.frames, self.fps, self.cues = os.path.dirname(os.path.abspath(script)), frames, fps, []

    def add(self, **c):
        assert 1 <= c["f"] <= self.frames, f"cuadro fuera del video: {c}"
        self.cues.append(c)

    def render(self):
        render(self.cues, self.find, f"{self.here}/{self.name}", self.fps, self.frames)


class World(Layer):
    """Sonidos propios del mundo del video: edit/sfx/<evento>*.wav. Un nicho con otra carpeta redefine name y find."""
    name = "sfx-mundo.wav"

    def find(self, ev):
        return sorted(glob.glob(f"{self.here}/sfx/{ev}*.wav"))

    def cue(self, f, event, db=-12, pan=0.0, pitch=1.0, room=0.0, cut=None, fade=.03, to=None):
        """f: cuadro donde suena el ataque; db: nivel; pan: -1 a 1; pitch: 1 = original; to: pitch final;
        room: envío a la sala; cut: duración máxima en s."""
        self.add(f=f, event=event, db=db, pan=pan, pitch=pitch, room=room, cut=cut, fade=fade, to=to)

    def steps(self, frames, event, db=-20, pan=0.0, pan2=None, db2=None, **k):
        """Pisadas: una por cuadro de contacto, con nivel y posición que avanzan."""
        n = max(1, len(frames) - 1)
        for i, f in enumerate(frames):
            self.cue(f, event, db + ((db2 if db2 is not None else db) - db) * i / n, pan + ((pan2 if pan2 is not None else pan) - pan) * i / n, (.94, 1.05, .98)[i % 3], **k)


class External(Layer):
    name = "sfx-externos.wav"

    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.catalog = {e["path"]: e for e in json.load(open(f"{LIB}/catalog.json", encoding="utf-8"))}

    def find(self, p):
        return [f"{LIB}/{p}"]

    def path(self, name):
        hits = [p for p in self.catalog if p.startswith(name + "_") or p == name]
        assert len(hits) == 1 and self.catalog[hits[0]]["use"] == "free", (name, hits)
        return hits[0]

    def bed(self, a, b, name, db, pan=0.0, pitch=1.0, entra=1.0, sale=1.0):
        """Fondo del cuadro a al b, sin b: entra y sale son los fundidos en s. Falla si el archivo es más corto."""
        self.add(f=a, event=self.path(name), db=db, pan=pan, pitch=pitch, room=0.0, cut=(b - a) / self.fps, fade=sale, entra=entra, to=None)

    def cue(self, f, name, db, pan=0.0, pitch=1.0, room=0.0, pre=.08, cut=None, fade=.08):
        """f: cuadro donde cae el pico; name: ruta del catálogo sin el sufijo; pre: segundos que se conservan antes del pico;
        cut: duración total en s desde ese inicio."""
        self.add(f=f, event=self.path(name), db=db, pan=pan, pitch=pitch, room=room, cut=cut, fade=fade, to=None, pre=pre)

    def render(self):
        super().render()
        for p in sorted({c["event"] for c in self.cues}):
            e = self.catalog[p]
            print(e["license"], "|", e["title"], "|", e["creator"], "|", e["source"])
