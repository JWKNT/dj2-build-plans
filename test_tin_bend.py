"""Check the route, preserved veins, walk evidence, and Java overlay together."""
from collections import Counter
import unittest
import xml.etree.ElementTree as xml

from test_service_hatch import SITE, read
from test_tower_windows import structure


class TinBend(unittest.TestCase):
    def test_route(self):
        spiral = read("spiral.json")
        bend = read("tin-bend.json")
        self.assertEqual(spiral["blocks"][103:111], bend["blocks"][:8])
        self.assertEqual(spiral["walked_tin_bend"], bend["walk"])
        self.assertEqual([r[:4] for r in bend["walk"]], [r[:4] for r in bend["blocks"][:8]])
        self.assertEqual(bend["bounds"], [[77, -77, 10], [82, -70, 13]])
        grid = {tuple(r[:3]): r[3] for r in bend["blocks"]}
        self.assertEqual(len(grid), 50)
        self.assertEqual(Counter(grid.values()), dict(E=2, N=1, X=15, B=8, T=19, L=5))
        self.assertEqual(Counter(r[4] for r in bend["blocks"]),
                         dict(panel=33, cap=6, landing=5, step=3, support=3))
        self.assertEqual(bend["inventory"], Counter(
            "undergroundbiomes:igneous_stone_stairs@1" if c in "NE" else bend["palette"][c]
            for c in grid.values()))
        self.assertTrue(set(grid).isdisjoint(tuple(r[:3]) for r in read("iron-corner.json")["blocks"]))
        self.assertTrue(set(grid).isdisjoint(map(tuple, spiral["keep_clear"])))
        roof = {(79, -72, 12), (78, -73, 12)}
        headroom = set()
        for x, h, z, c, light in bend["walk"]:
            self.assertTrue(8 <= light <= 15)
            self.assertEqual(grid[x, h, z], c)
            if (x, h+4, z) not in roof:
                self.assertEqual(grid[x, h+4, z], "T")
            self.assertEqual(bend["properties"][c], spiral["properties"][c])
            if c in "NE":
                self.assertEqual(grid[x, h-1, z], "T")
            headroom.update((x, h+j, z) for j in range(1, 4))
        self.assertEqual(headroom, set(map(tuple, bend["keep_clear"])))
        self.assertEqual(len(headroom), 24)
        keep = {tuple(r[:3]): r[3] for r in bend["preserve"]}
        self.assertEqual(len(keep), 9)
        self.assertEqual({q for q, k in keep.items() if k == "undergroundbiomes:igneous_stone@1"}, roof)
        self.assertEqual({q for q, k in keep.items() if ".ore.tin.name@" in k},
                         set(map(tuple, spiral["tin_to_retain"])))
        self.assertEqual({q for q, k in keep.items() if "ore_fluid@" in k},
                         {(82, -75, 12), (82, -74, 12)})
        self.assertTrue(set(keep).isdisjoint(headroom | set(grid)))
        nbt = structure(SITE / "tin-bend.nbt")
        self.assertEqual(nbt["entities"], [])
        self.assertEqual(nbt["size"], [6, 8, 4])
        for block in nbt["blocks"]:
            q = tuple(x + dx for x, dx in zip(bend["bounds"][0], block["pos"]))
            c = grid.pop(q)
            self.assertEqual(nbt["palette"][block["state"]],
                             {"Name": bend["palette"][c].split("@")[0],
                              "Properties": bend["properties"][c]})
        self.assertFalse(grid)
        tree = xml.parse(SITE / "tin-bend.svg")
        self.assertEqual([int(node.get("data-index")) for node in tree.iter() if node.get("data-index")],
                         list(range(102, 111)))
