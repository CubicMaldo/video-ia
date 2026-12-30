#!/usr/bin/env python3
"""Rastreo de tendencias: YouTube long form y Shorts (yt-dlp + RSS, gratis) + TikTok/Instagram/Reddit (Apify).

Uso: python trend-scout.py --niche minecraft|agency [--platforms youtube,tiktok,instagram,reddit] [--days 7] [--audios] [--max-audios 5]
     python trend-scout.py --explicar URL [--niche minecraft|agency]  (en que paso se cayo un video, con los datos de la ultima corrida)
Salida: <proyecto>/trends/YYYY-MM-DD.md y, con YouTube, YYYY-MM-DD-outliers.csv con todos los outliers sin recortar. Token Apify: APIFY_TOKEN en el entorno o en .env de la raiz.
"""
import argparse, collections, csv, datetime as dt, gzip, json, os, re, statistics, subprocess, sys, time, urllib.error, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CFG = Path(__file__).with_name("trend-scout.config.json")
ACTORS = {
    "tiktok": "clockworks~tiktok-scraper",
    "tiktok_sound": "clockworks~tiktok-sound-scraper",
    "instagram": "apify~instagram-hashtag-scraper",
    "instagram_audio": "memo23~instagram-audio-scraper",
    "reddit": "trudax~reddit-scraper-lite",
}
YT_RECENT, YT_BREAK = "youtube long form: recientes (30 dias)", "youtube long form: rupturas de formato"
YT_YEAR, YT_SMALL = "youtube long form: resto del año", "youtube long form: canales pequeños"
YT_SHORTS, YT_SPANISH = "youtube shorts", "youtube long form: en español"
YT_SECTIONS = (YT_SPANISH, YT_RECENT, YT_BREAK, YT_YEAR, YT_SMALL, YT_SHORTS)
NS = {"a": "http://www.w3.org/2005/Atom", "m": "http://search.yahoo.com/mrss/"}
YT_FORMATS = {"UULF": ("videos", 365, 400), "UUSH": (None, 7, 0)}
RECENT_DAYS = 30
BASE_VIDEOS, MIN_BASE, MIN_BASE_NO_SUBS = 10, 5, 3
OUTLIER = 2
NEXT_VIDEOS, REPEAT_MIN = 10, 3
SMALL_SUBS, SMALL_REACH, SMALL_VIEWS = 100_000, 5, 0.2
MATURITY = ((1, 0.4), (3, 0.7), (7, 0.9))
YT_SHOWN, YT_PER_AUTHOR = 40, 2
REFRESH_DAYS, PAGE_VIDEOS, MAX_VIDEOS = 30, 30, 450
SUBS_DAYS, MAX_SUBS, MAX_LIKES, PAGE_PAUSE = 90, 150, 100, 0.7
FILTERS = {"mes por vistas": "CAMSBAgEEAE%3D", "semana": "EgQIAxAB", "año": "EgQIBRAB", "semana por vistas": "CAMSBAgDEAE%3D"}
SEARCH_FILTERS, WEEK_BY_VIEWS = ("mes por vistas", "semana", "año"), "semana por vistas"
SPANISH = ["--extractor-args", "youtube:lang=es"]
BLOCKED = set()
LANGUAGES = {"es": "el los las una con para por pero mi del y en es más qué cómo soy", "en": "the my i is this with in to of and for how but you", "pt": "não um uma com meu minha os as do da você em mais eu",
             "fr": "le les des je dans mon une est et pour avec sur du", "de": "der die das ich und mit ein nicht im wir"}
UNITS = {"": 1, "K": 1e3, "T": 1e3, "M": 1e6, "B": 1e9}
STOP = set("the a an of to in on for and or is it my i you this that with how what why who we your from at by be are was not no but so de la el en y que un una los las para con por se lo mi tu es shorts short viral minecraft video videos".split())


def load_env():
    f = ROOT / ".env"
    if f.exists():
        for line in f.read_text(encoding="utf-8").splitlines():
            k, _, v = line.partition("=")
            if k.strip() and not k.startswith("#"):
                os.environ.setdefault(k.strip(), v.strip().strip('"'))


def score(views, followers, age_days):
    base = max(followers or 0, 1000)
    return round((views or 0) / base, 2) if followers else round((views or 0) / max(age_days, 0.5) / 1000, 2)


def phrases(titles_authors, min_authors=3):
    seen = collections.defaultdict(set)
    for title, author in titles_authors:
        words = [w for w in re.findall(r"[a-z0-9áéíóúñ']+", title.lower()) if w not in STOP and len(w) > 2]
        for n in (2, 3):
            for i in range(len(words) - n + 1):
                seen[" ".join(words[i:i + n])].add(author)
    return sorted(((p, len(a)) for p, a in seen.items() if len(a) >= min_authors), key=lambda x: -x[1])[:12]


def apify(actor, payload):
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        raise RuntimeError("falta APIFY_TOKEN")
    req = urllib.request.Request(
        f"https://api.apify.com/v2/acts/{actor}/run-sync-get-dataset-items?token={token}",
        data=json.dumps(payload).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=330) as r:
        return json.load(r)


def age(iso):
    try:
        t = dt.datetime.fromisoformat(str(iso).replace("Z", "+00:00"))
        if t.tzinfo is None:
            t = t.replace(tzinfo=dt.timezone.utc)
        return (dt.datetime.now(dt.timezone.utc) - t).total_seconds() / 86400
    except ValueError:
        return 7.0


def parse_feed(xml):
    rows = []
    for e in ET.fromstring(xml).findall("a:entry", NS):
        views = int(e.find(".//m:statistics", NS).get("views", 0))
        rating = e.find(".//m:starRating", NS)
        rows.append(dict(title=e.findtext("a:title", "", NS), author=e.findtext("a:author/a:name", "?", NS), views=views,
                         likes=100 * int(rating.get("count", 0)) / views if rating is not None and views else 0,
                         age=age(e.findtext("a:published", "", NS)), url=e.find("a:link", NS).get("href"),
                         text=e.findtext(".//m:description", "", NS) or ""))
    return rows


class Blocked(OSError):
    pass


def get(url, source, headers={}):
    """GET con freno: tras el primer 429 no se vuelve a pedir nada a esa fuente en toda la corrida."""
    if source in BLOCKED:
        raise Blocked(f"{source}: bloqueado por YouTube (429)")
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=20) as r:
            raw = r.read()
            return gzip.decompress(raw) if r.headers.get("Content-Encoding") == "gzip" else raw
    except urllib.error.HTTPError as e:
        if e.code == 429:
            BLOCKED.add(source)
            raise Blocked(f"{source}: bloqueado por YouTube (429)") from e
        raise


def feed(channel, prefix):
    """None = el canal no tiene ese formato (404)."""
    url = f"https://www.youtube.com/feeds/videos.xml?playlist_id={prefix}{channel[2:]}"
    for attempt in range(3):
        try:
            return parse_feed(get(url, "feeds"))
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if attempt == 2:
                raise
        time.sleep(1 + attempt)


def page(url):
    time.sleep(PAGE_PAUSE)
    return get(url, "paginas", {"User-Agent": "Mozilla/5.0", "Cookie": "SOCS=CAI", "Accept-Encoding": "gzip"}).decode("utf-8", "replace")


def ytdlp(args):
    """Filas JSON y errores de yt-dlp. Un bloqueo detiene las llamadas siguientes."""
    if "yt-dlp" in BLOCKED:
        return [], ["ERROR: yt-dlp: bloqueado por YouTube"]
    out = subprocess.run(["yt-dlp", *args, "--flat-playlist", "--ignore-errors", "--no-warnings"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    errors = [l for l in out.stderr.splitlines() if l.startswith("ERROR")]
    if any(re.search(r"HTTP Error 429|Too Many Requests|not a bot", e) for e in errors):
        BLOCKED.add("yt-dlp")
    return [json.loads(l) for l in out.stdout.splitlines() if l.startswith("{")], errors


def cache_file(cfg):
    return ROOT / cfg["project"] / "trends" / ".cache" / "youtube-canales.json.gz"


def load_cache(path):
    return json.loads(gzip.decompress(path.read_bytes())) if path.exists() else {}


def save_cache(path, cache):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_bytes(gzip.compress(json.dumps(cache, ensure_ascii=False).encode("utf-8"), 5))
    os.replace(tmp, path)


def video_url(prefix, vid):
    return f"https://www.youtube.com/{'shorts/' if prefix == 'UUSH' else 'watch?v='}{vid}"


def merge(old, new):
    """Une el listado nuevo con el guardado, los dos de nuevo a viejo. Conserva el titulo guardado (el listado los traduce al ingles), la primera fecha vista (la mas precisa), los likes y la descripcion."""
    saved = {r["url"]: r for r in old}
    fresh = [{**saved.get(r["url"], {}), **r, "ts": saved.get(r["url"], {}).get("ts") or r["ts"], "title": saved.get(r["url"], r).get("title", "")} for r in new]
    listed = {r["url"] for r in new}
    last = max((i for i, r in enumerate(old) if r["url"] in listed), default=-1)
    return (fresh + [r for r in old[last + 1:] if r["url"] not in listed])[:MAX_VIDEOS]


def add_feed(rows, recent):
    """Vuelca el feed, que trae titulo original, fecha exacta, likes y descripcion de los ultimos 15 videos."""
    exact = {r["url"]: dict(title=r["title"], views=r["views"], likes=r["likes"], text=r["text"][:500], url=r["url"], ts=time.time() - 86400 * r["age"]) for r in recent}
    known = {r["url"] for r in rows}
    return ([r for u, r in exact.items() if u not in known] + [{**r, **exact.get(r["url"], {})} for r in rows])[:MAX_VIDEOS]


def listing_time(ts, now):
    """El listado redondea: «hace 1 año» puede ser casi 2, asi que esos videos quedan fuera de la ventana."""
    return ts - 2 * 86400 if ts and now - ts >= 364 * 86400 else ts


def history(cache, channels):
    """Actualiza el historial de long form de cada canal (yt-dlp no da vistas de Shorts: esos se acumulan con el feed). Completo la primera vez, cada 30 dias o si quedo un hueco; si no, solo la primera pagina. Devuelve {(canal, formato): error}."""
    now, failures = time.time(), {}

    def batch(job):
        prefix, end, chunk = job
        tab = YT_FORMATS[prefix][0]
        items, errors = ytdlp([*[f"https://www.youtube.com/channel/{c}/{tab}" for c in chunk], "--playlist-end", str(end), "--extractor-args", "youtubetab:approximate_date",
                               "--print", "%(.{playlist_channel_id,playlist_channel,id,title,view_count,timestamp})j"])
        return job, items, errors

    def run(jobs):
        gaps = []
        with ThreadPoolExecutor(6) as ex:
            for (prefix, end, chunk), items, errors in ex.map(batch, jobs):
                rows = collections.defaultdict(list)
                for i in items:
                    if i.get("view_count") is not None and i["playlist_channel_id"] in cache:
                        rows[i["playlist_channel_id"]].append(dict(title=i.get("title") or "", views=i["view_count"], url=video_url(prefix, i["id"]), ts=listing_time(i.get("timestamp"), now)))
                        cache[i["playlist_channel_id"]]["name"] = i.get("playlist_channel") or "?"
                for c in chunk:
                    entry = cache[c]["formats"].setdefault(prefix, dict(videos=[], full=0))
                    mine = [e for e in errors if c in e]
                    if any("does not have a" in e for e in mine):
                        entry["full"] = now
                    elif not rows[c]:
                        failures[c, prefix] = (mine or ["sin respuesta"])[0][:160]
                    elif end < YT_FORMATS[prefix][2] and not {r["url"] for r in rows[c]} & {r["url"] for r in entry["videos"]}:
                        gaps.append((prefix, c))
                    else:
                        entry["videos"] = merge(entry["videos"], rows[c])
                        if end == YT_FORMATS[prefix][2]:
                            entry["full"] = now
        return gaps

    def plan(pairs, full):
        by = collections.defaultdict(list)
        for prefix, c in pairs:
            by[prefix, YT_FORMATS[prefix][2] if full else PAGE_VIDEOS].append(c)
        return [(prefix, end, cs[i:i + 12]) for (prefix, end), cs in by.items() for i in range(0, len(cs), 12)]

    stale = lambda p, c: now - cache[c]["formats"].get(p, {}).get("full", 0) > REFRESH_DAYS * 86400
    pairs = [(p, c) for p, (tab, *_) in YT_FORMATS.items() if tab for c in channels]
    gaps = run(plan([x for x in pairs if stale(*x)], True) + plan([x for x in pairs if not stale(*x)], False))
    run(plan(gaps, True))
    return failures


def spanish_titles(cache, channels):
    """Titulos originales de los canales en español. Va aparte del historial porque en español yt-dlp no da fechas. Devuelve los canales que fallaron."""
    now = time.time()
    due = [c for c in channels if now - cache[c].get("titles", 0) > REFRESH_DAYS * 86400 and context_language(cache[c]) == "es"]
    chunks = [due[i:i + 12] for i in range(0, len(due), 12)]
    with ThreadPoolExecutor(6) as ex:
        lists = list(ex.map(lambda chunk: ytdlp([*[f"https://www.youtube.com/channel/{c}/videos" for c in chunk], "--playlist-end", str(YT_FORMATS["UULF"][2]), *SPANISH,
                                                 "--print", "%(.{playlist_channel_id,id,title})j"])[0], chunks))
    titles = {video_url("UULF", i["id"]): i["title"] for items in lists for i in items if i.get("title")}
    done = {i["playlist_channel_id"] for items in lists for i in items}
    for c in due:
        for r in cache[c]["formats"]["UULF"]["videos"]:
            r["title"] = titles.get(r["url"], r["title"])
        if c in done:
            cache[c]["titles"] = now
    return [c for c in due if c not in done]


def parse_subs(html):
    """Lee solo la etiqueta de la cabecera: la descripcion y los canales recomendados tambien dicen «N subscribers»."""
    m = re.search(r'"(?:accessibilityLabel|content)":"([\d.,]+) ?(K|M|B|thousand|million|billion)? subscribers?\b', html)
    return int(float(m[1].replace(",", "")) * UNITS[(m[2] or "")[:1].upper()]) if m else None


def add_subs(entry, channel):
    try:
        subs = parse_subs(page(f"https://www.youtube.com/channel/{channel}?hl=en&gl=US"))
    except (OSError, ValueError):
        return
    if subs is not None:
        entry.update(subs=subs, subs_at=time.time())


def add_likes(r):
    try:
        html = page(r["url"].replace("shorts/", "watch?v="))
    except OSError:
        return
    likes, views = (re.search(p, html) for p in (r'"likeCount":"?(\d+)', r'"viewCount":"(\d+)'))
    if likes and views and int(views[1]):
        r["likes"] = 100 * int(likes[1]) / int(views[1])


def language(titles):
    """Idioma del canal segun las palabras funcionales de sus titulos; '?' si no hay señal."""
    text = " ".join(titles).lower()
    letters = re.findall(r"[^\W\d_]", text)
    if letters and sum(ch > "\u02ff" for ch in letters) > 0.3 * len(letters):
        return "otro"
    words = collections.Counter(re.findall(r"[^\W\d_]+", text))
    hits = {lang: sum(words[w] for w in vocabulary.split()) for lang, vocabulary in LANGUAGES.items()}
    best = max(hits, key=hits.get)
    return best if hits[best] >= 2 else "?"


def context_language(entry):
    """El feed trae los titulos originales; el listado los traduce."""
    rows = [r for f in entry["formats"].values() for r in f["videos"]]
    return language([r["title"] for r in [r for r in rows if "text" in r] or rows])


def context(entry, prefix, days, cfg, is_ref):
    """Filas del canal con su edad y todo lo que hace falta para juzgarlas."""
    now = time.time()
    rows = [{"text": "", "author": entry.get("name", "?"), **r, "age": (now - r["ts"]) / 86400 if r.get("ts") else float("inf")} for r in entry["formats"].get(prefix, {}).get("videos", [])]
    topic = re.compile(cfg["topic"], re.I)
    on_topic = lambda r: bool(topic.search(r["title"] + " " + r["text"]))
    described = [r for r in rows if r["text"]] or rows
    return dict(rows=rows, days=days, cfg=cfg, ref=is_ref, subs=entry.get("subs"), on_topic=on_topic, min_like=cfg["min_like_pct"][prefix],
                lang=context_language(entry), via=entry.get("via", ""), niche=is_ref or 2 * sum(map(on_topic, described)) >= len(described))


def judge(ctx, i):
    """Evalua el video i contra la mediana de los 10 anteriores del canal. Devuelve (fila, '', '') o (None, paso donde cae, detalle)."""
    rows, cfg, subs = ctx["rows"], ctx["cfg"], ctx["subs"]
    r = rows[i]
    if r["age"] > ctx["days"]:
        return None, "ventana", f"{r['age']:.0f} dias; la ventana es de {ctx['days']}"
    prev = [o["views"] for o in rows[i + 1:i + 1 + BASE_VIDEOS]]
    base = max(statistics.median(prev), 1) if len(prev) >= (MIN_BASE_NO_SUBS if subs is None else MIN_BASE) else None
    need = OUTLIER * next((share for limit, share in MATURITY if r["age"] <= limit), 1)
    reach = round(r["views"] / max(subs, 1000), 1) if subs is not None else None
    small = subs is not None and subs < SMALL_SUBS and reach >= (SMALL_REACH if base else OUTLIER)
    floor = cfg["min_views"] * (SMALL_VIEWS if small else 1)
    beats_base = base is not None and r["views"] >= need * base
    if r["views"] < floor:
        return None, "umbral: pocas vistas", f"{r['views']:,} vistas; minimo {floor:,.0f}"
    if base is None and reach is None:
        return None, "umbral: sin base ni suscriptores", f"solo {len(prev)} videos anteriores y no se pudo leer el numero de suscriptores"
    if not (beats_base or small or (base is None and reach >= OUTLIER)):
        return None, "umbral: rendimiento normal", (f"{r['views'] / base:.1f}x su base de {base:,.0f}; hace falta {need:.1f}x" if base else f"solo {len(prev)} videos anteriores") + f"; {reach if reach is not None else '?'}x sus suscriptores"
    if not ctx["niche"] and not ctx["on_topic"](r):
        return None, "tema", f"ni el titulo ni la mayoria del canal coinciden con: {cfg['topic']}"
    if re.search(r"[\u0400-\u04ff\u0600-\u06ff\u0900-\u0dff\u0e00-\u0e7f\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7af]", r["title"]):
        return None, "otro alfabeto", r["title"]
    if cfg.get("block") and cfg["block"].search(f"{r['title']} {r['author']}"):
        return None, "tema excluido", cfg["block"].search(f"{r['title']} {r['author']}")[0]
    later = rows[max(0, i - NEXT_VIDEOS):i] if base else []
    hits = sum(o["views"] >= OUTLIER * base for o in later)
    return {**r, "score": round(r["views"] / base, 1) if base else 0, "base": base, "ref": ctx["ref"], "subs": subs, "reach": reach, "lang": ctx["lang"], "via": ctx["via"],
            "beats_base": beats_base, "small": small, "next": f"{hits}/{len(later)}", "repeatable": hits >= REPEAT_MIN, "min_like": ctx["min_like"]}, "", ""


def outliers(ctx):
    kept, dropped = [], collections.Counter()
    for i in range(len(ctx["rows"])):
        row, step, _ = judge(ctx, i)
        if row:
            kept.append(row)
        elif step not in ("ventana", "umbral: pocas vistas"):
            dropped[step] += 1
    return kept, dropped


def low_likes(r):
    return "likes" in r and r["likes"] < r["min_like"]


def shown(section, rows):
    """Filas de YouTube que entran en la tabla: orden de la seccion y maximo 2 por autor."""
    per_author, top = collections.Counter(), []
    for r in sorted(rows, key=lambda r: -((r["reach"] or 0) if section == YT_SMALL else r["score"])):
        per_author[r["author"]] += 1
        if per_author[r["author"]] <= YT_PER_AUTHOR:
            top.append(r)
    return top[:YT_SHOWN]


def resolve_collabs(collabs):
    """yt-dlp lista las colaboraciones sin canal: oEmbed da el @usuario y su pestaña de videos el ID. Devuelve {video: (canal, busqueda)}."""
    def handle(video):
        try:
            return json.loads(get(f"https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v={video}", "oembed"))["author_url"]
        except (OSError, ValueError, KeyError):
            return None

    with ThreadPoolExecutor(4) as ex:
        urls = {v: u for v, u in zip(collabs, ex.map(handle, collabs)) if u}
        unique = sorted(set(urls.values()))
        lists = ex.map(lambda i: ytdlp([*[f"{u}/videos" for u in unique[i:i + 12]], "--playlist-end", "1", "--print", "%(.{playlist_channel_id,playlist_uploader_id})j"])[0], range(0, len(unique), 12))
        ids = {(i.get("playlist_uploader_id") or "").lower(): i["playlist_channel_id"] for items in lists for i in items}
    owner = lambda u: ids.get(urllib.parse.unquote(u).rsplit("/", 1)[-1].lower())
    return {v: (owner(u), collabs[v]) for v, u in urls.items() if owner(u)}


def discover(cfg, cache, limit):
    """Busca canales y apunta en la cache que busqueda encontro cada uno. Devuelve (canales, vacias, fallidas, total, colaboraciones, colaboraciones sin resolver)."""
    spanish = cfg.get("youtube_es", [])
    jobs = [(q, f, limit) for q in cfg["youtube"] + spanish for f in SEARCH_FILTERS] + [(cfg["youtube"][0], WEEK_BY_VIEWS, 2 * limit)]

    def search(job):
        q, f, n = job
        items, errors = ytdlp([f"https://www.youtube.com/results?search_query={urllib.parse.quote(q)}&sp={FILTERS[f]}", "--playlist-end", str(n), "--print", "%(.{id,channel_id})j", *(SPANISH if q in spanish else [])])
        return job, items, errors

    known = {r["url"][-11:]: c for c, e in cache.items() for f in e["formats"].values() for r in f["videos"]}
    found, collabs, empty, failed = set(), {}, 0, 0
    with ThreadPoolExecutor(6) as ex:
        for (q, f, _), items, errors in ex.map(search, jobs):
            ids = {i.get("channel_id") or known.get(i["id"]) for i in items} - {None}
            collabs.update({i["id"]: f"{q} [{f}]" for i in items if not i.get("channel_id") and i["id"] not in known})
            empty += not items and not errors
            failed += bool(errors)
            for c in ids:
                cache.setdefault(c, dict(formats={}, via=f"{q} [{f}]", found=str(dt.date.today())))
            found |= ids
    owners = resolve_collabs(collabs)
    for c, via in owners.values():
        cache.setdefault(c, dict(formats={}, via=f"{via}, en colaboracion", found=str(dt.date.today())))
        found.add(c)
    return found, empty, failed, len(jobs), len(collabs), len(collabs) - len(owners)


def youtube(cfg, days, limit):
    path, refs = cache_file(cfg), set(cfg["youtube_channels"].values())
    cache = load_cache(path)
    before = len(cache)
    for c in refs:
        cache.setdefault(c, dict(formats={}, via="canal de referencia", found=str(dt.date.today())))
    found, empty, failed_searches, searches, collabs, unresolved = discover(cfg, cache, limit)
    off_topic = {c for c, e in cache.items() if e.get("off_topic", 0) > time.time() - REFRESH_DAYS * 86400}
    channels = sorted(refs | {c for c, e in cache.items() if c in found or not e.get("off_topic")} - off_topic)
    failures = history(cache, channels)
    save_cache(path, cache)

    def fetch(job):
        try:
            return job, feed(*job), None
        except Exception as e:
            return job, None, e

    with ThreadPoolExecutor(8) as ex:
        feeds = list(ex.map(fetch, [(c, p) for c in channels for p in YT_FORMATS]))
    for (c, p), recent, _ in feeds:
        entry = cache[c]["formats"].setdefault(p, dict(videos=[], full=0))
        entry["videos"] = add_feed(entry["videos"], recent or [])
        if recent:
            cache[c]["name"] = recent[0]["author"]
    failed_feeds = [e for *_, e in feeds if e]
    untitled = spanish_titles(cache, channels)
    if not any(f["videos"] for c in channels for f in cache[c]["formats"].values()):
        raise RuntimeError(f"ningun canal devolvio videos ({len(failures)} historiales y {len(failed_feeds)} feeds fallidos): {next(iter(failures.values()), failed_feeds[:1])}")

    windows = {p: max(days, min_days) for p, (_, min_days, _) in YT_FORMATS.items()}
    now, wanted = time.time(), []
    for c in channels:
        contexts = [context(cache[c], p, windows[p], cfg, c in refs) for p in YT_FORMATS]
        relevant = [x for x in contexts if x["rows"] and (x["niche"] or any(map(x["on_topic"], x["rows"])))]
        cache[c].pop("off_topic", None)
        if any(x["rows"] for x in contexts) and not relevant:
            cache[c]["off_topic"] = now
        views = [r["views"] for x in relevant for r in x["rows"] if r["age"] <= x["days"] and r["views"] >= cfg["min_views"] * SMALL_VIEWS]
        if views and now - cache[c].get("subs_at", 0) > SUBS_DAYS * 86400:
            wanted.append((len(relevant[0]["rows"]) > MIN_BASE, statistics.median(views), c))
    asked = [c for *_, c in sorted(wanted)][:MAX_SUBS]
    with ThreadPoolExecutor(3) as ex:
        list(ex.map(lambda c: add_subs(cache[c], c), asked))
    save_cache(path, cache)

    sections, stored = {}, {r["url"]: r for c in channels for f in cache[c]["formats"].values() for r in f["videos"]}
    status = [f"{len(channels)} canales ({len(cache) - before} nuevos en esta corrida, {before} guardados de antes)",
              f"Busquedas: {searches}, {empty} vacias y {failed_searches} fallidas", f"Colaboraciones sin resolver: {unresolved}/{collabs}", f"Historiales fallidos: {len(failures)}/{len(channels)}", f"Canales en español sin titulos originales: {len(untitled)}", f"Feeds fallidos: {len(failed_feeds)}/{len(feeds)}",
              f"Suscriptores pendientes: {sum(cache[c].get('subs') is None for *_, c in wanted)}"]
    if failures:
        names = [f"{cache[c].get('name', c)} ({p}): {e}" for (c, p), e in list(failures.items())[:5]]
        status.append("Primeros fallos: " + " / ".join(names))
    budget, unchecked = MAX_LIKES, 0
    for prefix, window in windows.items():
        kept, dropped = [], collections.Counter()
        for c in channels:
            k, d = outliers(context(cache[c], prefix, window, cfg, c in refs))
            kept += k
            dropped += d
        parts = {YT_SHORTS: kept} if prefix == "UUSH" else {
            YT_SPANISH: [r for r in kept if r["lang"] == "es"],
            YT_RECENT: [r for r in kept if r["beats_base"] and r["age"] <= RECENT_DAYS],
            YT_BREAK: [r for r in kept if r["repeatable"] and r["beats_base"]],
            YT_YEAR: [r for r in kept if r["beats_base"] and r["age"] > RECENT_DAYS and not r["repeatable"]],
            YT_SMALL: [r for r in kept if r["small"] or not r["base"]]}
        note = f"Ultimos {window} dias. Descartados: " + (", ".join(f"{n} por {k}" for k, n in dropped.most_common()) or "0")
        for name, part in parts.items():
            missing = [r for r in shown(name, part) if "likes" not in r]
            with ThreadPoolExecutor(3) as ex:
                list(ex.map(add_likes, missing[:budget]))
            budget -= len(missing[:budget])
            unchecked += sum("likes" not in r for r in missing)
            for r in part:
                if "likes" in r:
                    stored[r["url"]]["likes"] = r["likes"]
            sections[name] = part, note
    save_cache(path, cache)
    status.append(f"Finalistas con likes sin consultar: {unchecked}")
    if BLOCKED:
        status.append(f"BLOQUEO de YouTube (429) en: {', '.join(sorted(BLOCKED))}. Los datos de esta corrida estan incompletos; se uso lo guardado")
    first = next(iter(sections))
    sections[first] = sections[first][0], ". ".join(status) + ". " + sections[first][1]
    if BLOCKED or failures or failed_feeds or failed_searches or unresolved or untitled:
        print("AVISO YouTube: " + ". ".join(status[1:]), file=sys.stderr)
    return sections


def explain(url, name, cfg, days):
    """Dice en que paso se cae un video con los datos guardados de la ultima corrida."""
    m = re.search(r"(?:v=|youtu\.be/|shorts/)([\w-]{11})", url)
    if not m:
        return f"{name}: no reconozco un video de YouTube en {url}"
    cache, refs = load_cache(cache_file(cfg)), set(cfg["youtube_channels"].values())
    if not cache:
        return f"{name}: aun no hay canales guardados; ejecuta antes una corrida completa"
    for c, entry in cache.items():
        for prefix, (_, min_days, _) in YT_FORMATS.items():
            ctx = context(entry, prefix, max(days, min_days), cfg, c in refs)
            i = next((i for i, r in enumerate(ctx["rows"]) if r["url"].endswith(m[1])), None)
            if i is None:
                continue
            r = ctx["rows"][i]
            row, step, detail = judge(ctx, i)
            head = f"{name}: «{r['title']}» de {r['author']} ({r['views']:,} vistas, {r['age']:.0f} dias, idioma {ctx['lang']})\n  descubierto por: {ctx['via']}\n"
            if not row:
                return head + f"  SE CAE en {step}: {detail}"
            likes = "likes sin consultar" if "likes" not in row else f"likes {row['likes']:.1f}%" + (f" (marcado: menos de {row['min_like']}%, no se descarta)" if low_likes(row) else "")
            base = f"{row['score']}x su base de {row['base']:,.0f}, repetible {row['next']}" if row["base"] else "canal nuevo, sin 5 videos anteriores"
            return head + f"  ENTRA: {base}; {row['reach'] if row['reach'] is not None else '?'}x sus {row['subs'] if row['subs'] is not None else '?'} suscriptores; {likes}"
    try:
        html = page(f"https://www.youtube.com/watch?v={m[1]}&hl=en")
    except OSError as e:
        return f"{name}: el video no esta entre los guardados y no se pudo consultar su canal ({e})"
    channel = re.search(r'"(?:externalChannelId|channelId)":"(UC[\w-]{22})"', html)
    if channel and channel[1] in cache:
        return f"{name}: canal descubierto ({cache[channel[1]]['via']}), pero el video NO ESTA EN SU HISTORIAL guardado: es anterior a los ultimos {MAX_VIDEOS}, es un directo o se publico despues de la ultima corrida"
    return f"{name}: SE CAE en no descubierto: el canal {channel[1] if channel else '?'} no salio en ninguna busqueda"


def parse_tiktok(items):
    rows = []
    for i in items:
        m = i.get("musicMeta") or {}
        aid = str(m["musicId"]) if m.get("musicId") else ""
        audio = dict(id=aid, name=m.get("musicName") or "", author=m.get("musicAuthor") or "",
                     original=bool(m.get("musicOriginal")), muted=False,
                     url=f"https://www.tiktok.com/music/sound-{aid}") if aid else None
        rows.append(dict(title=i.get("text", ""), author=(i.get("authorMeta") or {}).get("name", "?"),
                         views=i.get("playCount") or 0, followers=(i.get("authorMeta") or {}).get("fans"),
                         age=age(i.get("createTimeISO")), url=i.get("webVideoUrl", ""), audio=audio))
    return rows


def parse_instagram(items):
    rows = []
    for i in items:
        m = i.get("musicInfo") or {}
        aid = str(m["audio_id"]) if m.get("audio_id") else ""
        audio = dict(id=aid, name=m.get("song_name") or "", author=m.get("artist_name") or "",
                     original=bool(m.get("uses_original_audio")), muted=bool(m.get("should_mute_audio")),
                     url=f"https://www.instagram.com/reels/audio/{aid}/") if aid else None
        views = i.get("videoPlayCount") or i.get("igPlayCount") or i.get("videoViewCount") or i.get("likesCount") or 0
        rows.append(dict(title=i.get("caption") or "", author=i.get("ownerUsername") or "?", views=views,
                         followers=None, age=age(i.get("timestamp")), url=i.get("url", ""), audio=audio))
    return rows


def parse_ig_audio_rows(items, default_days):
    """Separa filas 'sound' (metadata oficial) y 'reel' de memo23~instagram-audio-scraper."""
    meta, rows = {}, []
    for i in items:
        if i.get("error"):
            continue
        rt = i.get("rowType")
        if rt == "sound" and i.get("trackId"):
            tid = str(i["trackId"])
            meta[tid] = dict(name=i.get("title") or "", author=i.get("artist") or "",
                             original=bool(i.get("isOriginalAudio")), is_trending=bool(i.get("isTrending")),
                             trend_rank=i.get("trendRank"), total_reels=i.get("totalReelsUsingSound"))
        elif rt == "reel" and i.get("soundTrackId"):
            tid = str(i["soundTrackId"])
            a_age = age(i["takenAt"]) if i.get("takenAt") else float(default_days)
            audio = dict(id=tid, name=i.get("soundTitle") or "", author="", original=False,
                         muted=False, url=f"https://www.instagram.com/reels/audio/{tid}/")
            rows.append(dict(title=i.get("reelCaption") or "", author=i.get("creatorUsername") or "?",
                             views=i.get("playCount") or i.get("likeCount") or 0, followers=None,
                             age=a_age, url=i.get("reelUrl", ""), audio=audio))
    return rows, meta


def is_outlier(r, cfg, days, med_views=0):
    if r["age"] > days or r["views"] < cfg["min_views"]:
        return False
    if r.get("followers"):
        return score(r["views"], r["followers"], r["age"]) >= 2.0
    return med_views > 0 and r["views"] >= 2 * med_views


def group_audios(platform, rows, cfg, days, extra_meta=None):
    """Agrupa videos por audio ID y puntua adopcion en nicho + outliers recientes."""
    extra_meta = extra_meta or {}
    topic = re.compile(cfg["topic"], re.I)
    recent_views = [r["views"] for r in rows if r["age"] <= days and r["views"] > 0]
    med_all = statistics.median(recent_views) if recent_views else 0
    buckets = collections.defaultdict(list)
    info = {}
    for r in rows:
        a = r.get("audio")
        if not a or not a.get("id") or a.get("muted"):
            continue
        aid = a["id"]
        buckets[aid].append(r)
        info.setdefault(aid, a)
    out = []
    for aid in set(buckets) | set(extra_meta):
        vids = buckets.get(aid, [])
        base = info.get(aid, dict(id=aid, name="", author="", original=False,
                                  url=f"https://www.instagram.com/reels/audio/{aid}/" if platform == "instagram" else f"https://www.tiktok.com/music/sound-{aid}"))
        m = extra_meta.get(aid) or {}
        name = m.get("name") or base.get("name") or aid
        author = m.get("author") or base.get("author") or ""
        original = m["original"] if "original" in m else bool(base.get("original"))
        recent = [r for r in vids if r["age"] <= days]
        outs = [r for r in recent if is_outlier(r, cfg, days, med_all)]
        authors = {r["author"] for r in vids if r.get("author")}
        niche_uses = sum(1 for r in vids if topic.search(r.get("title", "")))
        niche_authors = len({r["author"] for r in vids if r.get("author") and topic.search(r.get("title", ""))})
        med_v = int(statistics.median([r["views"] for r in vids])) if vids else 0
        top = max(outs or recent or vids, key=lambda r: (r.get("score") or score(r["views"], r.get("followers"), r["age"]), r["views"]), default=None)
        trending = bool(m.get("is_trending"))
        a_score = round((len(outs) * 3 + min(len(authors), 10) + min(niche_authors, 10) * 0.5) * (1.5 if trending else 1.0), 1)
        out.append(dict(platform=platform, id=aid, name=name, author=author, original=original,
                        url=base["url"], uses=len(vids), recent_uses=len(recent), authors=len(authors),
                        niche_uses=niche_uses, outliers=len(outs),
                        outlier_rate=round(100 * len(outs) / len(recent)) if recent else 0,
                        median_views=med_v, top_url=top["url"] if top else "",
                        is_trending=trending, trend_rank=m.get("trend_rank"),
                        total_reels=m.get("total_reels"), score=a_score))
    out.sort(key=lambda x: (-x["score"], -x["outliers"], -x["authors"], -x["median_views"]))
    return out


def pick_audio_seeds(rows, cfg, days, max_audios=5):
    """Elige los mejores candidatos a verificar: 1) multiples autores con alcance, 2) outliers/musica con mas vistas."""
    grouped = group_audios("seed", rows, cfg, days)
    eligible = [g for g in grouped if g["outliers"] > 0 or g["median_views"] >= cfg["min_views"]]
    ranked = sorted(eligible, key=lambda x: (-(x["authors"] >= 2 and x["median_views"] >= cfg["min_views"]), -x["outliers"], -x["authors"], x["original"], -x["median_views"]))
    return [g["id"] for g in ranked][:max_audios]


def tiktok(cfg, days, limit):
    since = (dt.date.today() - dt.timedelta(days=days)).isoformat()
    items = apify(ACTORS["tiktok"], {"hashtags": cfg["tiktok"], "resultsPerPage": limit, "oldestPostDateUnified": since, "scrapeAdditionalAuthorMeta": True})
    return parse_tiktok(items)


def tiktok_audio_check(audio_ids, cfg, days, per_audio, block):
    if not audio_ids:
        return [], "sin audios candidatos"
    urls = [f"https://www.tiktok.com/music/sound-{aid}" for aid in audio_ids]
    items = apify(ACTORS["tiktok_sound"], {"musics": urls, "resultsPerPage": per_audio})
    rows = [r for r in parse_tiktok(items) if not block.search(f"{r['title']} {r['author']}")]
    return group_audios("tiktok", rows, cfg, days), f"{len(audio_ids)} sonidos verificados ({len(rows)} videos)"


def instagram(cfg, days, limit):
    items = apify(ACTORS["instagram"], {"hashtags": cfg["instagram"], "resultsType": "reels", "resultsLimit": limit})
    return parse_instagram(items)


def instagram_audio_check(audio_ids, cfg, days, per_audio, block):
    if not audio_ids:
        return [], "sin audios candidatos"
    items = apify(ACTORS["instagram_audio"], {"trackIds": audio_ids, "includeReelsUsingSound": True,
                                              "maxReelsPerSound": per_audio, "postedWithinDays": days})
    raw_rows, meta = parse_ig_audio_rows(items, days)
    rows = [r for r in raw_rows if not block.search(f"{r['title']} {r['author']}")]
    return group_audios("instagram", rows, cfg, days, extra_meta=meta), f"{len(audio_ids)} sonidos verificados ({len(rows)} reels recientes)"


def reddit(cfg, days, limit):
    t = "day" if days <= 1 else "week" if days <= 7 else "month"
    items = apify(ACTORS["reddit"], {"startUrls": [{"url": f"https://www.reddit.com/r/{s}/top/?t={t}"} for s in cfg["reddit"]], "maxItems": limit * len(cfg["reddit"]),
                                     "maxPostCount": limit, "skipComments": True, "skipUserPosts": True, "skipCommunity": True})
    return [dict(title=i.get("title", ""), author=i.get("parsedCommunityName") or i.get("communityName", "?"), views=(i.get("upVotes") or 0) * 10 + (i.get("numberOfComments") or 0) * 20,
                 followers=None, age=age(i.get("createdAt")), url=i.get("url", "")) for i in items if i.get("dataType", "post") == "post"]


PLATFORMS = {"youtube": youtube, "tiktok": tiktok, "instagram": instagram, "reddit": reddit}


def concentration(rows, top_n=5):
    """Devuelve (autores_unicos, top_n_share_pct) sobre las vistas de rows."""
    by_author = collections.Counter()
    for r in rows:
        by_author[r["author"]] += max(0, int(r.get("views") or 0))
    total = sum(by_author.values())
    if not total:
        return len(by_author), 0.0
    top_views = sum(v for _, v in by_author.most_common(top_n))
    return len(by_author), round(100.0 * top_views / total, 1)


def render(niche, results, audios=None, audio_notes=None):
    md = [f"# Tendencias {niche} - {dt.date.today()}\n"]
    allrows = []
    for p, (rows, note) in results.items():
        md.append(f"## {p}\n")
        if note:
            md.append(f"_{note}_\n")
        for r in rows:
            r.setdefault("score", score(r["views"], r.get("followers"), r["age"]))
        rows.sort(key=lambda r: -r["score"])
        allrows += [(r["title"], r["author"]) for r in rows]
        if not rows:
            continue
        uniq_authors, top5_pct = concentration(rows, 5)
        md.append(f"_Señal de espacio: {len(rows)} resultados · {uniq_authors} autores distintos · Top-5 concentra {top5_pct}% de vistas_\n")
        if p in YT_SECTIONS:
            top = shown(p, rows)
            md.append(f"_Se muestran {len(top)} de {len(rows)}; el resto esta en el CSV._\n")
            md.append("| score | base | vistas | vistas/subs | subs | repetible | likes % | dias | idioma | autor | idea | link |\n|---|---|---|---|---|---|---|---|---|---|---|---|")
            for r in top:
                likes = f"{r['likes']:.1f}" + (" BAJO" if low_likes(r) else "") if "likes" in r else "-"
                author = r["author"].replace("|", "/") + (" (ref)" if r["ref"] else "")
                base, subs = (f"{int(r[k]):,}" if r[k] is not None else "-" for k in ("base", "subs"))
                repeat = ("SI " if r["repeatable"] else "") + r["next"] if r["base"] else "-"
                md.append(f"| {r['score'] or 'nuevo'} | {base} | {r['views']:,} | {'-' if r['reach'] is None else r['reach']} | {subs} | {repeat} | {likes} | {r['age']:.0f} | {r['lang']} | {author} | {r['title'][:90].replace('|', '/')} | {r['url']} |")
        else:
            md.append("| score | vistas | dias | autor | idea | link |\n|---|---|---|---|---|---|")
            for r in rows[:25]:
                md.append(f"| {r['score']} | {r['views']:,} | {r['age']:.1f} | {r['author'].replace('|', '/')} | {r['title'][:90].replace('|', '/')} | {r['url']} |")
        md.append("")
    if audios is not None:
        md.append("## Audios en tendencia (TikTok / Instagram)\n")
        if audio_notes:
            md.append(f"_{' | '.join(audio_notes)}_\n")
        if audios:
            md.append("| plat | score | usos | autores | nicho | outliers | % out | med vistas | tipo | audio | top video |\n|---|---|---|---|---|---|---|---|---|---|---|")
            for a in audios[:25]:
                label = f"{a['name']} - {a['author']}" if a["author"] and a["author"].lower() not in a["name"].lower() else a["name"]
                label = label[:60].replace("|", "/")
                if a.get("total_reels"):
                    label += f" ({a['total_reels']:,} reels total)"
                tipo = "TRENDING" if a.get("is_trending") else ("orig" if a["original"] else "música")
                top = f"[video]({a['top_url']})" if a["top_url"] else "-"
                md.append(f"| {a['platform']} | {a['score']} | {a['uses']} | {a['authors']} | {a['niche_uses']} | {a['outliers']} | {a['outlier_rate']}% | {a['median_views']:,} | {tipo} | [{label}]({a['url']}) | {top} |")
            md.append("")
        else:
            md.append("_ninguno_\n")
    md.append("## Formatos repetidos (frases en 3+ autores distintos)\n")
    md += [f"- **{p}** ({n} autores)" for p, n in phrases(allrows)] or ["_ninguno_"]
    md.append("\nScore YouTube: vistas / mediana de los 10 videos anteriores del mismo canal y formato (entra desde 2x; los de menos de 7 dias, con un umbral menor porque aun suman vistas). Repetible = SI cuando 3 o mas de los 10 videos siguientes tambien llegan a 2x esa base. Rupturas de formato: los repetibles. Canales pequeños: menos de 100.000 suscriptores y vistas de al menos 5x sus suscriptores actuales. Nuevo = sin 5 videos anteriores: se puntua por vistas/suscriptores (desde 2x); si ese dato falta, bastan 3 videos anteriores como base provisional. Likes BAJO es un aviso, no descarta. Idioma: estimado con los titulos del canal. La lista completa esta en el CSV de la misma fecha. TikTok: vistas/seguidores. Instagram y Reddit: vistas por dia/1000 (Reddit usa votos como proxy). Audio score: (outliers recientes * 3 + autores unicos [max 10] + autores en nicho [max 10] * 0.5) * 1.5 si Instagram lo marca TRENDING.")
    return "\n".join(md)


def selftest():
    b = re.compile(r"\bsigma\b|\bdemon hunters\b", re.I)
    assert b.search("Kpop Demon Hunters escape") and b.search("SIGMA steve") and not b.search("Steve builds a house")
    assert score(500000, 2000, 3) == 250.0
    assert score(1000, 0, 2) == 0.5
    t = [("minecraft but sharks", "a"), ("sharks attack village", "b"), ("sharks in minecraft", "c"), ("other thing", "d")]
    assert phrases(t, 3) == [] and phrases([("zombie house build", x) for x in "abc"], 3)[0][1] == 3
    cfg = dict(topic="minecraft", min_views=1000, min_like_pct=dict(UULF=1.0, UUSH=1.5))
    now = time.time()
    v = lambda views, days=1, title="minecraft x", **k: dict(title=title, views=views, ts=now - days * 86400, url=f"https://www.youtube.com/watch?v={title[:3]}{views:08d}", **k)
    ctx = lambda rows, days=30, subs=None, ref=False: context(dict(name="a", subs=subs, formats=dict(UULF=dict(videos=rows))), "UULF", days, cfg, ref)
    run = lambda rows, *a, **k: outliers(ctx(rows, *a, **k))[0]
    step = lambda rows, *a, **k: judge(ctx(rows, *a, **k), 0)[1]
    old = [v(1000, 90)] * 10
    assert run([v(5000, 20)] + old)[0]["score"] == 5
    assert step([v(5000, 40)] + old) == "ventana" and step([v(1500, 7.5)] + old) == "umbral: rendimiento normal" and step([v(5000, title="minecraft игра")] + old) == "otro alfabeto"
    assert step([v(5000, title="cooking")] + [v(1000, 90, "cooking")] * 10) == "tema"
    assert run([v(5000, title="Does It Craft?")] + old), "un titulo sin la palabra clave entra si el canal es del nicho"
    assert low_likes(run([v(5000, likes=0.5)] + old)[0]) and not low_likes(run([v(5000, likes=2)] + old)[0]), "los likes bajos marcan, no descartan"
    # La base son solo los 10 anteriores: ni los siguientes ni los mas viejos la mueven
    assert run([v(90000, 2)] * 5 + [v(5000, 20)] + old + [v(90000, 300)] * 20)[-1]["score"] == 5
    # Un video de un dia entra con menos vistas que uno maduro
    assert run([v(1500, 0.5)] + old) and not run([v(1500, 20)] + old)
    # Formato repetible: 3 de los siguientes tambien llegan a 2x la base; superarla por poco no cuenta
    hit = lambda later: next(r for r in run([v(x, 20) for x in later] + [v(5000, 25)] + old) if r["views"] == 5000)
    assert hit([2500, 2500, 900, 2500])["repeatable"] and hit([2500, 2500, 900, 2500])["next"] == "3/4"
    assert not hit([1200] * 8 + [2500, 2500])["repeatable"]
    # Canal con pocos videos: vistas contra suscriptores; sin ninguno de los dos datos se cuenta aparte
    assert run([v(39000)] + old[:4])[0]["score"] == 39 and run([v(39000)] + old[:4], subs=500)[0]["base"] is None and step([v(39000)] + old[:2]) == "umbral: sin base ni suscriptores"
    assert run([v(6000)], subs=399)[0]["small"] and not run([v(6000)], subs=200000) and step([v(6000)]) == "umbral: sin base ni suscriptores"
    label = lambda t: f'"description":"I missed it by like 2 subscribers","simpleText":"56 subscribers","accessibilityLabel":"{t} subscribers"'
    assert [parse_subs(label(t)) for t in ("3.13 thousand", "1.28M", "66.2K", "987", "1.2 million")] == [3130, 1280000, 66200, 987, 1200000]
    assert parse_subs('"description":"I missed it by like 2 subscribers","simpleText":"56 subscribers"') is None
    assert ctx([v(1, title="esse monstro não é meu", text="")] + [v(1, title="this is in the my")] * 9)["lang"] == "pt", "el listado traduce titulos; manda el feed"
    assert now - listing_time(now - 365 * 86400, now) > 365 * 86400 and listing_time(now - 335 * 86400, now) == now - 335 * 86400
    assert [language([t]) for t in ("Mi mascota en Minecraft pero es una pizza", "I made the best mod in Minecraft", "Однажды в КОРОБКЕ", "Minecraft")] == ["es", "en", "otro", "?"]
    # Cache: lo nuevo delante, lo viejo detras, y se conservan fecha exacta y likes
    saved = [dict(url=u, views=1, ts=t, likes=3) for u, t in (("b", 500), ("borrado", 450), ("c", 400), ("d", 300))]
    assert merge([dict(url="a", title="Mobs son cofres", ts=1)], [dict(url="a", title="Mobs are chests", views=2, ts=9)])[0]["title"] == "Mobs son cofres"
    m = merge(saved, [dict(url="a", views=9, ts=900), dict(url="b", views=7, ts=999), dict(url="c", views=5, ts=999)])
    assert [r["url"] for r in m] == ["a", "b", "c", "d"] and (m[1]["views"], m[1]["ts"], m[1]["likes"]) == (7, 500, 3)
    f = add_feed(m, [dict(url="a", title="t", views=10, likes=2, text="x" * 900, age=1), dict(url="z", title="t", views=1, likes=2, text="", age=0)])
    assert [r["url"] for r in f] == ["z", "a", "b", "c", "d"] and f[1]["views"] == 10 and len(f[1]["text"]) == 500
    # Un canal que falla se cuenta y conserva lo guardado; uno sin pestaña de Shorts no es un fallo
    chans = {c: dict(formats={"UULF": dict(videos=[dict(url="u", views=1, ts=1)], full=now)}) for c in ("UCok", "UCmal", "UCsin")}
    def fake_ytdlp(args):
        if "results?" in args[0]:
            return [dict(id="colaboracion", channel_id=None), dict(id="normal", channel_id="UCnormal")], []
        if "@Dueño" in urllib.parse.unquote(args[0]):
            return [dict(playlist_channel_id="UCcolab", playlist_uploader_id="@dueño")], []
        return [dict(playlist_channel_id="UCok", playlist_channel="ok", id="v1", title="t", view_count=5, timestamp=now)], ["ERROR: UCmal: HTTP Error 500", "ERROR: UCsin: This channel does not have a videos tab"]
    real = globals()["ytdlp"], globals()["get"]
    globals().update(ytdlp=fake_ytdlp, get=lambda url, source: json.dumps(dict(author_url="https://www.youtube.com/@Due%C3%B1o")).encode())
    try:
        assert history(chans, ["UCok", "UCmal", "UCsin"]) == {("UCmal", "UULF"): "ERROR: UCmal: HTTP Error 500"}
        located = {}
        assert discover(dict(youtube=["q"]), located, 5)[0] == {"UCnormal", "UCcolab"} and located["UCcolab"]["via"].endswith("en colaboracion")
    finally:
        globals().update(ytdlp=real[0], get=real[1])
    globals()["ytdlp"] = lambda args: ([dict(playlist_channel_id="UCes", id="v1", title="Los mobs son cofres")], [])
    try:
        local = {"UCes": dict(formats=dict(UULF=dict(videos=[dict(url=video_url("UULF", "v1"), title="Mobs are chests"), dict(url="n", title="Me convertí en el mob pero con mi hermano", text="")])))}
        assert spanish_titles(local, ["UCes"]) == [] and local["UCes"]["formats"]["UULF"]["videos"][0]["title"] == "Los mobs son cofres"
    finally:
        globals()["ytdlp"] = real[0]
    assert chans["UCmal"]["formats"]["UULF"]["videos"][0]["url"] == "u" and chans["UCok"]["formats"]["UULF"]["videos"][0]["views"] == 5
    y = render("minecraft", {YT_YEAR: (run([v(5000, likes=0.5)] + old), None), YT_SMALL: (run([v(6000)], subs=399), None)})
    assert "| 5.0 | 1,000 | 5,000 |" in y and "0.5 BAJO" in y and "| nuevo | - | 6,000 | 6.0 | 399 | - |" in y
    # Audio scouting: multi-autor con outliers debe superar a spam de 1 solo autor
    mk = lambda aid, auth, views, fans=1000, days=2, title="minecraft edit", orig=False, muted=False: dict(
        title=title, author=auth, views=views, followers=fans, age=days, url=f"https://x/{auth}/{aid}",
        audio=dict(id=aid, name=f"song-{aid}", author="art", original=orig, muted=muted, url=f"https://a/{aid}"))
    arows = [mk("hot", f"u{i}", 50000) for i in range(3)] + [mk("spam", "solo", 500, orig=True) for _ in range(5)] + [mk("muted", "m1", 90000, muted=True)]
    ga = group_audios("tiktok", arows, cfg, 7)
    assert [g["id"] for g in ga] == ["hot", "spam"] and ga[0]["outliers"] == 3 and ga[0]["authors"] == 3 and ga[1]["outliers"] == 0
    assert pick_audio_seeds(arows, cfg, 7, max_audios=1) == ["hot"]
    # IG audio check parser + median outlier detection
    ig_raw = [{"rowType": "sound", "trackId": "99", "title": "Trendy", "artist": "DJ", "isOriginalAudio": False, "isTrending": True, "totalReelsUsingSound": 12000},
              {"rowType": "reel", "soundTrackId": "99", "soundTitle": "Trendy", "reelCaption": "minecraft build", "creatorUsername": "a", "playCount": 10000, "reelUrl": "https://ig/1"},
              {"rowType": "reel", "soundTrackId": "99", "soundTitle": "Trendy", "reelCaption": "minecraft mod", "creatorUsername": "b", "playCount": 50000, "reelUrl": "https://ig/2"},
              {"rowType": "reel", "soundTrackId": "99", "soundTitle": "Trendy", "reelCaption": "minecraft pvp", "creatorUsername": "c", "playCount": 5000, "reelUrl": "https://ig/3"},
              {"error": "track_not_found", "source": "00"}]
    ig_rows, ig_meta = parse_ig_audio_rows(ig_raw, 7)
    ig_g = group_audios("instagram", ig_rows, cfg, 7, extra_meta=ig_meta)
    assert len(ig_g) == 1 and ig_g[0]["is_trending"] and ig_g[0]["outliers"] == 1 and ig_g[0]["total_reels"] == 12000
    assert "## Audios en tendencia" in render("minecraft", {}, audios=ig_g, audio_notes=["test"])
    # Concentracion Top-5: 10 autores iguales -> Top-5 = 50.0%
    c_rows = [dict(title=f"v{i}", author=f"a{i}", views=1000, age=2, url="") for i in range(10)]
    assert concentration(c_rows, 5) == (10, 50.0)
    assert "Top-5 concentra 50.0% de vistas" in render("minecraft", {"tiktok": (c_rows, None)})
    print("selftest OK")


def blocklist(raw_cfg):
    return re.compile("|".join(rf"\b{re.escape(w)}\b" for w in raw_cfg["_exclude"]), re.I)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--niche")
    ap.add_argument("--platforms", default="youtube,tiktok,instagram,reddit")
    ap.add_argument("--days", type=int, default=7)
    ap.add_argument("--limit", type=int, default=25)
    ap.add_argument("--audios", action="store_true", help="Verifica los audios candidatos en TikTok/Instagram (consume creditos Apify extra)")
    ap.add_argument("--max-audios", type=int, default=5, help="Tope de sonidos candidatos por plataforma cuando --audios esta activo")
    ap.add_argument("--explicar", metavar="URL", help="Dice en que paso se cayo un video de YouTube")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    raw_cfg = json.loads(CFG.read_text(encoding="utf-8"))
    if a.explicar:
        for name in [a.niche] if a.niche else [k for k in raw_cfg if not k.startswith("_")]:
            print(explain(a.explicar, name, {**raw_cfg[name], "block": blocklist(raw_cfg)}, a.days))
        return
    load_env()
    niche = raw_cfg[a.niche]
    block = niche["block"] = blocklist(raw_cfg)
    wanted = [p for p in a.platforms.split(",") if p in PLATFORMS]
    audio_pool = {}

    def run(p):
        try:
            got = PLATFORMS[p](niche, a.days, a.limit)
            sections = got if isinstance(got, dict) else {p: (got, None)}
            cleaned = {k: ([r for r in rows if not block.search(f"{r['title']} {r['author']}")], note) for k, (rows, note) in sections.items()}
            if p in ("tiktok", "instagram"):
                audio_pool[p] = cleaned[p][0]
            if p == "instagram":
                cleaned[p] = ([r for r in cleaned[p][0] if r["age"] <= a.days], cleaned[p][1])
            return cleaned
        except Exception as e:
            return {p: ([], f"No disponible: {str(e)[:160]}")}

    with ThreadPoolExecutor(len(wanted)) as ex:
        results = {k: v for part in ex.map(run, wanted) for k, v in part.items()}

    audios, audio_notes = None, []
    if audio_pool:
        audios = []
        if a.audios:
            checks = {"tiktok": tiktok_audio_check, "instagram": instagram_audio_check}
            def check_audio(p):
                seeds = pick_audio_seeds(audio_pool[p], niche, a.days, a.max_audios)
                try:
                    return p, *checks[p](seeds, niche, a.days, 20, block)
                except Exception as e:
                    return p, [], f"error verificando audios: {str(e)[:120]}"
            with ThreadPoolExecutor(len(audio_pool)) as ex:
                for p, rows, note in ex.map(check_audio, audio_pool):
                    audios += rows
                    audio_notes.append(f"{p}: {note}")
        else:
            for p, rows in audio_pool.items():
                audios += group_audios(p, rows, niche, a.days)
            audio_notes.append("Extraídos de los videos ya consultados (sin costo extra). Usa --audios para verificar outliers recientes en la página de cada sonido.")
        audios.sort(key=lambda x: (-x["score"], -x["outliers"], -x["authors"], -x["median_views"]))

    out = ROOT / niche["project"] / "trends" / f"{dt.date.today()}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render(a.niche, results, audios=audios, audio_notes=audio_notes), encoding="utf-8")
    print(out)
    videos = {r["url"]: r for p in YT_SECTIONS for r in results.get(p, ([], None))[0]}
    if videos:
        table = out.with_name(f"{out.stem}-outliers.csv")
        fields = ["formato", "score", "base", "views", "reach", "subs", "repeatable", "next", "small", "likes", "likes_bajos", "age", "lang", "author", "title", "url", "via"]
        with table.open("w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fields, extrasaction="ignore")
            w.writeheader()
            w.writerows({**r, "age": round(r["age"], 1), "likes_bajos": low_likes(r), "formato": "short" if "/shorts/" in r["url"] else "largo"} for r in sorted(videos.values(), key=lambda r: -r["score"]))
        print(table)


if __name__ == "__main__":
    main()
