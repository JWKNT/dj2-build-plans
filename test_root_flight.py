"""The natural landing and the roots must stay outside the placement list."""
from collections import Counter
import unittest
import xml.etree.ElementTree as xml

from test_service_hatch import SITE, read
from test_tower_windows import structure


class RootFlight(unittest.TestCase):
    def test_south_descent(self):
        p = read("root-flight.json")
        stair = read("spiral.json")
        flight = stair["blocks"][157:161]
        self.assertEqual(p["blocks"][:3], [r for r in flight if r[4] != "preserve"])
        self.assertEqual(stair["walked_root_flight"], p["walk"])
        self.assertEqual([r[:4] for r in p["walk"]], [r[:4] for r in flight])
        self.assertEqual(p["bounds"], [[83, -107, 9], [85, -101, 13]])
        grid = {tuple(r[:3]): r[3] for r in p["blocks"]}
        self.assertEqual(len(grid), 26)
        self.assertEqual(Counter(grid.values()), dict(T=16, B=3, L=5, N=2))
        self.assertEqual(p["inventory"], Counter(
            "undergroundbiomes:igneous_stone_stairs@1" if c == "N" else p["palette"][c]
            for c in grid.values()))
        for name in ("silver-room", "pilot", "riser-chamber", "ladder-arch", "gold-ledge"):
            self.assertTrue(set(grid).isdisjoint(tuple(r[:3]) for r in read(name+".json")["blocks"]))
        self.assertTrue(set(grid).isdisjoint(map(tuple, stair["keep_clear"])))
        self.assertTrue(set(grid).isdisjoint(map(tuple, read("reliquary-feed.json")["route"])))
        keep = {tuple(r[:3]): r[3] for r in p["preserve"]}
        self.assertEqual(len(keep), 18)
        for h, z in [(-106, 10), (-107, 11), (-108, 12)]:
            self.assertEqual(keep[84, h, z], stair["palette"]["G"])
            self.assertIn("quark:roots", keep[84, h-1, z])
        self.assertIn("white_flower", keep[84, -108, 11])
        clear = set()
        for x, h, z, c, light in p["walk"]:
            self.assertTrue(8 <= light <= 15)
            if c == "G":
                self.assertEqual(keep[x, h, z], stair["palette"][c])
            else:
                self.assertEqual(grid[x, h, z], c)
            if c == "N":
                self.assertEqual(keep[x, h-1, z], stair["palette"]["G"])
                self.assertEqual(p["properties"][c]["facing"], "north")
            clear.update((x, h+j, z) for j in range(1, 4))
        self.assertEqual(clear, set(map(tuple, p["keep_clear"])))
        self.assertEqual(len(clear), 12)
        self.assertTrue(set(keep).isdisjoint(clear | set(grid)))
        nbt = structure(SITE / "root-flight.nbt")
        self.assertEqual(nbt["entities"], [])
        self.assertEqual(nbt["size"], [3, 7, 5])
        for block in nbt["blocks"]:
            q = tuple(x + dx for x, dx in zip(p["bounds"][0], block["pos"]))
            c = grid.pop(q)
            self.assertEqual(nbt["palette"][block["state"]],
                             {"Name": p["palette"][c].split("@")[0],
                              "Properties": p["properties"][c]})
        self.assertFalse(grid)
        xml.parse(SITE / "root-flight.svg")
