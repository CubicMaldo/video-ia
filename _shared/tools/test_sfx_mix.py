"""Pruebas unitarias e integración ligera para _shared/tools/sfx_mix.py."""

import json
import sys
import tempfile
import unittest
import wave
from pathlib import Path

import numpy as np

TOOLS = Path(__file__).resolve().parent
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import sfx_mix


def _write_tone_wav(path: Path, dur: float = 0.25, sr: int = 48000) -> None:
    t = np.arange(int(dur * sr)) / sr
    sig = (0.5 * np.sin(2 * np.pi * 440 * t) * 32767).astype(np.int16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(sig.tobytes())


class TestSfxMix(unittest.TestCase):
    def test_fft_size_and_resample(self):
        for n in (1000, 12345, 48000):
            m = sfx_mix.fft_size(n)
            self.assertGreaterEqual(m, n)
        x = np.linspace(0.0, 1.0, 1000)
        faster = sfx_mix.resample(x, 2.0, 2.0)
        self.assertAlmostEqual(len(faster), 500, delta=5)

    def test_world_layer_render_and_split(self):
        with tempfile.TemporaryDirectory() as tmp:
            edit_dir = Path(tmp)
            sfx_dir = edit_dir / "sfx"
            sfx_dir.mkdir()
            _write_tone_wav(sfx_dir / "golpe1.wav")
            script_fake = edit_dir / "sfx_mundo.py"
            script_fake.write_text("# test\n", encoding="utf-8")

            layer = sfx_mix.World(str(script_fake), frames=60, fps=30)
            layer.cue(10, "golpe", db=-10)
            layer.cue(30, "golpe", db=-12, pitch=1.1)
            layer.render()

            mix_wav = edit_dir / "sfx-mundo.wav"
            manifest = edit_dir / "sfx-mundo.json"
            self.assertTrue(mix_wav.is_file())
            self.assertTrue(manifest.is_file())

            items = json.loads(manifest.read_text(encoding="utf-8"))
            self.assertEqual(len(items), 2)
            self.assertEqual([i["cuadro"] for i in items], [10, 30])
            for item in items:
                self.assertTrue((edit_dir / item["archivo"]).is_file())


if __name__ == "__main__":
    unittest.main()
