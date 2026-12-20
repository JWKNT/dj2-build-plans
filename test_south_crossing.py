"""Compare both tower overlays against the stair path, hatches and Java structures."""
import unittest
import xml.etree.ElementTree as xml
from collections import Counter
from test_service_hatch import SITE, read
from test_tower_windows import structure


class Crossing(unittest.TestCase):
    def check_overlay(self, name):
        plan = read(name + ".json")
        cells = {(x, y, z): c for x, y, z, c, stage in plan["blocks"]}
        self.assertEqual(len(cells), len(plan["blocks"]))
        self.assertEqual(plan["bounds"], [[f(q[i] for q in cells) for i in range(3)] for f in (min, max)])
        self.assertEqual(plan["anchor"], read("spiral.json")["anchor"])
        stock = Counter("undergroundbiomes:igneous_stone_stairs@1" if c == "E" else plan["palette"][c]
                        for c in cells.values())
        self.assertEqual(stock, plan["inventory"])
        self.assertFalse(set(cells).intersection(map(tuple, read("spiral.json")["keep_clear"])))
        for x, y, z in cells:
            self.assertNotIn((x, z), [(80, 7), (80, 9)])
        nbt = structure(SITE / (name + ".nbt"))
        self.assertEqual(len(cells), len(nbt["blocks"]))
        self.assertEqual(nbt["entities"], [])
        actual = {}
        for item in nbt["blocks"]:
            p = tuple(a + b for a, b in zip(item["pos"], plan["bounds"][0]))
            c = cells[p]
            self.assertEqual(nbt["palette"][item["state"]],
                             {"Name": plan["palette"][c].split("@")[0], "Properties": plan["properties"][c]})
            actual[p] = c
        self.assertEqual(cells, actual)
        return plan, cells

    def test_south_crossing(self):
        plan, cells = self.check_overlay("south-crossing")
        stair = read("spiral.json")
        self.assertEqual(len(cells), 28)
        self.assertEqual(plan["walk"], stair["walked_south"])
        self.assertEqual([r[:4] for r in plan["walk"]], [r[:4] for r in stair["blocks"][55:59]])
        self.assertEqual(plan["properties"]["E"]["facing"], "east")
        for x, h, z, c, light in plan["walk"]:
            self.assertEqual(cells[x, h, z], c)
            self.assertTrue(13 <= light <= 14)
            for dy in (1, 2, 3):
                self.assertIn([x, h + dy, z], plan["keep_clear"])
            if c == "E":
                self.assertEqual(cells[x, h - 1, z], "S")
        self.assertEqual({q for q in cells if cells[q] == "L"}, {(78, -42, 10), (79, -39, 11), (81, -37, 11)})
        self.assertEqual({q for q in cells if q[2] == 10 and q[1] == q[0] - 116},
                         {(78, -38, 10), (79, -37, 10), (80, -36, 10)})
        xml.parse(SITE / "south-crossing.svg")

    def test_roof(self):
        _, cells = self.check_overlay("four-points")
        self.assertEqual(cells, {(x, h, z): c for x in (79, 81) for z in (7, 9) for h, c in [(5, "X"), (6, "L")]})
        self.assertTrue(all(x != 80 and z != 8 for x, y, z in cells))
