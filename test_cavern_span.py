"""Validate the step, sill and support pattern against the installed structure."""
from collections import Counter
import unittest
import xml.etree.ElementTree as xml

from test_service_hatch import SITE, read
from test_tower_windows import structure


class CavernSpan(unittest.TestCase):
    def test_corner(self):
        span = read("cavern-span.json")
        spiral = read("spiral.json")
        self.assertEqual(spiral["blocks"][115:119], span["blocks"][:4])
        self.assertEqual(spiral["walked_cavern_span"], span["walk"])
        self.assertEqual([r[:4] for r in span["walk"]], [r[:4] for r in span["blocks"][:4]])
        self.assertEqual(span["bounds"], [[79, -83, 5], [83, -76, 7]])
        grid = {tuple(r[:3]): r[3] for r in span["blocks"]}
        self.assertEqual(len(grid), 43)
        self.assertEqual(Counter(grid.values()), dict(G=15, T=13, B=9, W=3, L=2, X=1))
        self.assertEqual(span["inventory"], Counter(
            "undergroundbiomes:igneous_stone_stairs@1" if c == "W" else span["palette"][c]
            for c in grid.values()))
        self.assertTrue(set(grid).isdisjoint(tuple(r[:3]) for r in read("cavern-window.json")["blocks"]))
        self.assertTrue(set(grid).isdisjoint(map(tuple, spiral["keep_clear"])))
        clear = set()
        for x, h, z, c, light in span["walk"]:
            self.assertTrue(8 <= light <= 15)
            self.assertEqual(grid[x, h, z], c)
            self.assertEqual(grid[x, h+4, z], "T")
            self.assertEqual(span["properties"][c], spiral["properties"][c])
            self.assertEqual([grid[x, h+j, 5] for j in range(4)], list("BGGG"))
            if c == "W":
                self.assertEqual(grid[x, h-1, z], "T")
            else:
                self.assertEqual([grid[x+1, h+j, z] for j in range(4)], list("BGGG"))
            clear.update((x, h+j, z) for j in range(1, 4))
        self.assertEqual(clear, set(map(tuple, span["keep_clear"])))
        self.assertEqual(len(clear), 12)
        keep = {tuple(r[:3]): r[3] for r in span["preserve"]}
        self.assertEqual(len(keep), 14)
        self.assertTrue(set(keep).isdisjoint(clear | set(grid)))
        for y in range(-84, -77):
            self.assertEqual(keep[80, y, 9], "minecraft:ladder@3")
            self.assertNotEqual(keep[80, y, 8], "minecraft:air@0")
        nbt = structure(SITE / "cavern-span.nbt")
        self.assertEqual(nbt["entities"], [])
        self.assertEqual(nbt["size"], [5, 8, 3])
        for block in nbt["blocks"]:
            q = tuple(x + dx for x, dx in zip(span["bounds"][0], block["pos"]))
            c = grid.pop(q)
            self.assertEqual(nbt["palette"][block["state"]],
                             {"Name": span["palette"][c].split("@")[0],
                              "Properties": span["properties"][c]})
        self.assertFalse(grid)
        xml.parse(SITE / "cavern-span.svg")
