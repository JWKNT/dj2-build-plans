"""Check the stepped glass, shelf and stair over the iron seam."""
from collections import Counter
import unittest
import xml.etree.ElementTree as xml

from test_service_hatch import SITE, read
from test_tower_windows import structure


class NorthWindow(unittest.TestCase):
    def test_north_turn(self):
        p = read("north-window.json")
        stair = read("spiral.json")
        flight = stair["blocks"][168:173]
        self.assertEqual(p["blocks"][:5], flight)
        self.assertEqual(stair["walked_north_window"], p["walk"])
        self.assertEqual([r[:4] for r in p["walk"]], [r[:4] for r in flight])
        self.assertEqual(p["bounds"], [[77, -116, 5], [79, -108, 10]])
        grid = {tuple(r[:3]): r[3] for r in p["blocks"]}
        self.assertEqual(len(grid), 36)
        self.assertEqual(Counter(grid.values()), dict(T=17, B=4, L=5, S=4, G=6))
        self.assertEqual(p["inventory"], Counter(
            "undergroundbiomes:igneous_stone_stairs@1" if c == "S" else p["palette"][c]
            for c in grid.values()))
        for name in ("cinnabar-turn", "lower-window", "root-flight", "silver-room", "pilot", "riser-chamber", "ladder-arch", "gold-ledge"):
            self.assertTrue(set(grid).isdisjoint(tuple(r[:3]) for r in read(name+".json")["blocks"]))
        self.assertTrue(set(grid).isdisjoint(map(tuple, stair["keep_clear"])))
        self.assertTrue(set(grid).isdisjoint(map(tuple, read("reliquary-feed.json")["route"])))
        keep = {tuple(r[:3]): r[3] for r in p["preserve"]}
        self.assertEqual(len(keep), 29)
        for y in (-113, -112, -111):
            self.assertEqual(keep[80, y, 9], "minecraft:ladder@3")
            self.assertEqual(keep[79, y, 9], "chisel:tyrian@13")
        self.assertEqual(keep[78, -116, 10], "appliedenergistics2:cable_bus@0")
        self.assertEqual(keep[78, -114, 10], "chisel:tyrian@13")
        self.assertEqual(sum("iron_ore" in k for k in keep.values()), 4)
        for z, base, codes in [(8, -114, "BGGT"), (7, -114, "GGG"), (6, -115, "TBG")]:
            self.assertEqual([grid[77, h, z] for h in range(base, base+len(codes))], list(codes))
        self.assertEqual(p["properties"]["S"]["facing"], "south")
        clear = set()
        for x, h, z, c, light in p["walk"]:
            self.assertTrue(8 <= light <= 15)
            self.assertEqual(grid[x, h, z], c)
            clear.update((x, h+j, z) for j in range(1, 4))
        self.assertEqual(clear, set(map(tuple, p["keep_clear"])))
        self.assertEqual(len(clear), 15)
        self.assertTrue(set(keep).isdisjoint(clear | set(grid)))
        nbt = structure(SITE / "north-window.nbt")
        self.assertEqual(nbt["entities"], [])
        self.assertEqual(nbt["size"], [3, 9, 6])
        for block in nbt["blocks"]:
            q = tuple(x + dx for x, dx in zip(p["bounds"][0], block["pos"]))
            c = grid.pop(q)
            self.assertEqual(nbt["palette"][block["state"]],
                             {"Name": p["palette"][c].split("@")[0],
                              "Properties": p["properties"][c]})
        self.assertFalse(grid)
        xml.parse(SITE / "north-window.svg")
