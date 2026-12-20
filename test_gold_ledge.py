"""Check the side-mounted landing, framed gold and preserved granite."""
from collections import Counter
import unittest
import xml.etree.ElementTree as xml

from test_service_hatch import SITE, read
from test_tower_windows import structure


class GoldLedge(unittest.TestCase):
    def test_east_descent(self):
        p = read("gold-ledge.json")
        stair = read("spiral.json")
        self.assertEqual(p["blocks"][:5], stair["blocks"][148:153])
        self.assertEqual(stair["walked_gold_ledge"], p["walk"])
        self.assertEqual([r[:4] for r in p["walk"]], [r[:4] for r in stair["blocks"][148:153]])
        self.assertEqual(p["bounds"], [[78, -105, 5], [82, -97, 7]])
        grid = {tuple(r[:3]): r[3] for r in p["blocks"]}
        self.assertEqual(len(grid), 40)
        self.assertEqual(Counter(grid.values()), dict(T=22, B=7, L=4, W=4, X=3))
        self.assertEqual(p["inventory"], Counter(
            "undergroundbiomes:igneous_stone_stairs@1" if c == "W" else p["palette"][c]
            for c in grid.values()))
        for name in ("opal-pass", "south-turn", "pilot", "lead-corner", "ladder-arch", "marble-turn"):
            self.assertTrue(set(grid).isdisjoint(tuple(r[:3]) for r in read(name+".json")["blocks"]))
        self.assertTrue(set(grid).isdisjoint(map(tuple, stair["keep_clear"])))
        self.assertTrue(set(grid).isdisjoint(map(tuple, read("reliquary-feed.json")["route"])))
        keep = {tuple(r[:3]): r[3] for r in p["preserve"]}
        self.assertEqual(len(keep), 15)
        self.assertEqual(keep[80, -105, 6], "minecraft:air@0")
        self.assertEqual(keep[81, -105, 6], "undergroundbiomes:igneous_stone@1")
        self.assertEqual([keep[x, -106, 6] for x in (81, 82)], ["minecraft:air@0"]*2)
        self.assertEqual({q for q, key in keep.items() if "gold_ore" in key},
                         {(82, -101, 5), (82, -102, 5)})
        self.assertEqual(grid[82, -103, 5], "L")
        self.assertEqual(grid[82, -105, 6], "B")
        for z in (5, 7):
            self.assertEqual([grid[x, -21-x, z] for x in range(79, 82)], list("BBB"))
        clear = set()
        for x, h, z, c, light in p["walk"]:
            self.assertTrue(8 <= light <= 15)
            self.assertEqual(grid[x, h, z], c)
            self.assertEqual(p["properties"][c], stair["properties"][c])
            self.assertEqual(grid[x, h+4, z], "T")
            if c == "W":
                if x != 81:
                    self.assertEqual(grid[x, h-1, z], "T")
                self.assertEqual(p["properties"][c]["facing"], "west")
            clear.update((x, h+j, z) for j in range(1, 4))
        self.assertEqual(clear, set(map(tuple, p["keep_clear"])))
        self.assertEqual(len(clear), 15)
        self.assertTrue(set(keep).isdisjoint(clear | set(grid)))
        nbt = structure(SITE / "gold-ledge.nbt")
        self.assertEqual(nbt["entities"], [])
        self.assertEqual(nbt["size"], [5, 9, 3])
        for block in nbt["blocks"]:
            q = tuple(x + dx for x, dx in zip(p["bounds"][0], block["pos"]))
            c = grid.pop(q)
            self.assertEqual(nbt["palette"][block["state"]],
                             {"Name": p["palette"][c].split("@")[0],
                              "Properties": p["properties"][c]})
        self.assertFalse(grid)
        xml.parse(SITE / "gold-ledge.svg")
