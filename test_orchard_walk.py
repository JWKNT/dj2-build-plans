import json
from collections import Counter
from pathlib import Path
import unittest


class OrchardWalk(unittest.TestCase):
    def setUp(self):
        base = Path(__file__).parent / "nursery"
        old = json.loads((base / "plan.json").read_text())
        new = json.loads((base / "orchard-walk/plan.json").read_text())
        self.assertEqual(old["anchor"], new["anchor"])
        cells = {tuple(r[:3]): r[3] for r in old["blocks"]}
        self.assertEqual(len(new["changes"]), 4)
        for x, y, z, key, _ in new["changes"]:
            self.assertIn(x, [1, 2, 11, 12])
            self.assertEqual((y, z, key), (1, -4, "V"))
            self.assertEqual(cells.pop((x, y, z)), "G")
            self.assertEqual(cells[x, 0, z], "T")
        self.added = {}
        for x, y, z, c, _ in new["blocks"]:
            self.assertNotIn((x, y, z), cells)
            self.added[x, y, z] = cells[x, y, z] = c
        self.cells = cells

    def test_diamonds(self):
        self.assertEqual(Counter(self.added.values()),
                         dict(C=96, K=60, G=44, B=40, A=4, D=4))
        for x in (-3, 3, 10, 16):
            self.assertEqual(self.added[x, 0, -9], "D")
            self.assertEqual(self.added[x, 0, -10], "A")
            for dx in range(-2, 3):
                for dz in range(-2, 3):
                    if abs(dx) + abs(dz) == 2:
                        self.assertEqual(self.added[x+dx, 0, -9+dz], "B")

    def test_access_and_rails(self):
        for x, y, z in self.added:
            if y == 1:
                self.assertIn((x, 0, z), self.added)
            elif (x, 1, z) not in self.added:
                for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    self.assertIn((x+dx, 0, z+dz), self.cells)
        for x in (1, 2, 11, 12):
            for z in range(-6, -1):
                self.assertIn((x, 0, z), self.cells)
                self.assertNotIn((x, 1, z), self.cells)
        for x in range(-5, 19):
            for z in (-11, -7, -6):
                self.assertIn((x, 0, z), self.added)
                self.assertNotIn((x, 1, z), self.cells)
