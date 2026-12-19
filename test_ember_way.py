import json
from collections import Counter
from pathlib import Path
import unittest


class EmberWay(unittest.TestCase):
    def test_combined_walk(self):
        root = Path(__file__).parent
        base = root / "foundry-service-walk"
        old = json.loads((base / "plan.json").read_text())
        new = json.loads((base / "ember-way/plan.json").read_text())
        self.assertEqual(old["anchor"], new["anchor"])
        reserved = {tuple(row[:3]) for row in json.loads(
            (root / "me-hub/services.json").read_text())["cells"]}
        cells = {tuple(row[:3]): row[3] for row in old["blocks"]}
        self.assertEqual(Counter(row[3] for row in new["blocks"]),
                         dict(E=58, S=26, F=4, Y=6, A=4))
        for x, y, z, key, _ in new["blocks"]:
            self.assertNotIn((x, y, z), reserved)
            self.assertNotIn((x, y, z), cells)
            cells[x, y, z] = key
        self.assertEqual(len(new["changes"]), 26)
        for x, y, z, key, _ in new["changes"]:
            self.assertEqual((y, z, key), (-5, 3, "E"))
            self.assertEqual(cells.pop((x, y, z)), key)
        for x in range(7, 33):
            for z in (1, 5):
                self.assertEqual(cells[x, -5, z], 'E')
                self.assertEqual(cells[x, -6, z], 'E')
            for z in (2, 3, 4):
                self.assertIn((x, -6, z), cells)
                for h in range(-5, -2 if z == 3 else -3):
                    self.assertNotIn((x, h, z), cells)
            self.assertEqual(cells[x, -6, 2], 'A' if x % 6 == 4 else 'S')
            self.assertEqual(cells[x, -6, 3], 'E')
            self.assertEqual(cells[x, -6, 4], 'L' if x % 6 == 1 else 'S')
        for x in (10, 31):
            self.assertEqual(cells[x, -2, 3], 'Y')
            for h in range(-4, 0):
                for z in (1, 2):
                    self.assertEqual(cells.get((x, h, z)), cells.get((x, h, 6-z)))
