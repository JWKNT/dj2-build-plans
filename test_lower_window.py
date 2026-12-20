"""Check the glazing, original supports and orientation of the west flight."""
from collections import Counter
import unittest
import xml.etree.ElementTree as xml

from test_service_hatch import SITE, read
from test_tower_windows import structure


class LowerWindow(unittest.TestCase):
    def test_west_descent(self):
        p = read("lower-window.json")
        stair = read("spiral.json")
        flight = stair["blocks"][161:165]
        self.assertEqual(p["blocks"][:4], flight)
        self.assertEqual(stair["walked_lower_window"], p["walk"])
        self.assertEqual([r[:4] for r in p["walk"]], [r[:4] for r in flight])
        self.assertEqual(p["bounds"], [[80, -110, 11], [83, -103, 13]])
        grid = {tuple(r[:3]): r[3] for r in p["blocks"]}
        self.assertEqual(len(grid), 30)
        self.assertEqual(Counter(grid.values()), dict(T=14, B=3, L=3, G=6, E=4))
        self.assertEqual(p["inventory"], Counter(
            "undergroundbiomes:igneous_stone_stairs@1" if c == "E" else p["palette"][c]
            for c in grid.values()))
        for name in ("root-flight", "silver-room", "pilot", "riser-chamber", "ladder-arch", "gold-ledge"):
            self.assertTrue(set(grid).isdisjoint(tuple(r[:3]) for r in read(name+".json")["blocks"]))
        self.assertTrue(set(grid).isdisjoint(map(tuple, stair["keep_clear"])))
        self.assertTrue(set(grid).isdisjoint(map(tuple, read("reliquary-feed.json")["route"])))
        keep = {tuple(r[:3]): r[3] for r in p["preserve"]}
        self.assertEqual(len(keep), 19)
        self.assertIn("prosperity", keep[81, -104, 12])
        self.assertIn("inferium", keep[82, -103, 13])
        self.assertEqual(p["palette"]["G"], "chisel:glass@4")
        for e, level in [(80, -110), (81, -109)]:
            self.assertEqual([grid[e, h, 13] for h in range(level+1, level+4)], ["G"] * 3)
            for h in (level, level+4):
                self.assertEqual(keep[e, h, 13], "minecraft:air@0")
        clear = set()
        for x, h, z, c, light in p["walk"]:
            self.assertTrue(8 <= light <= 15)
            self.assertEqual(grid[x, h, z], "E")
            self.assertEqual(keep[x, h-1, z], stair["palette"]["G"])
            self.assertEqual(p["properties"][c]["facing"], "east")
            self.assertEqual(grid[x, h+4, z], "T")
            clear.update((x, h+j, z) for j in range(1, 4))
        self.assertEqual(clear, set(map(tuple, p["keep_clear"])))
        self.assertEqual(len(clear), 12)
        self.assertTrue(set(keep).isdisjoint(clear | set(grid)))
        nbt = structure(SITE / "lower-window.nbt")
        self.assertEqual(nbt["entities"], [])
        self.assertEqual(nbt["size"], [4, 8, 3])
        for block in nbt["blocks"]:
            q = tuple(x + dx for x, dx in zip(p["bounds"][0], block["pos"]))
            c = grid.pop(q)
            self.assertEqual(nbt["palette"][block["state"]],
                             {"Name": p["palette"][c].split("@")[0],
                              "Properties": p["properties"][c]})
        self.assertFalse(grid)
        xml.parse(SITE / "lower-window.svg")
