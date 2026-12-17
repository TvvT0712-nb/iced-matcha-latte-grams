import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run_entry():
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, OUTPUT_DIR=tmp)
        subprocess.run(
            [sys.executable, "-P", "-s", str(ROOT / "main.py")],
            check=True,
            env=env,
            capture_output=True,
            text=True,
            timeout=30,
        )
        return (Path(tmp) / "entry.txt").read_text(encoding="utf-8")


class EntryTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = run_entry()

    def test_gate_length_and_utf8(self):
        self.assertTrue(1 <= len(self.text) <= 500)
        self.assertTrue(self.text.strip())
        # Short and simple (criterion 3): well under the 500-char gate.
        self.assertLessEqual(len(self.text), 400)

    def test_all_gram_quantities_present(self):
        for needle in (
            "4g ceremonial matcha",
            "60g water",
            "180g cold whole milk",
            "10g sugar",
            "ice",
        ):
            self.assertIn(needle, self.text)

    def test_ratios_are_arithmetically_true(self):
        # 4:60 == 1:15 and 4:180 == 1:45; the tip must state both.
        self.assertEqual(60 // 4, 15)
        self.assertEqual(180 // 4, 45)
        self.assertIn("1:15 matcha:water", self.text)
        self.assertIn("1:45 matcha:milk", self.text)

    def test_whisk_then_layer_order(self):
        whisk = self.text.index("Whisk:")
        layer = self.text.index("Layer:")
        tip = self.text.index("Tip:")
        self.assertLess(whisk, layer)
        self.assertLess(layer, tip)
        for needle in ("sift", "75°C", "W", "30 seconds", "clump-free",
                       "slowly over the ice", "green layer"):
            self.assertIn(needle, self.text)

    def test_no_unnecessary_ingredients(self):
        lowered = self.text.lower()
        for extra in ("honey", "vanilla", "strawberry", "cream", "syrup",
                      "agave", "cinnamon", "salt", "oat"):
            self.assertNotIn(extra, lowered)

    def test_deterministic(self):
        self.assertEqual(run_entry(), self.text)


if __name__ == "__main__":
    unittest.main()
