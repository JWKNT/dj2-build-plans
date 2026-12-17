"""Check pantry access, alignment and the lamp material budget."""
from pathlib import Path
import json
import unittest
from xml.etree import ElementTree

ROOT = Path(__file__).parent / "harvest-pantry"


class HarvestPantry(unittest.TestCase):
    def test_pantry(self):
        plan = json.loads((ROOT / "plan.json").read_text())
        relief = json.loads((ROOT / "relief.json").read_text())
        ElementTree.parse(ROOT / "north.svg")
        for k in ("anchor", "axes"):
            self.assertEqual(plan[k], relief[k])
        blocks = {(x, y, z): c for x, y, z, c, _ in plan["blocks"]}
        self.assertEqual(len(blocks), 18)
        self.assertEqual(blocks[-6, 2, 16], "D")
        self.assertNotIn((-6, 2, 15), blocks)
        self.assertTrue(all(z == 16 for x, y, z in blocks))
        cost = 0
        ears = []
        for x, p in zip(range(-8, -3), relief["panels"], strict=True):
            chip = x in (-8, -4)
            self.assertEqual(p["position"], [x, 3, 16 if chip else 15])
            self.assertEqual(p["depth"], 0 if chip else 15)
            self.assertEqual(blocks[x, 3, 16], "L" if chip else "E")
            self.assertEqual(p["operation"], "chip" if chip else "place")
            rows = p["rows"]
            self.assertEqual(len(rows), 16)
            self.assertTrue(all(len(row) == 16 and set(row) <= set("L.") for row in rows))
            if x in (-7, -5):
                ears.append(rows)
            n = "".join(rows).count("L")
            if chip:
                self.assertEqual(256 - n, 84)
            cost += n - (256 if chip else 0)
        self.assertEqual(cost, 0)
        self.assertEqual(ears[0], [row[::-1] for row in ears[1]])
