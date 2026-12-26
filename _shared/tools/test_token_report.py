"""Pruebas unitarias para _shared/tools/token-report.py (Claude Code + Antigravity)."""

import importlib.util
import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("token_report", TOOLS / "token-report.py")
tr = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(tr)


class TestTokenReport(unittest.TestCase):
    def test_parse_antigravity_rows_and_subagent_rollup(self):
        parent_id = "11111111-1111-1111-1111-111111111111"
        child_id = "22222222-2222-2222-2222-222222222222"

        parent_rows = [
            {"source": "USER_EXPLICIT", "type": "USER_INPUT", "content": "Trabajar ep99 prueba"},
            {"source": "MODEL", "type": "PLANNER_RESPONSE", "model": "gemini-4-neon-high", "input_tokens": 20000, "cache_read_tokens": 0, "output_tokens": 500, "created_at": "2026-12-26T10:00:00Z", "tool_calls": [{"name": "invoke_subagent"}]},
            {"source": "MODEL", "type": "GENERIC", "content": f"Subagent launched with conversationId: {child_id}"},
            {"source": "MODEL", "type": "PLANNER_RESPONSE", "model": "gemini-4-neon-xhigh", "input_tokens": 150000, "cache_read_tokens": 18000, "output_tokens": 800, "created_at": "2026-12-26T10:05:00Z"},
        ]
        child_rows = [
            {"source": "MODEL", "type": "PLANNER_RESPONSE", "model": "gemini-helium-high", "input_tokens": 5000, "cache_read_tokens": 3000, "output_tokens": 400, "created_at": "2026-12-26T10:01:00Z"},
        ]

        info = tr.parse_antigravity_rows(parent_rows)
        self.assertEqual(info["calls"], 2)
        self.assertEqual(info["new_in"], 170000)
        self.assertEqual(info["cache_rd"], 18000)
        self.assertEqual(info["peak"], 168000)
        self.assertEqual(info["subagents"], [child_id])
        self.assertEqual(len(info["switches"]), 1)
        self.assertEqual(len(info["rewrites"]), 1)

        with tempfile.TemporaryDirectory() as tmp:
            brain = Path(tmp)
            for cid, data in ((parent_id, parent_rows), (child_id, child_rows)):
                p = brain / cid / ".system_generated" / "logs" / "transcript.jsonl"
                p.parent.mkdir(parents=True)
                p.write_text("\n".join(json.dumps(x) for x in data), encoding="utf-8")

            buf = io.StringIO()
            with redirect_stdout(buf):
                ok = tr.report_antigravity("ep99", brain)
            out = buf.getvalue()
            self.assertTrue(ok)
            self.assertIn("Antigravity", out)
            self.assertIn("subagentes 8k", out)
            self.assertIn("cambio de modelo", out)

    def test_report_claude_pricing(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            rows = [
                {"customTitle": "ep99 · 1 Historia"},
                {
                    "type": "assistant",
                    "timestamp": "2026-12-26T10:00:00Z",
                    "message": {
                        "id": "m1",
                        "model": "claude-opus-4",
                        "usage": {
                            "input_tokens": 1000,
                            "cache_creation_input_tokens": 10000,
                            "cache_read_input_tokens": 50000,
                            "output_tokens": 2000,
                        },
                    },
                },
            ]
            (folder / "s1.jsonl").write_text("\n".join(json.dumps(x) for x in rows), encoding="utf-8")
            buf = io.StringIO()
            with redirect_stdout(buf):
                ok = tr.report_claude("ep99", folder)
            out = buf.getvalue()
            self.assertTrue(ok)
            self.assertIn("Claude Code", out)
            self.assertIn("ep99", out)


if __name__ == "__main__":
    unittest.main()
