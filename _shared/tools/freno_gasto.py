"""Freno de gasto: hook UserPromptSubmit y PostToolUse de Claude Code para video-ia.

No escribe nada mientras el gasto es normal. Avisa una vez por pedido y nivel.
Los umbrales salen de ep05: un pedido normal usó 7 M de tokens y los de 14-17 M fueron rehacer.
"""
from __future__ import annotations

import importlib.util
import json
import re
import sys
import tempfile
from pathlib import Path

AVISO, ALTO, CONTEXTO = 8_000_000, 15_000_000, 200_000
REPITE = re.compile(r"\b(a[uú]n\b|todav[ií]a\b|otra vez\b|de nuevo\b|sigue (igual|mal|raro|sin)|como (antes )?(ya )?(se )?(corrigi|dije|ped[ií]))", re.IGNORECASE)

_spec = importlib.util.spec_from_file_location("token_report", Path(__file__).with_name("token-report.py"))
tr = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(tr)


def starts_turn(row: dict) -> bool:
    if row.get("type") != "user" or row.get("isMeta") or row.get("isCompactSummary"):
        return False
    content = row.get("message", {}).get("content")
    return isinstance(content, str) or not any(part.get("type") == "tool_result" for part in content or [])


def measure(data: list[dict]) -> tuple[str, int, int, int]:
    """Identificador del pedido actual, sus tokens, el contexto de la última llamada y las compactaciones."""
    start = max((i for i, row in enumerate(data) if starts_turn(row)), default=0)
    turn = data[start].get("uuid", "0") if data else "0"
    used = sum(row["message"]["usage"].get(k) or 0 for row in tr.calls_in(data[start:]).values() for k in tr.KEYS)
    calls = list(tr.calls_in(data).values())
    context = sum(calls[-1]["message"]["usage"].get(k) or 0 for k in tr.KEYS[:3]) if calls else 0
    return turn, used, context, sum(1 for row in data if row.get("isCompactSummary"))


def warnings(event: dict, fired: set[str]) -> list[str]:
    path = Path(event.get("transcript_path") or "")
    turn, used, context, compacts = measure(tr.rows(path) if path.is_file() else [])
    out = []

    def once(key: str, text: str) -> None:
        if key not in fired:
            fired.add(key)
            out.append(text)

    if event.get("hook_event_name") == "UserPromptSubmit":
        if REPITE.search(event.get("prompt") or ""):
            out.append(
                "FRENO DE GASTO: el usuario repite una corrección. No pruebes otra variante a ciegas: mira de cerca el defecto "
                "y la referencia real (juego, mod, imagen); si no sabes exactamente qué pide, pregúntalo antes de tocar nada."
            )
    elif used >= ALTO:
        once(
            f"{turn}:alto",
            f"FRENO DE GASTO: este pedido lleva {used // 1_000_000} M de tokens. Para ahora. Di en pocas líneas qué está hecho, "
            "qué falta, por qué está costando (pedido ambiguo, falta una referencia, rehacer lo aprobado, prueba y error) "
            "y la forma más barata de terminar. No sigas hasta que el usuario responda.",
        )
    elif used >= AVISO:
        once(
            f"{turn}:aviso",
            f"FRENO DE GASTO: este pedido lleva {used // 1_000_000} M de tokens. Si estás repitiendo intentos o falta un dato "
            "del usuario, pregunta ya en vez de seguir probando. Junta lo que queda en menos llamadas.",
        )
    if context >= CONTEXTO:
        once(
            f"contexto:{compacts}",
            f"FRENO DE GASTO: el contexto va en {context // 1000}k y cada llamada lo vuelve a leer. No empieces aquí otro "
            "bloque ni otra ronda de cambios: deja lo pendiente en brief.md y sigue en una subsesión nueva.",
        )
    return out


def main() -> int:
    event = json.loads(sys.stdin.buffer.read().decode("utf-8") or "{}")
    state = Path(tempfile.gettempdir()) / f"video-ia-freno-{event.get('session_id', 'x')}.json"
    fired = set(json.loads(state.read_text(encoding="utf-8"))) if state.is_file() else set()
    out = warnings(event, fired)
    if out:
        state.write_text(json.dumps(sorted(fired)), encoding="utf-8")
        print(json.dumps({"hookSpecificOutput": {"hookEventName": event["hook_event_name"], "additionalContext": "\n".join(out)}}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
