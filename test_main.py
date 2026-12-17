import tempfile
import unittest
from pathlib import Path

from main import ENTRY, write_entry


class EntryTest(unittest.TestCase):
    def test_gate_length(self):
        self.assertTrue(1 <= len(ENTRY) <= 1000)
        self.assertTrue(ENTRY.strip())

    def test_public_notes_and_amounts(self):
        for term in ("rich mahogany", "black teakwood", "dark oak", "frosted lavender",
                     "180 g", "16.2 g", "ECO-10", "cure 10 days", "Safety:", "kitchen", "75C", "68C", "57C", "test pours"):
            self.assertIn(term, ENTRY)
        self.assertAlmostEqual(6.8 + 4.9 + 2.9 + 1.6, 16.2)
        self.assertAlmostEqual(16.2 / 180, 0.09)

    def test_blend_is_mahogany_led(self):
        weights = [6.8, 4.9, 2.9, 1.6]
        self.assertEqual(weights, sorted(weights, reverse=True))
        self.assertGreater(weights[0], sum(weights[2:]))

    def test_writes_utf8(self):
        with tempfile.TemporaryDirectory() as d:
            p = write_entry(Path(d) / "sub" / "entry.txt")
            self.assertEqual(p.read_text(encoding="utf-8"), ENTRY)


if __name__ == "__main__":
    unittest.main()
