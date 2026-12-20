"""Check the glass ceiling, preserved pier and route past the roots."""
from collections import Counter
import unittest
import xml.etree.ElementTree as xml

from test_service_hatch import SITE, read
from test_tower_windows import structure


class SilverRoom(unittest.TestCase):
    def test_landing(self):
        p = read("silver-room.json")
        stair = read("spiral.json")
        self.assertEqual(p["blocks"][:4], stair["blocks"][153:157])
        self.assertEqual(stair["walked_silver_room"], p["walk"])
        self.assertEqual([r[:4] for r in p["walk"]], [r[:4] for r in stair["blocks"][153:157]])
        self.assertEqual(p["bounds"], [[83, -105, 5], [86, -100, 9]])
        grid = {tuple(r[:3]): r[3] for r in p["blocks"]}
        self.assertEqual(len(grid), 41)
        self.assertEqual(Counter(grid.values()), dict(T=16, B=14, L=8, G=3))
        self.assertEqual(p["inventory"], Counter(p["palette"][c] for c in grid.values()))
        self.assertTrue(set(grid).isdisjoint(tuple(r[:3]) for r in read("gold-ledge.json")["blocks"]))
        self.assertTrue(set(grid).isdisjoint(map(tuple, stair["keep_clear"])))
        self.assertTrue(set(grid).isdisjoint(map(tuple, read("reliquary-feed.json")["route"])))
        keep = {tuple(r[:3]): r[3] for r in p["preserve"]}
        self.assertEqual(len(keep), 24)
        self.assertIn(".ore.silver.", keep[83, -103, 8])
        self.assertIn("prosperity", keep[83, -101, 6])
        for z in (6, 7, 8):
            self.assertEqual(grid[84, -101, z], "G")
            self.assertEqual(grid[84, -100, z], "L")
        floor = {(x, z) for x in range(83, 86) for z in range(6, 9)} - {(83, 8)}
        actual = {(x, z): l for x, y, z, l in p["floor_light"] if y == -104}
        self.assertEqual(set(actual), floor)
        self.assertTrue(all(8 <= l <= 15 for l in actual.values()))
        for x, h, z, c, light in p["walk"]:
            self.assertEqual(grid[x, h, z], c)
            self.assertEqual(actual[x, z], light)
        clear = {(x, y, z) for x, z in floor for y in range(-104, -101)}
        self.assertEqual(clear, set(map(tuple, p["keep_clear"])))
        self.assertTrue(set(keep).isdisjoint(clear | set(grid)))
        nbt = structure(SITE / "silver-room.nbt")
        self.assertEqual(nbt["entities"], [])
        self.assertEqual(nbt["size"], [4, 6, 5])
        for block in nbt["blocks"]:
            q = tuple(x + dx for x, dx in zip(p["bounds"][0], block["pos"]))
            c = grid.pop(q)
            self.assertEqual(nbt["palette"][block["state"]],
                             {"Name": p["palette"][c].split("@")[0],
                              "Properties": p["properties"][c]})
        self.assertFalse(grid)
        xml.parse(SITE / "silver-room.svg")

    def test_granite_over_roots(self):
        stair = read("spiral.json")
        b = stair["blocks"]
        self.assertEqual(b[158], [84, -106, 10, "G", "preserve"])
        self.assertEqual(b[159], [84, -106, 11, "N", "step"])
        self.assertEqual([row[2] for row in b[160:167]], [12]*7)
        self.assertEqual(b[167], [78, -112, 11, "B", "landing"])
        space = {(x, h+offset, z) for x, h, z, _, _ in b for offset in range(4)}
        self.assertTrue(space.isdisjoint({(84, -107, 10), (84, -108, 11), (84, -107, 11)}))
