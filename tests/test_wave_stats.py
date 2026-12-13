import math
import runpy
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "toolkits/electronics-toolkit/skills/electronics-toolkit/references/wave_stats.py"
measure = runpy.run_path(str(SCRIPT))["measure"]


class TestWaveStats(unittest.TestCase):
    def test_dc(self):
        m = measure([0, 1, 2], [-3, -3, -3])
        self.assertEqual(m["ac_rms"], 0)
        self.assertEqual(m["rms"], 3)
        self.assertIsNone(m["rising_crossing_hz"])

    def test_too_short_for_frequency(self):
        self.assertIsNone(measure(list(range(5)), [-1, 1, 1, -1, 1])["rising_crossing_hz"])

    def test_bad_time(self):
        for t in [[0, 1, 1], [2, 1, 0], [0, 1, 3]]:
            with self.assertRaises(ValueError):
                measure(t, [1, 2, 3])

    def test_invalid_signal(self):
        for x in [[0, 1], [1, 2, math.nan], [0, math.inf, 3]]:
            with self.assertRaises(ValueError):
                measure([0, 1, 2], x)
