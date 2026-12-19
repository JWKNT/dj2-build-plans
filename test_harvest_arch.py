from collections import Counter
import json
from pathlib import Path
import unittest


class HarvestArches(unittest.TestCase):
    def setUp(self):
        base = Path(__file__).parent / "nursery"
        plan = json.loads((base / "harvest-arches/plan.json").read_text())
        walk = json.loads((base / "orchard-walk/plan.json").read_text())
        self.assertEqual(plan["anchor"], walk["anchor"])
        self.assertFalse(plan["changes"])
        self.grid = {(x, y, z): c for x, y, z, c, _ in plan["blocks"]}
        self.assertEqual(len(plan["blocks"]), len(self.grid))
        self.assertFalse(self.grid.keys() & {tuple(r[:3]) for r in walk["blocks"]})
        self.assertEqual(Counter(self.grid.values()),
                         dict(B=12, F=7, C=25, R=4, A=2, W=2))
        self.palette = plan["palette"]

    def test_symmetry(self):
        for (x, y, z), c in self.grid.items():
            if z == -13:
                self.assertIn(y, range(3, 8))
                self.assertEqual(self.grid[-6 - x, y, z], c)
            else:
                self.assertEqual(x, 2)
                self.assertIn(y, [9, 10])
                self.assertEqual(self.grid[x, y, -46 - z], c)

    def test_lanterns(self):
        for c, face, positions in [
            ("A", "south", {(-6, 5, -13), (0, 5, -13)}),
            ("W", "west", {(2, 9, -25), (2, 9, -21)}),
        ]:
            self.assertEqual(self.palette[c]["properties"]["facing"], face)
            self.assertEqual(self.palette[c]["id"], "minecraft:lit_pumpkin")
            self.assertEqual({q for q in self.grid if self.grid[q] == c}, positions)
        for x in [-6, 0]:
            self.assertEqual(self.grid[x, 4, -13], "C")
            self.assertEqual(self.grid[x, 6, -13], "F")
