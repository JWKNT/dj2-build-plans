"""Check the west wall, preserved ore and stair supports."""
from collections import Counter
import unittest
import xml.etree.ElementTree as xml

from test_service_hatch import SITE, read
from test_tower_windows import structure


class OpalPass(unittest.TestCase):
    def test_north_descent(self):
        p = read("opal-pass.json")
        stair = read("spiral.json")
        self.assertEqual(p["blocks"][:4], stair["blocks"][144:148])
        self.assertEqual(stair["walked_opal_pass"], p["walk"])
        self.assertEqual([r[:4] for r in p["walk"]], [r[:4] for r in stair["blocks"][144:148]])
        self.assertEqual(p["bounds"], [[76, -101, 5], [79, -95, 9]])
        grid = {tuple(r[:3]): r[3] for r in p["blocks"]}
        self.assertEqual(len(grid), 28)
        self.assertEqual(Counter(grid.values()), dict(T=16, B=4, L=3, S=3, X=2))
        self.assertEqual(p["inventory"], Counter(
            "undergroundbiomes:igneous_stone_stairs@1" if c == "S" else p["palette"][c]
            for c in grid.values()))
        for name in ("south-turn", "pilot", "lead-corner", "ladder-arch", "marble-turn"):
            self.assertTrue(set(grid).isdisjoint(tuple(r[:3]) for r in read(name+".json")["blocks"]))
        self.assertTrue(set(grid).isdisjoint(map(tuple, stair["keep_clear"])))
        self.assertTrue(set(grid).isdisjoint(map(tuple, read("reliquary-feed.json")["route"])))
        keep = {tuple(r[:3]): r[3] for r in p["preserve"]}
        self.assertEqual(len(keep), 18)
        self.assertIn("inferium", keep[77, -99, 9])
        self.assertEqual({q for q, key in keep.items() if "opal_ore" in key},
                         {(76, -100, 6), (76, -99, 6), (76, -98, 7)})
        self.assertEqual(grid[78, -99, 7], "L")
        self.assertEqual([grid[79, h, 9] for h in range(-97, -94)], list("BTB"))
        self.assertEqual([grid[78, h, 9] for h in range(-97, -94)], list("TBT"))
        clear = set()
        for x, h, z, c, light in p["walk"]:
            self.assertTrue(8 <= light <= 15)
            self.assertEqual(grid[x, h, z], c)
            self.assertEqual(p["properties"][c], stair["properties"][c])
            if c == "S":
                if z == 9:
                    self.assertIn("inferium", keep[x, h-1, z])
                else:
                    self.assertEqual(grid[x, h-1, z], "T")
                self.assertEqual(p["properties"][c]["facing"], "south")
            clear.update((x, h+j, z) for j in range(1, 4))
        self.assertEqual(clear, set(map(tuple, p["keep_clear"])))
        self.assertEqual(len(clear), 12)
        self.assertTrue(set(keep).isdisjoint(clear | set(grid)))
        nbt = structure(SITE / "opal-pass.nbt")
        self.assertEqual(nbt["entities"], [])
        self.assertEqual(nbt["size"], [4, 7, 5])
        for block in nbt["blocks"]:
            q = tuple(x + dx for x, dx in zip(p["bounds"][0], block["pos"]))
            c = grid.pop(q)
            self.assertEqual(nbt["palette"][block["state"]],
                             {"Name": p["palette"][c].split("@")[0],
                              "Properties": p["properties"][c]})
        self.assertFalse(grid)
        xml.parse(SITE / "opal-pass.svg")
