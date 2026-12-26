"""Pruebas unitarias y de integración ligera para _shared/tools/tempo.py."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

TOOLS = Path(__file__).resolve().parent
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import tempo


class TestTempo(unittest.TestCase):
    def test_measure_static_vs_changed(self):
        a = np.zeros((40, 40, 3), dtype=np.uint8)
        b = a.copy()
        self.assertEqual(tempo._measure(a, b), [0.0, 0.0, 0.0])
        b[:, :, :] = 200
        self.assertEqual(tempo._measure(a, b), [1.0, 1.0, 1.0])

    def test_analyze_static_and_moving_videos(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            static_mp4 = tmp_dir / "static.mp4"
            moving_mp4 = tmp_dir / "moving.mp4"

            subprocess.run(
                ["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=black:s=160x90:d=3:r=30", "-pix_fmt", "yuv420p", str(static_mp4)],
                check=True,
            )
            subprocess.run(
                ["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc2=s=160x90:d=3:r=30", "-pix_fmt", "yuv420p", str(moving_mp4)],
                check=True,
            )

            r_static = tempo.analyze(static_mp4, tail=0.5)
            r_moving = tempo.analyze(moving_mp4, tail=0.5)

            self.assertEqual(r_static["median_area"], 0.0)
            self.assertGreaterEqual(r_static["localized_fraction"], 0.99)
            self.assertGreater(r_moving["median_area"], 0.08)
            self.assertLess(r_moving["localized_fraction"], 0.1)


if __name__ == "__main__":
    unittest.main()
