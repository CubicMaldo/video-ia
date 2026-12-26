"""Coste y consumo de tokens de un episodio por subsesión (Claude Code y Antigravity).

Uso, desde la carpeta de la suite:
    python ..\\_shared\\tools\\token-report.py ep04
    python ..\\_shared\\tools\\token-report.py ep04 --source claude
    python ..\\_shared\\tools\\token-report.py ep04 --source antigravity

- Claude Code: lee ~/.claude/projects/<suite>/*.jsonl (+ subagentes) y calcula USD equivalentes
  con tarifas de API del 2026-12-22 (la suscripción no cobra así).
- Antigravity: lee ~/.gemini/antigravity/brain/*/.system_generated/logs/transcript.jsonl (+ subagentes
  enlazados por invoke_subagent) y reporta tokens exactos (nuevo, caché, escrito, pico y cambios de modelo),
  sin inventar tarifas USD para modelos internos sin tabla pública.
"""
from __future__ import annotations

import argparse
import collections
import json
import re
import sys
from pathlib import Path

RATES = {"opus": (4, 8, 0.20, 20), "sonnet": (2, 4, 0.10, 10)}
KEYS = ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens")
REWRITE = 140_000
UUID_RE = re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", re.IGNORECASE)


def rows(path: Path) -> list[dict]:
    with path.open(encoding="utf-8", errors="replace") as lines:
        out = []
        for line in lines:
            line = line.strip()
            if not line:
                continue
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError:
                continue
        return out


def calls_in(data: list[dict]) -> dict[str, dict]:
    return {r["message"]["id"]: r for r in data if r.get("type") == "assistant" and "usage" in r.get("message", {})}


def price(row: dict) -> dict[str, float] | None:
    """USD de una llamada Claude Code por concepto; None si su modelo no tiene tarifa."""
    rate = next((v for k, v in RATES.items() if k in row["message"]["model"]), None)
    usage = row["message"]["usage"]
    return rate and {n: (usage.get(k) or 0) * p / 1e6 for n, k, p in zip(("entrada", "nuevo", "releído", "escrito"), KEYS, rate)}


def report_claude(needle: str, folder: Path) -> bool:
    sessions = []
    if folder.is_dir():
        for path in folder.glob("*.jsonl"):
            data = rows(path)
            titles = [r["customTitle"] for r in data if r.get("customTitle")]
            if any(needle.lower() in t.lower() for t in titles):
                calls = calls_in(data)
                if calls:
                    helpers = {}
                    sub_dir = path.with_suffix("")
                    if sub_dir.is_dir():
                        for extra in sub_dir.rglob("*.jsonl"):
                            helpers.update(calls_in(rows(extra)))
                    sessions.append((path.stat().st_mtime, titles[-1], calls, helpers))
    if not sessions:
        return False

    seen, total, table, rewrites, unknown = set(), collections.Counter(), [], [], set()
    for _, title, calls, helpers in sorted(sessions, key=lambda s: s[0]):
        cost, own, peak, previous, aside = collections.Counter(), 0, 0, None, 0.0
        for key, row in calls.items():
            model, usage = row["message"]["model"], row["message"]["usage"]
            changed, previous = previous not in (None, model), model
            if key in seen:
                continue
            seen.add(key)
            spend = price(row)
            if spend is None:
                unknown.add(model)
                continue
            tokens = [usage.get(k) or 0 for k in KEYS]
            own += 1
            peak = max(peak, sum(tokens[:3]))
            cost.update(spend)
            if tokens[1] > REWRITE:
                why = "cambio de modelo" if changed else "pausa larga o contexto nuevo"
                rewrites.append(f"  {title}, {row['timestamp'][:16]}Z: {tokens[1] // 1000}k, {spend['nuevo']:.2f} USD, {why}")
        for key, row in helpers.items():
            if key in seen:
                continue
            seen.add(key)
            spend = price(row)
            if spend is None:
                unknown.add(row["message"]["model"])
                continue
            cost.update(spend)
            aside += sum(spend.values())
        total += cost
        table.append((title, own, peak, cost, aside))

    spent = sum(total.values()) or 1
    print("== Claude Code (equivalente API USD) ==")
    print(f"{'USD':>6} {'%':>4} {'llam.':>5} {'pico':>5} {'nuevo':>6} {'relee':>6} {'escr.':>6} {'subag.':>6}  sesión")
    for title, own, peak, cost, aside in table:
        value = sum(cost.values())
        print(f"{value:6.2f} {value / spent:4.0%} {own:5} {peak // 1000:4}k {cost['nuevo']:6.2f} {cost['releído']:6.2f} {cost['escrito']:6.2f} {aside:6.2f}  {title}")
    print(f"{spent:6.2f} total, {sum(t[4] for t in table):.2f} de subagentes: " + ", ".join(f"{k} {v / spent:.0%}" for k, v in total.items()))
    print("Conversación guardada otra vez entera:" if rewrites else "Sin conversaciones guardadas otra vez enteras.", *rewrites, sep="\n")
    if unknown:
        print("Sin tarifa, no sumados:", ", ".join(sorted(unknown)))
    return True


def parse_antigravity_rows(data: list[dict]) -> dict:
    """Extrae métricas de tokens, título, modelos, saltos y subagentes de un transcript.jsonl de Antigravity."""
    title = ""
    calls = 0
    new_in = 0
    cache_rd = 0
    out_tok = 0
    peak = 0
    models: list[str] = []
    switches: list[str] = []
    rewrites: list[str] = []
    prev_model: str | None = None
    subagent_ids: list[str] = []
    expect_subagent_id = False
    searchable_parts: list[str] = []

    for r in data:
        src, rtype = r.get("source"), r.get("type")
        content = r.get("content") or ""
        if src == "USER_EXPLICIT" and rtype == "USER_INPUT" and isinstance(content, str):
            clean = re.sub(r"</?USER_REQUEST>", "", content.split("<ADDITIONAL_METADATA")[0])
            clean = " ".join(clean.strip().split())
            if clean:
                searchable_parts.append(clean)
                if not title:
                    title = clean[:64]

        tool_calls = r.get("tool_calls") or []
        if any(tc.get("name") == "invoke_subagent" for tc in tool_calls):
            expect_subagent_id = True
        elif expect_subagent_id and rtype == "GENERIC" and isinstance(content, str):
            for cid in UUID_RE.findall(content):
                if cid not in subagent_ids:
                    subagent_ids.append(cid)
            expect_subagent_id = False

        if rtype == "PLANNER_RESPONSE" and (r.get("input_tokens") or r.get("cache_read_tokens") or r.get("output_tokens")):
            inp = int(r.get("input_tokens") or 0)
            crd = int(r.get("cache_read_tokens") or 0)
            out = int(r.get("output_tokens") or 0)
            model = str(r.get("model") or "desconocido")
            calls += 1
            new_in += inp
            cache_rd += crd
            out_tok += out
            peak = max(peak, inp + crd)
            if model not in models:
                models.append(model)
            if prev_model is not None and prev_model != model:
                ts = str(r.get("created_at") or "")[:16]
                switches.append(f"{ts}: {prev_model} -> {model}")
            if inp > REWRITE:
                ts = str(r.get("created_at") or "")[:16]
                why = "cambio de modelo" if (prev_model is not None and prev_model != model) else "pausa larga o contexto nuevo"
                rewrites.append(f"{ts}: {inp // 1000}k nuevo ({why})")
            prev_model = model

    return {
        "title": title or "(sin prompt)",
        "calls": calls,
        "new_in": new_in,
        "cache_rd": cache_rd,
        "out": out_tok,
        "peak": peak,
        "models": models,
        "switches": switches,
        "rewrites": rewrites,
        "subagents": subagent_ids,
        "search_text": "\n".join(searchable_parts),
    }


def report_antigravity(needle: str, brain_dir: Path) -> bool:
    if not brain_dir.is_dir():
        return False

    parsed: dict[str, tuple[float, dict]] = {}
    for path in brain_dir.glob("*/.system_generated/logs/transcript.jsonl"):
        cid = path.parent.parent.parent.name
        info = parse_antigravity_rows(rows(path))
        if info["calls"] > 0:
            parsed[cid] = (path.stat().st_mtime, info)

    # Identificar qué conversaciones son hijas (subagentes) de otra sesión
    children = {sub for _, info in parsed.values() for sub in info["subagents"] if sub in parsed}
    needle_low = needle.lower()

    matched: list[tuple[float, str, dict, int]] = []
    for cid, (mtime, info) in parsed.items():
        if cid in children:
            continue
        blob = f"{cid}\n{info['search_text']}".lower()
        if needle_low not in blob:
            continue
        sub_tok = 0
        for sub_id in info["subagents"]:
            if sub_id in parsed:
                s = parsed[sub_id][1]
                sub_tok += s["new_in"] + s["cache_rd"] + s["out"]
        matched.append((mtime, cid, info, sub_tok))

    if not matched:
        return False

    print("== Antigravity (tokens exactos en miles; sin tarifa USD inventada) ==")
    print(f"{'llam.':>5} {'pico':>6} {'nuevo':>7} {'caché':>7} {'escr.':>6} {'hit%':>5} {'subag.':>7}  sesión")
    tot_new = tot_cache = tot_out = tot_sub = 0
    notes: list[str] = []
    for _, cid, info, sub_tok in sorted(matched, key=lambda x: x[0]):
        tot_new += info["new_in"]
        tot_cache += info["cache_rd"]
        tot_out += info["out"]
        tot_sub += sub_tok
        denom = info["new_in"] + info["cache_rd"]
        hit = (info["cache_rd"] / denom) if denom else 0.0
        short_id = cid[:8]
        models_tag = ",".join(info["models"])
        print(
            f"{info['calls']:5} {info['peak'] // 1000:5}k {info['new_in'] // 1000:6}k "
            f"{info['cache_rd'] // 1000:6}k {info['out'] // 1000:5}k {hit:4.0%} "
            f"{sub_tok // 1000:6}k  [{short_id}] {info['title']} ({models_tag})"
        )
        for sw in info["switches"]:
            notes.append(f"  [{short_id}] cambio de modelo {sw}")
        for rw in info["rewrites"]:
            notes.append(f"  [{short_id}] recarga >140k {rw}")

    tot_in = tot_new + tot_cache
    tot_hit = (tot_cache / tot_in) if tot_in else 0.0
    print(
        f"Total Antigravity ({len(matched)} sesión/es): nuevo {tot_new // 1000}k | "
        f"caché {tot_cache // 1000}k ({tot_hit:.0%} hit) | escrito {tot_out // 1000}k | subagentes {tot_sub // 1000}k"
    )
    if notes:
        print("Alertas de contexto / modelo:", *notes, sep="\n")
    return True


def main(argv: list[str] | None = None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Reporte de costo/tokens por episodio (Claude Code y Antigravity).")
    ap.add_argument("needle", help="Texto a buscar en el título/prompt de las sesiones (ej. ep04)")
    ap.add_argument("--source", choices=("all", "claude", "antigravity"), default="all")
    args = ap.parse_args(argv)

    claude_dir = Path.home() / ".claude" / "projects" / re.sub(r"[^A-Za-z0-9]", "-", str(Path.cwd()))
    ag_dir = Path.home() / ".gemini" / "antigravity" / "brain"

    found = False
    if args.source in ("all", "claude"):
        found = report_claude(args.needle, claude_dir) or found
    if args.source in ("all", "antigravity"):
        if found:
            print()
        found = report_antigravity(args.needle, ag_dir) or found

    if not found:
        raise SystemExit(f"Ninguna sesión con «{args.needle}» en source={args.source}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
