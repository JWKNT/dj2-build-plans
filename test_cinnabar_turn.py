"""Check the landing, supports and clearance above the ME cable."""
from collections import Counter
import unittest
import xml.etree.ElementTree as xml

from test_service_hatch import SITE, read
from test_tower_windows import structure


class CinnabarTurn(unittest.TestCase):
    def test_north_turn(self):
        p = read("cinnabar-turn.json")
        stair = read("spiral.json")
        flight = stair["blocks"][165:168]
        self.assertEqual(p["blocks"][:3], flight)
        self.assertEqual(stair["walked_cinnabar_turn"], p["walk"])
        self.assertEqual([r[:4] for r in p["walk"]], [r[:4] for r in flight])
        self.assertEqual(p["bounds"], [[77, -113, 10], [79, -107, 13]])
        grid = {tuple(r[:3]): r[3] for r in p["blocks"]}
        self.assertEqual(len(grid), 26)
        self.assertEqual(Counter(grid.values()), dict(T=16, B=5, L=4, E=1))
        self.assertEqual(p["inventory"], Counter(
            "undergroundbiomes:igneous_stone_stairs@1" if c == "E" else p["palette"][c]
            for c in grid.values()))
        for name in ("lower-window", "root-flight", "silver-room", "pilot", "riser-chamber", "ladder-arch", "gold-ledge"):
            self.assertTrue(set(grid).isdisjoint(tuple(r[:3]) for r in read(name+".json")["blocks"]))
        self.assertTrue(set(grid).isdisjoint(map(tuple, stair["keep_clear"])))
        self.assertTrue(set(grid).isdisjoint(map(tuple, read("reliquary-feed.json")["route"])))
        keep = {tuple(r[:3]): r[3] for r in p["preserve"]}
        self.assertEqual(len(keep), 15)
        self.assertIn("cinnabar", keep[78, -108, 11])
        for e, z in [(79, 12), (78, 10)]:
            self.assertEqual(keep[e, -114, z], "chisel:tyrian@13")
            self.assertEqual(keep[e, -116, z], "appliedenergistics2:cable_bus@0")
        for z in (12, 13):
            self.assertEqual(keep[76, -115, z], "minecraft:water@0")
        self.assertEqual(keep[80, -112, 9], "minecraft:ladder@3")
        self.assertEqual([grid[79, y, 12] for y in range(-113, -110)], list("BTE"))
        self.assertEqual([grid[78, -112, z] for z in range(11, 14)], list("BLB"))
        self.assertEqual([grid[78, -113, z] for z in range(10, 12)], list("TT"))
        self.assertEqual(p["properties"]["E"]["facing"], "east")
        clear = set()
        for x, h, z, c, light in p["walk"]:
            self.assertTrue(8 <= light <= 15)
            self.assertEqual(grid[x, h, z], c)
            clear.update((x, h+j, z) for j in range(1, 4))
        self.assertEqual(clear, set(map(tuple, p["keep_clear"])))
        self.assertEqual(len(clear), 9)
        self.assertTrue(set(keep).isdisjoint(clear | set(grid)))
        nbt = structure(SITE / "cinnabar-turn.nbt")
        self.assertEqual(nbt["entities"], [])
        self.assertEqual(nbt["size"], [3, 7, 4])
        for block in nbt["blocks"]:
            q = tuple(x + dx for x, dx in zip(p["bounds"][0], block["pos"]))
            c = grid.pop(q)
            self.assertEqual(nbt["palette"][block["state"]],
                             {"Name": p["palette"][c].split("@")[0],
                              "Properties": p["properties"][c]})
        self.assertFalse(grid)
        xml.parse(SITE / "cinnabar-turn.svg")
