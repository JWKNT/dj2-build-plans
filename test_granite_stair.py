"""Check alignment of the gallery stair and the first underground circuit."""
import unittest
import xml.etree.ElementTree as xml
from collections import Counter
from test_service_hatch import SITE, read
from test_tower_windows import structure


class GraniteStair(unittest.TestCase):
    def setUp(self):
        self.plan = read("granite-stair.json")
        self.tiles = {(x, y, z): c for x, y, z, c, _ in self.plan["blocks"]}

    def test_clearance(self):
        path = read("spiral.json")
        plan = self.plan
        self.assertEqual(plan["anchor"], path["anchor"])
        self.assertEqual(plan["walk"], path["walked_granite"])
        self.assertEqual([r[:4] for r in plan["walk"]], [r[:4] for r in path["blocks"][59:59 + len(plan["walk"])]])
        self.assertEqual(len(plan["blocks"]), len(self.tiles))
        self.assertFalse(set(self.tiles).intersection(map(tuple, path["keep_clear"])))
        self.assertFalse(any(x == 80 and z in (8, 9) for x, y, z in self.tiles))
        for name in ("hatch", "north-hatch", "south-crossing", "hillside-turn"):
            self.assertFalse(set(self.tiles).intersection(tuple(row[:3]) for row in read(name + ".json")["blocks"]))
        for x, h, z, c, level in plan["walk"]:
            self.assertEqual(c, self.tiles[x, h, z])
            self.assertTrue(8 <= level <= 15)
            for j in (1, 2, 3):
                self.assertIn([x, h + j, z], plan["keep_clear"])
            if c in "NEWS":
                self.assertEqual(self.tiles[x, h - 1, z], "T")
                self.assertEqual(plan["properties"][c], path["properties"][c])
                self.assertEqual(plan["palette"][c], path["palette"][c])
        self.assertEqual([self.tiles[p] for p in [(77, -43, 6), (78, -43, 5)]], ["B", "B"])

    def test_ladder(self):
        xml.parse(SITE / "granite-stair.svg")
        pilot = read("pilot.json")
        self.assertEqual(self.plan["preserve"], [[81, -50, 9, "chisel:glowstone1@15", "pilot.json"]])
        self.assertIn([81, -50, 9, "L", "lighting"], pilot["blocks"])
        self.assertFalse(set(self.tiles).intersection(tuple(r[:3]) for r in pilot["blocks"]))
        self.assertEqual(len(self.tiles), 119)
        self.assertEqual(len(self.plan["walk"]), 16)
        self.assertEqual(Counter(c for c in self.tiles.values() if c in "NEWS"),
                         {"N": 3, "E": 3, "W": 3, "S": 3})
        self.assertEqual(sum(c == "L" for c in self.tiles.values()), 10)

    def test_templates(self):
        p = self.plan
        self.assertEqual(p["inventory"], Counter(
            "undergroundbiomes:igneous_stone_stairs@1" if c in "NEWS" else p["palette"][c]
            for c in self.tiles.values()))
        self.assertEqual(p["bounds"], [[f(q[i] for q in self.tiles) for i in range(3)] for f in (min, max)])
        nbt = structure(SITE / "granite-stair.nbt")
        self.assertEqual(nbt["entities"], [])
        self.assertEqual(len(nbt["blocks"]), len(self.tiles))
        missing = self.tiles.copy()
        for block in nbt["blocks"]:
            q = tuple(a + b for a, b in zip(block["pos"], p["bounds"][0]))
            c = missing.pop(q)
            self.assertEqual(nbt["palette"][block["state"]],
                             {"Name": p["palette"][c].split("@")[0], "Properties": p["properties"][c]})
        self.assertFalse(missing)
