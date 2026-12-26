"""Voz de ep04-sift: cada frase colocada en el cuadro de su acción del borrador v8.

    python episodes/ep04-sift/edit/voz.py                 monta voice.wav, voice.words.json, voz.json y las `frases` de montaje.json
    python episodes/ep04-sift/edit/voz.py tomas [23 24]   cuadros que dura cada frase en cada toma, ya con la velocidad
    python episodes/ep04-sift/edit/voz.py corrido         otra lectura del guion entero, de una vez
    python episodes/ep04-sift/edit/voz.py pedir 23 24     otra toma de esas frases (la capa gratuita da 10 peticiones al día)
GUION: cuadro en que empieza, toma, velocidad propia (1 = VEL), intención y texto de edit/guion.txt. Las MAYÚSCULAS son énfasis para la voz.
Cada toma de tomas/capas/ lleva al lado un .txt con lo que se le pidió, una frase por línea.
voice.wav dura lo mismo que el video: su segundo es el segundo del video. Dos frases que se tocan van en el mismo clip del timeline.
"""
import base64, difflib, hashlib, importlib.util, json, re, subprocess, sys, time, unicodedata, urllib.error, urllib.request
from pathlib import Path

import numpy as np

AQUI = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("vg", AQUI.parents[3] / "_shared/tools/voice-guide.py")
vg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(vg)
SR, FPS, CUADROS, VEL = 24000, 30, 3135, 1.25

SECO, PRISA, BAJO, ASOMBRO = "deadpan", "speaking rapidly, casual", "quiet, almost to himself", "amused, telling a friend"
GUION = [
    (1, "g02", 1, SECO, "Primera regla del Sift:"),
    (52, "g02", 1, SECO, "lo bonito te mata."),
    (109, "g02", 1, ASOMBRO, "Una hora antes soplé un cuerno en la Ciudad Antigua."),
    (184, "g03", 1, SECO, "Ahí no se hace ruido, lo sabe todo el mundo."),
    (240, "g03", 1, BAJO, "Y alguien me contestó."),
    (272, "g02", 1, ASOMBRO, "Salió un señor ALTÍSIMO,"),
    (330, "g02", 1, ASOMBRO, "se puso a cantar,"),
    (358, "g03", 1, PRISA, "toqué ocho notas más o menos en orden,"),
    (428, "g03", 1, ASOMBRO, "y se abrió un portal."),
    (458, "g03", 1, SECO, "Lo normal era correr."),
    (491, "g03", 1, SECO, "Entré, claro."),
    (531, "g03", 1, ASOMBRO, "Aquí el pasto es rosa, el cielo es turquesa y el agua tiene TODOS los colores."),
    (640, "g02", 1, SECO, "O sea que no toco nada."),
    (686, "g03", 1, BAJO, "Entonces salió esto."),
    (724, "g03", 1, ASOMBRO, "Azul, redondo, ojitos."),
    (780, "g03", 1, ASOMBRO, "Lo más bonito que he visto en mi vida."),
    (828, "g03", 1, BAJO, "Me miró como si me conociera de antes."),
    (870, "g03", 1, BAJO, "Casi lo toco."),
    (889, "g03", 1, PRISA, "¡Corrí!"),
    (916, "g03", 1, PRISA, "Puse un charco de por medio, porque el charco me derrite."),
    (994, "g03", 1, SECO, "Ahí ya no me iba a seguir."),
    (1046, "g03", 1, SECO, "Él lo cruzó nadando,"),
    (1082, "g03", 1, SECO, "de espaldas,"),
    (1106, "g03", 1, SECO, "tomándose su tiempo."),
    (1136, "g03", 1, PRISA, "Salió, se sacudió encima de mí y casi me mata."),
    (1202, "g03", 1, PRISA, "Corrí otra vez."),
    (1228, "g03", 1, ASOMBRO, "Para dormir hice un refugio sin puertas ni ventanas."),
    (1302, "g03", 1, SECO, "Y sin él."),
    (1332, "g03", 1, SECO, "Dormí tranquilo."),
    (1358, "g03", 1, BAJO, "Desperté con él sentado en el pecho."),
    (1410, "g03", 1, SECO, "Lo aventé con cariño."),
    (1448, "g03", 1, SECO, "Se volvió a subir."),
    (1491, "g03", 1, SECO, "Lo saqué,"),
    (1513, "g03", 1, SECO, "tapé el hueco."),
    (1546, "g03", 1, ASOMBRO, "Ahora sí, a dormir."),
    (1580, "g03", 1, SECO, "Por fin solo."),
    (1605, "g03", 1, SECO, "Qué silencio."),
    (1660, "g03", 1, BAJO, "Y ya estaba adentro OTRA VEZ."),
    (1693, "g03", 1, ASOMBRO, "Al otro día le pedí que NO me siguiera."),
    (1736, "g03", 1, ASOMBRO, "Se lo expliqué muy serio, caminando de espaldas."),
    (1814, "g03", 1, SECO, "Y me mordió."),
    (1838, "g03", 1, ASOMBRO, "Pero me salvó de pisar el MISMO charco."),
    (1890, "g03", 1, SECO, "Le di una baya."),
    (1922, "g03", 1, ASOMBRO, "Se la acabó de un bocado."),
    (1951, "g03", 1, BAJO, "Le puse Frijol."),
    (1980, "g03", 1, ASOMBRO, "A lo mejor la regla tenía excepciones."),
    (2025, "g03", 1, ASOMBRO, "Caminamos todo el día, él a brincos,"),
    (2080, "g03", 1, ASOMBRO, "hasta una montaña hueca."),
    (2118, "g03", 1, BAJO, "Adentro estaba todo oscuro y muy callado."),
    (2176, "g03", 1, ASOMBRO, "Íbamos merendando,"),
    (2203, "g03", 1, BAJO, "cuando oímos pasos."),
    (2250, "g03", 1, SECO, "No eran nuestros."),
    (2306, "g03", 1, BAJO, "Ahí vivía ESO."),
    (2338, "g03", 1, SECO, "Y ya nos había visto."),
    (2386, "g03", 1, PRISA, "Grande como mi casa, con hambre,"),
    (2438, "g03", 1, SECO, "y yo con una pala de diamante."),
    (2482, "g03", 1, PRISA, "Le dije a Frijol que corriera, que yo lo entretenía."),
    (2545, "g03", 1, SECO, "Frijol no me hizo caso."),
    (2573, "g03", 1, BAJO, "Cerré los ojos y me despedí de mi casa y de mi cama."),
    (2664, "g03", 1, BAJO, "Cuando abrí los ojos, ya no había nada."),
    (2738, "g03", 1, SECO, "La regla estaba PERFECTA."),
    (2777, "g03", 1, ASOMBRO, "En el portal le expliqué que no podía venir."),
    (2832, "g03", 1, SECO, "Que era por su bien."),
    (2860, "g03", 1, SECO, "Que este era su hogar."),
    (2892, "g03", 1, SECO, "Que alguien tenía que cuidar el pasto."),
    (2941, "g03", 1, SECO, "Crucé yo solo,"),
    (2964, "g03", 1, SECO, "sin mirar atrás."),
    (3005, "g03", 1, SECO, "Ese fue mi error."),
    (3054, "g03", 1, ASOMBRO, "Ahora vive conmigo."),
    (3087, "g03", 1, SECO, "Ronca."),
    (3109, "g03", 1, SECO, "La cama es suya."),
]


def corrido():
    out = next(p for i in range(1, 99) if not (p := AQUI / f"tomas/capas/g{i:02d}.wav").exists())
    out.write_bytes(vg.synth(vg.api_key(), "gemini-3.8-flash-tts", (AQUI / "guion.txt").read_text(encoding="utf-8").strip(), vg.GUIDE_VOICE, vg.GUIDE_STYLE + ", ágil y espontáneo, como contándoselo a un amigo, con humor seco"))
    out.with_suffix(".txt").write_text("\n".join(t for *_, t in GUION), encoding="utf-8")
    print(out)


def pide(cuales):
    frases = [GUION[i] for i in cuales]
    content = [{"type": "text", "text": t + (" <long pause>" if i < len(frases) - 1 else ""), "annotations": [{"type": "speech_metadata", "style": s}]} for i, (*_, s, t) in enumerate(frases)]
    h = hashlib.md5(json.dumps(content).encode()).hexdigest()[:6]
    out = next(p for i in range(1, 99) if not (p := AQUI / f"tomas/capas/n{i:02d}_{h}.wav").exists() and not list(p.parent.glob(f"n{i:02d}_*.wav")))
    body = {"model": "gemini-3.8-flash-tts", "input": [{"type": "user_input", "content": content}], "response_format": {"type": "audio"}, "generation_config": {"speech_config": [{"voice": vg.GUIDE_VOICE}]}}
    req = urllib.request.Request(vg.API, json.dumps(body).encode(), {"x-goog-api-key": vg.api_key(), "Content-Type": "application/json"})
    for intento in range(3):
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                steps = json.load(r)["steps"]
            out.write_bytes(base64.b64decode([c for s in steps if s["type"] == "model_output" for c in s["content"] if c["type"] == "audio"][-1]["data"]))
            out.with_suffix(".txt").write_text("\n".join(t for *_, t in frases), encoding="utf-8")
            return print(out)
        except urllib.error.HTTPError as e:
            error = e.read().decode("utf-8", "replace")[:300]
            if "per day" in error or e.code not in (429, 500, 503) or intento == 2:
                sys.exit(f"HTTP {e.code}: {error}")
            time.sleep(12 * (intento + 1))


def lee(p):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(float)


def filtra(x, *filtro):
    f32 = ["-f", "f32le", "-ar", str(SR), "-ac", "1"]
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", *f32, "-i", "-", *filtro, *f32, "-"], input=x.astype(np.float32).tobytes(), capture_output=True, check=True).stdout, np.float32).astype(float)


def escribe(p, x):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", str(p)], input=x.astype(np.float32).tobytes(), check=True)


def nivel(x, h=SR // 100):
    return 20 * np.log10(np.sqrt((x[:len(x) // h * h].reshape(-1, h) ** 2).mean(1)) + 1e-7)


def palabras(ruta, rehacer=False):
    """[(palabra, inicio, fin)] de una toma; se guarda junto a ella."""
    out = ruta.with_suffix(".words.json")
    if rehacer or not out.exists():
        subprocess.run(["powershell", "-ExecutionPolicy", "Bypass", "-File", str(AQUI.parents[2] / "tools/transcribe.ps1"), "-AudioPath", str(ruta), "-Out", str(out)], capture_output=True, check=True)
    w = json.loads(out.read_text(encoding="utf-8-sig"))
    return [(x["text"], x["start"], x["end"]) for x in (w if isinstance(w, list) else w["words"])]


def limpia(t):
    return "".join(c for c in unicodedata.normalize("NFD", t.lower()) if c.isalnum())


def separa(ruta, frases):
    """Una pieza por frase: corta en el silencio más hondo entre la última palabra de una y la primera de la siguiente, y acorta el aire interno."""
    x, w = lee(ruta), palabras(ruta)
    guion = [(limpia(p), i) for i, t in enumerate(frases) for p in t.split() if limpia(p)]
    sm = difflib.SequenceMatcher(None, [g for g, _ in guion], [limpia(t) for t, *_ in w], autojunk=False)
    dueno = {b + j: guion[a + j][1] for _, a, a2, b, b2 in sm.get_opcodes() if a2 - a == b2 - b for j in range(a2 - a)}
    h, db, cortes = SR // 100, nivel(x), [0]
    voz, out = np.percentile(db, 90) - 30, []
    for i in range(len(frases) - 1):
        fin = max((w[j][1] for j, d in dueno.items() if d <= i), default=0)
        ini = min((w[j][1] for j, d in dueno.items() if d > i), default=len(x) / SR)
        fin, ini = min(fin, ini) - .12, max(fin, ini) + .08
        fin = min(max(fin, (cortes[-1] + int((db[cortes[-1]:] > voz).argmax()) + 8) / 100), ini)
        z = np.convolve(db[max(0, int(fin * 100)):int(ini * 100) + 1], np.ones(9) / 9, "same")
        cortes.append(max(0, int(fin * 100)) + int(z[4:-4].argmin()) + 4 if len(z) > 9 else int((fin + ini) * 50))
    ultima = max((j for j, d in dueno.items() if d == len(frases) - 1), default=len(w) - 1)
    if ultima < len(w) - 1:
        a, b = int(w[ultima][2] * 100) - 40, int(w[ultima + 1][2] * 100) - 10
        cortes.append(a + int(np.convolve(db[a:b], np.ones(9) / 9, "same")[4:-4].argmin()) + 4)
    else:
        cortes.append(len(db))
    for a, b in zip(cortes, cortes[1:]):
        on = np.flatnonzero(db[a:b] > voz) + a
        tramos = np.split(on, np.flatnonzero(np.diff(on) > 14) + 1)
        tramos = [t for t in tramos if len(t) > 5] or tramos
        y = np.zeros(0)
        for t, sig in zip(tramos, tramos[1:] + [None]):
            q = x[max(0, t[0] - 3) * h:(t[-1] + 8) * h].copy()
            q[:2 * h] *= np.linspace(0, 1, 2 * h)
            q[-5 * h:] *= np.linspace(1, 0, 5 * h)
            aire = min(.06 + .3 * (sig[0] - t[-1]) / 100, .26) if sig is not None else 0
            y = np.concatenate([y, q, np.zeros(max(0, int((aire - .1) * SR)))])
        out.append(y)
    falta = len(guion) - sum(n for *_, n in sm.get_matching_blocks())
    return out, falta, " ".join(t for t, *_ in w)


def banco():
    """{frase limpia: {toma: pieza}}"""
    out = {}
    for f in sorted((AQUI / "tomas/capas").glob("*.wav")):
        frases = f.with_suffix(".txt").read_text(encoding="utf-8").splitlines()
        partes, falta, oido = separa(f, frases)
        if falta > max(2, len(frases) // 3):
            print(f"AVISO {f.name}: {falta} palabras sin reconocer. Se oye: {oido}")
        for t, y in zip(frases, partes):
            out.setdefault(limpia(t), {})[re.sub(r"_[0-9a-f]{6}$|_v1$", "", f.stem)] = y
    return out


def lufs(x):
    f32 = ["-f", "f32le", "-ar", str(SR), "-ac", "1"]
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *f32, "-i", "-", "-af", "ebur128=framelog=quiet", "-f", "null", "-"], input=x.astype(np.float32).tobytes(), capture_output=True).stderr.decode()
    return float(r.split("I:")[-1].split("LUFS")[0])


def acaba(y, vel=1):
    """Pieza con el nivel y la velocidad finales; el tono sube solo con la velocidad."""
    y = y * 10 ** ((-19 - nivel(y)[nivel(y) > -40].mean()) / 20)
    return filtra(y, "-af", f"asetrate={round(SR * VEL * vel)},aresample={SR}")


def monta():
    texto = lambda t: [limpia(p) for p in t.split()]
    assert texto(" ".join(t for *_, t in GUION)) == texto((AQUI / "guion.txt").read_text(encoding="utf-8")), "GUION no dice lo mismo que guion.txt"
    tomas, mezcla, tabla, clips = banco(), np.zeros(round(CUADROS / FPS * SR)), [], []
    (AQUI / "capas").mkdir(exist_ok=True)
    for i, (cuadro, toma, vel, _, t) in enumerate(GUION, 1):
        y, a = acaba(tomas[limpia(t)][toma], vel), round((cuadro - 1) / FPS * SR)
        escribe(AQUI / f"capas/{i:02d}.wav", y)
        mezcla[a:a + len(y)] += y
        ini, fin = (cuadro - 1) / FPS, (cuadro - 1) / FPS + len(y) / SR
        if not tabla or ini - tabla[-1][1] > .04:
            clips.append([round(ini, 4)] * 2)
        elif ini < tabla[-1][1] - .15:
            print(f"AVISO la frase {i} pisa {tabla[-1][1] - ini:.2f} s a la anterior: {t}")
        tabla.append([round(ini, 3), round(fin, 3), t])
    mezcla = filtra(mezcla, "-af", "acompressor=threshold=-24dB:ratio=3:attack=4:release=90:knee=6")
    mezcla *= 10 ** ((-16 - lufs(mezcla)) / 20)
    mezcla = filtra(mezcla, "-af", "aresample=96000,alimiter=limit=.8:attack=3:release=60:level=0:latency=1,aresample=24000")[:round(CUADROS / FPS * SR)]
    escribe(AQUI / "voice.wav", mezcla)
    subprocess.run([sys.executable, str(AQUI.parents[3] / "_shared/tools/voice-clean.py"), str(AQUI / "voice.wav"), "--check"])
    (AQUI / "voz.json").write_text("[\n" + ",\n".join(json.dumps(x, ensure_ascii=False) for x in tabla) + "\n]\n", encoding="utf-8")
    cfg = json.loads((AQUI / "montaje.json").read_text(encoding="utf-8"))
    cfg |= dict(cuadros=CUADROS, voz="voice.wav", palabras="voice.words.json", frases=clips)
    (AQUI / "montaje.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")
    oido = palabras(AQUI / "voice.wav", True)
    for ini, fin, t in tabla:
        cerca = [limpia(p) for p, a, b in oido if b > ini - .3 and a < fin + .3]
        if faltan := [p for p in t.split() if not difflib.get_close_matches(limpia(p), cerca, 1, .7)]:
            print("NO SE OYE:", " ".join(faltan), "en", t)
    for (a, b, t), sig in zip(tabla, tabla[1:] + [[CUADROS / FPS] * 2]):
        print(f"{round(a * FPS) + 1:5}-{round(b * FPS):<5} pausa {sig[0] - b:5.2f}  {t}")
    print(f"{len(tabla)} frases en {len(clips)} clips; habla {sum(b - a for a, b, _ in tabla):.1f} s de {CUADROS / FPS} s")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1:2] == ["pedir"]:
        pide([int(n) - 1 for n in sys.argv[2:]])
    elif sys.argv[1:2] == ["corrido"]:
        corrido()
    elif sys.argv[1:2] == ["tomas"]:
        b = banco()
        cuales = {int(n) for n in sys.argv[2:]} or range(1, len(GUION) + 1)
        for i, (cuadro, toma, vel, _, t) in enumerate(GUION, 1):
            if i in cuales:
                print(i, cuadro, t, "|", *(f"{k}{'*' * (k == toma)}={len(y) / SR * FPS / VEL:.0f}" for k, y in b.get(limpia(t), {}).items()))
    else:
        monta()
