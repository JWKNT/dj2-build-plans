"""Keep the first window aligned with the descending flight."""
from collections import Counter
import unittest

from test_service_hatch import SITE, read
from test_tower_windows import structure


class CavernWindow(unittest.TestCase):
    def test_window(self):
        plan = read("cavern-window.json")
        spiral = read("spiral.json")
        self.assertEqual(spiral["blocks"][111:115], plan["blocks"][:4])
        self.assertEqual(spiral["walked_cavern_window"], plan["walk"])
        self.assertEqual([r[:4] for r in plan["walk"]], [r[:4] for r in plan["blocks"][:4]])
        self.assertEqual(plan["bounds"], [[77, -80, 5], [79, -73, 9]])
        grid = {tuple(r[:3]): r[3] for r in plan["blocks"]}
        self.assertEqual(len(grid), 32)
        self.assertEqual(Counter(grid.values()), dict(S=3, X=10, B=4, T=10, L=2, G=3))
        self.assertEqual(plan["inventory"], Counter(
            "undergroundbiomes:igneous_stone_stairs@1" if c == "S" else plan["palette"][c]
            for c in grid.values()))
        self.assertEqual([grid[78, h, 5] for h in range(-80, -76)], list("BGGG"))
        self.assertEqual(plan["properties"]["G"], read("tower-windows.json")["properties"]["G"])
        self.assertTrue(set(grid).isdisjoint(tuple(r[:3]) for r in read("tin-bend.json")["blocks"]))
        self.assertTrue(set(grid).isdisjoint(map(tuple, spiral["keep_clear"])))
        keep = {tuple(r[:3]): r[3] for r in plan["preserve"]}
        self.assertEqual(len(keep), 13)
        self.assertEqual(sum(".ore.aluminum.name@" in k for k in keep.values()), 8)
        self.assertEqual(sum("limestone" in k for k in keep.values()), 3)
        headroom = set()
        for x, h, z, c, light in plan["walk"]:
            self.assertTrue(8 <= light <= 15)
            self.assertEqual(grid[x, h, z], c)
            self.assertEqual(grid[x, h+4, z], "T")
            self.assertEqual(plan["properties"][c], spiral["properties"][c])
            if c == "S":
                if z == 8:
                    self.assertIn(".ore.aluminum.name@", keep[x, h-1, z])
                else:
                    self.assertEqual(grid[x, h-1, z], "T")
            headroom.update((x, h+j, z) for j in range(1, 4))
        self.assertEqual(headroom, set(map(tuple, plan["keep_clear"])))
        self.assertEqual(len(headroom), 12)
        self.assertTrue(set(keep).isdisjoint(headroom | set(grid)))
        nbt = structure(SITE / "cavern-window.nbt")
        self.assertEqual(nbt["entities"], [])
        self.assertEqual(nbt["size"], [3, 8, 5])
        for block in nbt["blocks"]:
            q = tuple(x + dx for x, dx in zip(plan["bounds"][0], block["pos"]))
            c = grid.pop(q)
            self.assertEqual(nbt["palette"][block["state"]],
                             {"Name": plan["palette"][c].split("@")[0],
                              "Properties": plan["properties"][c]})
        self.assertFalse(grid)
