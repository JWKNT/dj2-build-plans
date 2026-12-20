"""Verify the installed corner, both approaches and the exposed vein."""
from collections import Counter
import unittest
import xml.etree.ElementTree as xml

from test_service_hatch import SITE, read
from test_tower_windows import structure


class LeadCorner(unittest.TestCase):
    def test_east_landing(self):
        p = read("lead-corner.json")
        stair = read("spiral.json")
        self.assertEqual(p["blocks"][:3], stair["blocks"][131:134])
        self.assertEqual(stair["walked_lead_corner"], p["walk"])
        self.assertEqual([r[:4] for r in p["walk"]], [r[:4] for r in stair["blocks"][131:135]])
        self.assertEqual(p["bounds"], [[79, -94, 5], [82, -90, 7]])
        grid = {tuple(r[:3]): r[3] for r in p["blocks"]}
        self.assertEqual(len(grid), 20)
        self.assertEqual(Counter(grid.values()), dict(T=7, B=8, W=2, L=3))
        self.assertEqual(p["inventory"], Counter(
            "undergroundbiomes:igneous_stone_stairs@1" if c == "W" else p["palette"][c]
            for c in grid.values()))
        self.assertTrue(set(grid).isdisjoint(tuple(r[:3]) for r in read("quartz-pass.json")["blocks"]))
        self.assertTrue(set(grid).isdisjoint(map(tuple, stair["keep_clear"])))
        keep = {tuple(r[:3]): r[3] for r in p["preserve"]}
        self.assertEqual(len(keep), 20)
        self.assertEqual({q for q, k in keep.items() if ".ore.lead." in k},
                         {(82, -94, 6), (83, -94, 6), (83, -93, 6), (83, -92, 6)})
        self.assertEqual(keep[82, -94, 6], stair["palette"]["P"])
        self.assertEqual(keep[80, -92, 9], "minecraft:ladder@3")
        self.assertEqual([grid[x, -91, 5] for x in range(79, 83)], list("BLLT"))
        clear = set()
        for x, h, z, c, light in p["walk"]:
            self.assertTrue(8 <= light <= 15)
            if c == "P":
                self.assertEqual(keep[x, h, z], stair["palette"][c])
            else:
                self.assertEqual(grid[x, h, z], c)
                self.assertEqual(p["properties"][c], stair["properties"][c])
            if c == "W":
                self.assertEqual(grid[x, h-1, z], "T")
                self.assertEqual(p["properties"][c]["facing"], "west")
            clear.update((x, h+j, z) for j in range(1, 4))
        self.assertEqual(clear, set(map(tuple, p["keep_clear"])))
        self.assertEqual(len(clear), 12)
        self.assertTrue(set(keep).isdisjoint(clear | set(grid)))
        nbt = structure(SITE / "lead-corner.nbt")
        self.assertEqual(nbt["entities"], [])
        self.assertEqual(nbt["size"], [4, 5, 3])
        for block in nbt["blocks"]:
            q = tuple(x + dx for x, dx in zip(p["bounds"][0], block["pos"]))
            c = grid.pop(q)
            self.assertEqual(nbt["palette"][block["state"]],
                             {"Name": p["palette"][c].split("@")[0],
                              "Properties": p["properties"][c]})
        self.assertFalse(grid)
        xml.parse(SITE / "lead-corner.svg")
