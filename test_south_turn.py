"""Check both halves of the turn against the installed flight and the ladder."""
from collections import Counter
import unittest
import xml.etree.ElementTree as xml

from test_service_hatch import SITE, read
from test_tower_windows import structure


class SouthTurn(unittest.TestCase):
    def test_ladder_crossing(self):
        p = read("south-turn.json")
        stair = read("spiral.json")
        self.assertEqual(p["blocks"][:9], stair["blocks"][135:144])
        self.assertEqual(stair["walked_south_turn"], p["walk"])
        self.assertEqual([r[:4] for r in p["walk"]], [r[:4] for r in stair["blocks"][135:144]])
        self.assertEqual(p["bounds"], [[77, -98, 7], [83, -91, 11]])
        grid = {tuple(r[:3]): r[3] for r in p["blocks"]}
        self.assertEqual(len(grid), 46)
        self.assertEqual(Counter(grid.values()), dict(T=21, B=12, L=7, N=2, E=2, X=2))
        self.assertEqual(p["inventory"], Counter(
            "undergroundbiomes:igneous_stone_stairs@1" if c in "NE" else p["palette"][c]
            for c in grid.values()))
        for name in ("pilot", "lead-corner", "ladder-arch", "marble-turn"):
            self.assertTrue(set(grid).isdisjoint(tuple(r[:3]) for r in read(name+".json")["blocks"]))
        self.assertTrue(set(grid).isdisjoint(map(tuple, stair["keep_clear"])))
        self.assertTrue(set(grid).isdisjoint(map(tuple, read("reliquary-feed.json")["route"])))
        keep = {tuple(r[:3]): r[3] for r in p["preserve"]}
        self.assertEqual(len(keep), 35)
        for h in range(-97, -92):
            self.assertEqual(keep[80, h, 9], "minecraft:ladder@3")
        for e in (77, 78):
            self.assertIn("inferium", keep[e, -99, 10])
        self.assertIn("coal", keep[79, -99, 10])
        for e in (81, 83):
            self.assertEqual([grid[e, h, 8] for h in range(-94, -91)], list("TLT"))
        clear = set()
        for x, h, z, c, light in p["walk"]:
            self.assertTrue(8 <= light <= 15)
            self.assertEqual(grid[x, h, z], c)
            self.assertEqual(p["properties"][c], stair["properties"][c])
            if c in "NE":
                self.assertEqual(grid[x, h-1, z], "T")
                self.assertEqual(p["properties"][c]["facing"], "north" if c == "N" else "east")
            clear.update((x, h+j, z) for j in range(1, 4))
        self.assertEqual(clear, set(map(tuple, p["keep_clear"])))
        self.assertEqual(len(clear), 27)
        self.assertTrue(set(keep).isdisjoint(clear | set(grid)))
        nbt = structure(SITE / "south-turn.nbt")
        self.assertEqual(nbt["entities"], [])
        self.assertEqual(nbt["size"], [7, 8, 5])
        for block in nbt["blocks"]:
            q = tuple(x + dx for x, dx in zip(p["bounds"][0], block["pos"]))
            c = grid.pop(q)
            self.assertEqual(nbt["palette"][block["state"]],
                             {"Name": p["palette"][c].split("@")[0],
                              "Properties": p["properties"][c]})
        self.assertFalse(grid)
        xml.parse(SITE / "south-turn.svg")
