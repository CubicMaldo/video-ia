"""Pruebas unitarias mínimas para las funciones puras de _shared/tools/montaje.py."""

import sys
import unittest
from pathlib import Path

import numpy as np

TOOLS = Path(__file__).resolve().parent
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import montaje


class TestMontajeCore(unittest.TestCase):
    def test_cut_voice_ok_and_overlap_guard(self):
        # 5 s de audio (500 ventanas de 10 ms): voz en [0.0..1.0 s] y [2.0..3.0 s], silencio en medio
        db = np.full(500, -60.0)
        db[0:100] = -18.0
        db[200:300] = -18.0

        clips = montaje.cut_voice([[0.0, 0.0], [2.0, 1.5]], db, fps=30, frames=150)
        self.assertEqual(clips[0], (0, 0.0, 45))
        self.assertEqual(clips[1][0], 45)

        # Si la segunda frase entra a 0.5 s, pisaría la voz de la primera (hasta 1.0 s)
        with self.assertRaises(AssertionError):
            montaje.cut_voice([[0.0, 0.0], [2.0, 0.5]], db, fps=30, frames=150)

    def test_speech_and_duck(self):
        db = np.full(400, -60.0)
        db[20:60] = -16.0   # 0.20..0.60 s
        db[80:120] = -16.0  # pausa de 0.20 s -> debe fusionarse (<= 0.35 s)
        db[250:310] = -16.0  # pausa larga -> segundo tramo

        clips = [(0, 0.0, 120)]
        spans = montaje.speech(clips, db, fps=30)
        self.assertEqual(len(spans), 2)
        self.assertAlmostEqual(spans[0][0], 0.20, places=2)
        self.assertAlmostEqual(spans[0][1], 1.20, places=2)

        keys = montaje.duck(spans, fps=30)
        self.assertTrue(all(a[0] < b[0] for a, b in zip(keys, keys[1:])))
        self.assertIn(montaje.DUCK_DB, [v for _, v in keys])

    def test_captions_alignment_and_safe_zone(self):
        words = [
            {"text": "hola", "start": 0.0, "end": 0.4},
            {"text": "mundo", "start": 0.45, "end": 0.9},
            {"text": "cruel", "start": 1.0, "end": 1.5},
        ]
        clips = [(0, 0.0, 60)]
        spans = [(0.0, 1.5)]
        out = montaje.captions(["Hola mundo", "@320 !cruel"], words, clips, spans, fps=30, top=430)
        self.assertEqual(len(out), 2)
        self.assertFalse(out[0][1])
        self.assertEqual(out[0][2], 430)
        self.assertTrue(out[1][1])
        self.assertEqual(out[1][2], 320)

        # Zona insegura (< 250 px) debe fallar
        with self.assertRaises(AssertionError):
            montaje.captions(["@180 Hola mundo", "cruel"], words, clips, spans, fps=30, top=430)

    def test_moved_and_lanes(self):
        # Render cortado: primer tramo [0..20) del src 0, segundo tramo [20..50) del src 30 (se cortaron 10 cuadros)
        pieces = [(0, 0, 20), (20, 30, 30)]
        sounds = [
            {"archivo": "a.wav", "cuadro": 10, "desde": 9, "cuadros": 15},
            {"archivo": "b.wav", "cuadro": 25, "desde": 24, "cuadros": 5},  # eliminado en el corte
            {"archivo": "c.wav", "cuadro": 35, "desde": 34, "cuadros": 10},
        ]
        placed = montaje.moved(sounds, pieces, total=50)
        self.assertEqual([p[0] for p in placed], ["a.wav", "c.wav"])
        self.assertEqual(placed[1][4], 24)  # cuadro 35 (0-idx 34) -> 20 + (34 - 30) = 24

        # Dos sonidos solapados en tiempo deben ir a pistas distintas
        rows = montaje.lanes([
            ("a.wav", 0, 0, 20, 0),
            ("b.wav", 5, 0, 15, 5),
            ("c.wav", 20, 0, 10, 20),
        ])
        self.assertEqual(len(rows), 2)
        self.assertEqual([x[0] for x in rows[0]], ["a.wav", "c.wav"])
        self.assertEqual([x[0] for x in rows[1]], ["b.wav"])

    def test_label_tracks(self):
        """Los corazones y un texto a la vez van en pistas distintas."""
        rows = montaje.label_tracks([[1, 20, "a.png"], [1, 83, "b.png"], [21, 33, "c.png"]], fps=30)
        self.assertEqual({k: [x["file"] for x in v] for k, v in rows.items()}, {"Rótulos": ["a.png", "c.png"], "Rótulos 2": ["b.png"]})
        self.assertAlmostEqual(rows["Rótulos"][1]["startSec"], 20 / 30)
        self.assertEqual(montaje.label_tracks([], fps=30), {})


if __name__ == "__main__":
    unittest.main()
