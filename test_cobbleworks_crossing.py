"""Verify the Works band alignment and access to the Cobbleworks."""
from collections import Counter
import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parent


def read(name):
    return json.loads((ROOT / name / "plan.json").read_text())


class CobbleworksCrossing(unittest.TestCase):
    def setUp(self):
        self.plan = read("cobbleworks-crossing")
        self.grid = {(x, z): key for x, y, z, key, phase in self.plan["blocks"] if y == 0}

    def test_layout(self):
        g = self.grid
        self.assertEqual(len(self.plan["blocks"]), 75)
        self.assertEqual(Counter(g.values()), {"P": 47, "A": 25, "F": 1, "L": 2})
        self.assertEqual({p for p, k in g.items() if k == "L"}, {(-7, 32), (-3, 32)})
        self.assertEqual(g[-3, 31], "F")
        for z in (33, 34, 35):
            self.assertNotIn((-11, z), g)
        for z in range(25, 41):
            row = "".join(g[x, z] for x in (-10, -9, -8))
            self.assertEqual(row, "AAA" if z % 4 == 2 else "PAP" if 31 <= z <= 35 else "PPP")

    def test_bands(self):
        walk = read("works-stone-walk")
        self.assertEqual(walk["anchor"], self.plan["anchor"])
        self.assertEqual(walk["axes"], self.plan["axes"])
        lines = {x for x, y, z, key, _ in walk["blocks"] if key == "A"}
        bands = {x for x, z in self.grid if all(self.grid.get((x, j)) == "A" for j in range(31, 36))}
        self.assertEqual(bands, {x - 4 for x in lines})
        for key in ("A", "P", "L"):
            for field in ("id", "meta", "properties"):
                self.assertEqual(walk["palette"][key][field], self.plan["palette"][key][field])

    def test_single_mode(self):
        palette = self.plan["palette"]
        changes = self.plan["changes"]
        self.assertEqual(len(changes), 57)
        self.assertEqual(len({tuple(r[:3]) for r in changes}), 57)
        strokes = 0
        for x, y, z, before, _ in changes:
            after = self.grid[x, z]
            self.assertNotEqual(before, after)
            for key in (before, after):
                self.assertEqual(palette[key]["id"], "chisel:cobblestone")
            strokes += abs(palette[before]["meta"] - palette[after]["meta"])
        self.assertEqual(strokes, 71)
