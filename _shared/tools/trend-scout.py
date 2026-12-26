#!/usr/bin/env python3
"""Rastreo de tendencias: YouTube long form y Shorts (yt-dlp + RSS, gratis) + TikTok/Instagram/Reddit (Apify).

Uso: python trend-scout.py --niche minecraft|agency [--platforms youtube,tiktok,instagram,reddit] [--days 7] [--audios] [--max-audios 5]
Salida: <proyecto>/trends/YYYY-MM-DD.md. Token Apify: APIFY_TOKEN en el entorno o en .env de la raiz.
"""
import argparse, collections, datetime as dt, json, os, re, statistics, subprocess, sys, time, urllib.error, urllib.parse, urllib.request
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
NS = {"a": "http://www.w3.org/2005/Atom", "m": "http://search.yahoo.com/mrss/"}
YT_FORMATS = {"UULF": ("youtube long form", 30), "UUSH": ("youtube shorts", 7)}
YT_SECTIONS = {name for name, _ in YT_FORMATS.values()}
SEARCH_FILTERS = ("CAMSBAgEEAE%3D", "EgQIAxAB")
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


def feed(channel, prefix):
    """None = el canal no tiene ese formato (404)."""
    url = f"https://www.youtube.com/feeds/videos.xml?playlist_id={prefix}{channel[2:]}"
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url, timeout=20) as r:
                return parse_feed(r.read())
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if attempt == 2:
                raise
        time.sleep(1 + attempt)


def outliers(rows, days, cfg, is_ref, min_like):
    """Puntua cada video contra la mediana de los demas del canal; devuelve (validos, motivos de descarte)."""
    kept, dropped = [], collections.Counter()
    topic = re.compile(cfg["topic"], re.I)
    for r in rows:
        if r["age"] > days:
            continue
        others = [o["views"] for o in rows if o is not r]
        if len(others) < 5:
            dropped["canal con menos de 6 videos"] += 1
        elif r["likes"] < min_like:
            dropped[f"con menos de {min_like}% de likes"] += 1
        elif re.search(r"[\u0400-\u04ff\u0600-\u06ff\u0900-\u0dff\u0e00-\u0e7f\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7af]", r["title"]):
            dropped["otro idioma"] += 1
        elif not is_ref and not topic.search(r["title"] + " " + r["text"]):
            dropped["fuera de tema"] += 1
        elif r["views"] < cfg["min_views"] or r["views"] < 2 * statistics.median(others):
            dropped["rendimiento normal"] += 1
        else:
            kept.append({**r, "score": round(r["views"] / max(statistics.median(others), 1), 1), "ref": is_ref})
    return kept, dropped


def youtube(cfg, days, limit):
    refs = set(cfg["youtube_channels"].values())

    def search(job):
        q, sp = job
        out = subprocess.run(["yt-dlp", f"https://www.youtube.com/results?search_query={urllib.parse.quote(q)}&sp={sp}", "--flat-playlist",
                              "--playlist-end", str(limit), "--dump-json", "--no-warnings"], capture_output=True, text=True, encoding="utf-8", errors="replace")
        return [json.loads(l)["channel_id"] for l in out.stdout.splitlines() if l.startswith("{") and json.loads(l).get("channel_id")]

    with ThreadPoolExecutor(6) as ex:
        jobs = [(q, sp) for q in cfg["youtube"] for sp in SEARCH_FILTERS]
        found = list(ex.map(search, jobs))
    channels = refs | {c for f in found for c in f}

    def fetch(job):
        try:
            return job, feed(*job), None
        except Exception as e:
            return job, None, e

    with ThreadPoolExecutor(8) as ex:
        feeds = list(ex.map(fetch, [(c, p) for c in sorted(channels) for p in YT_FORMATS]))
    failed = sum(1 for *_, e in feeds if e)
    if failed == len(feeds):
        raise RuntimeError(f"todos los feeds fallaron: {feeds[0][2]}")
    sections = {}
    for prefix, (name, min_days) in YT_FORMATS.items():
        kept, dropped = [], collections.Counter()
        for (c, p), rows, _ in feeds:
            if p == prefix and rows:
                k, d = outliers(rows, max(days, min_days), cfg, c in refs, cfg["min_like_pct"][prefix])
                kept += k
                dropped += d
        note = f"{len(channels)} canales, ultimos {max(days, min_days)} dias. Busquedas vacias: {sum(not f for f in found)}/{len(found)}. Feeds con error: {failed}/{len(feeds)}. Descartados: "
        sections[name] = kept, note + (", ".join(f"{n} {k}" for k, n in dropped.most_common()) or "0")
    return sections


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
        md.append("| score | vistas | likes % | dias | autor | idea | link |\n|---|---|---|---|---|---|---|")
        per_author = collections.Counter()
        top = []
        for r in rows:
            per_author[r["author"]] += 1
            if p not in YT_SECTIONS or per_author[r["author"]] <= 2:
                top.append(r)
        for r in top[:25]:
            likes = f"{r['likes']:.1f}" if "likes" in r else "-"
            author = r["author"].replace("|", "/") + (" (ref)" if r.get("ref") else "")
            md.append(f"| {r['score']} | {r['views']:,} | {likes} | {r['age']:.1f} | {author} | {r['title'][:90].replace('|', '/')} | {r['url']} |")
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
    md.append("\nScore YouTube: vistas / mediana de los otros videos recientes del mismo canal y formato. TikTok: vistas/seguidores. Instagram y Reddit: vistas por dia/1000 (Reddit usa votos como proxy). Audio score: (outliers recientes * 3 + autores unicos [max 10] + autores en nicho [max 10] * 0.5) * 1.5 si Instagram lo marca TRENDING.")
    return "\n".join(md)


def selftest():
    b = re.compile(r"\bsigma\b|\bdemon hunters\b", re.I)
    assert b.search("Kpop Demon Hunters escape") and b.search("SIGMA steve") and not b.search("Steve builds a house")
    assert score(500000, 2000, 3) == 250.0
    assert score(1000, 0, 2) == 0.5
    t = [("minecraft but sharks", "a"), ("sharks attack village", "b"), ("sharks in minecraft", "c"), ("other thing", "d")]
    assert phrases(t, 3) == [] and phrases([("zombie house build", x) for x in "abc"], 3)[0][1] == 3
    cfg = dict(topic="minecraft", min_views=1000)
    v = lambda views, likes=4, title="minecraft x", days=1: dict(title=title, author="a", views=views, likes=likes, age=days, url="", text="")
    base = [v(1000, days=90) for _ in range(6)]
    assert outliers([v(5000)] + base, 7, cfg, False, 1.5)[0][0]["score"] == 5
    for bad in (v(5000, likes=0.5), v(1500), v(5000, title="cooking"), v(5000, title="minecraft игра"), v(5000, days=40)):
        assert outliers([bad] + base, 7, cfg, False, 1.5)[0] == []
    assert outliers([v(5000, title="Does It Craft?")] + base, 7, cfg, True, 1.5)[0]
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
    assert "Top-5 concentra 50.0% de vistas" in render("minecraft", {"youtube shorts": (c_rows, None)})
    print("selftest OK")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--niche")
    ap.add_argument("--platforms", default="youtube,tiktok,instagram,reddit")
    ap.add_argument("--days", type=int, default=7)
    ap.add_argument("--limit", type=int, default=25)
    ap.add_argument("--audios", action="store_true", help="Verifica los audios candidatos en TikTok/Instagram (consume creditos Apify extra)")
    ap.add_argument("--max-audios", type=int, default=5, help="Tope de sonidos candidatos por plataforma cuando --audios esta activo")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    load_env()
    raw_cfg = json.loads(CFG.read_text(encoding="utf-8"))
    niche = raw_cfg[a.niche]
    block = re.compile("|".join(rf"\b{re.escape(w)}\b" for w in raw_cfg["_exclude"]), re.I)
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


if __name__ == "__main__":
    main()
