import json
import subprocess
import sys
import tempfile
import uuid
from pathlib import Path

SCRIPT = Path(__file__).with_name("freno_gasto.py")


def call(mid: str, tokens: int, context: int = 1000) -> dict:
    usage = {"input_tokens": 0, "cache_creation_input_tokens": 0, "cache_read_input_tokens": context, "output_tokens": tokens - context}
    return {"type": "assistant", "uuid": mid, "message": {"id": mid, "model": "claude-opus", "usage": usage, "content": []}}


def user(text: str) -> dict:
    return {"type": "user", "uuid": str(uuid.uuid4()), "message": {"content": text}}


def run(folder: Path, session: str, rows: list[dict], event: str = "PostToolUse", prompt: str = "") -> str:
    transcript = folder / f"{session}.jsonl"
    transcript.write_text("\n".join(json.dumps(r) for r in rows), encoding="utf-8")
    payload = {"hook_event_name": event, "session_id": session, "transcript_path": str(transcript), "prompt": prompt}
    done = subprocess.run([sys.executable, str(SCRIPT)], input=json.dumps(payload).encode("utf-8"), capture_output=True, check=True)
    return json.loads(done.stdout)["hookSpecificOutput"]["additionalContext"] if done.stdout.strip() else ""


with tempfile.TemporaryDirectory() as tmp:
    folder = Path(tmp)
    session = f"test-{uuid.uuid4()}"
    turn = [user("anima la casa"), call("a", 3_000_000)]
    assert run(folder, session, turn) == ""
    turn.append(call("b", 6_000_000))
    assert "lleva 9 M" in run(folder, session, turn)
    assert run(folder, session, turn) == ""
    turn.append(call("c", 7_000_000))
    assert "Para ahora" in run(folder, session, turn)
    assert run(folder, session, turn + [user("sigue"), call("d", 2000)]) == ""
    assert "el contexto va en 230k" in run(folder, session, [user("x"), call("e", 240_000, context=230_000)])
    for repeated in ("Aún está raro", "no puedes usar half blocks como antes se corrigio", "sigue igual"):
        assert "repite una corrección" in run(folder, session, [], "UserPromptSubmit", repeated), repeated
    for fine in ("Apruebo, sigue", "Sí, genera la voz", "aunque sea de noche, hazlo"):
        assert run(folder, session, [], "UserPromptSubmit", fine) == "", fine
    (Path(tempfile.gettempdir()) / f"video-ia-freno-{session}.json").unlink()

print("OK freno_gasto")
