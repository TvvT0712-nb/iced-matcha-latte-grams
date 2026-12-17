import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run_entry(out_dir):
    env = dict(os.environ, OUTPUT_DIR=str(out_dir))
    subprocess.run(
        [sys.executable, "-P", "-s", str(ROOT / "main.py")],
        check=True, env=env, capture_output=True, text=True, timeout=30,
    )
    return (Path(out_dir) / "entry.txt").read_text(encoding="utf-8")


class EntryTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.text = run_entry(cls.tmp.name)

    def test_gate_length(self):
        self.assertTrue(1 <= len(self.text) <= 500, len(self.text))
        self.assertTrue(self.text.strip())

    def test_all_ingredients_in_grams(self):
        for token in ("3g ceremonial matcha", "50g water", "180g cold whole milk",
                      "10g honey", "120g ice"):
            self.assertIn(token, self.text)

    def test_whisk_and_layer_order(self):
        low = self.text.lower()
        self.assertLess(low.index("sift"), low.index("whisk"))
        self.assertLess(low.index("whisk"), low.index("fill a tall glass"))
        self.assertIn("w motion", low)
        self.assertIn("layer", low)

    def test_one_temperature_tip(self):
        self.assertEqual(self.text.count("Tip:"), 1)
        self.assertIn("80°C", self.text)
        self.assertIn("never boiling", self.text)

    def test_no_extra_ingredients(self):
        low = self.text.lower()
        for extra in ("vanilla", "strawberry", "cream", "cinnamon", "salt", "oat"):
            self.assertIsNone(re.search(rf"\b{extra}\b", low), extra)

    def test_deterministic(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(run_entry(d), self.text)


if __name__ == "__main__":
    unittest.main()
