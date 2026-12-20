"""Match the cutaway and Java structure to the northbound flight."""
from collections import Counter
import unittest
import xml.etree.ElementTree as xml

from test_service_hatch import SITE, read
from test_tower_windows import structure


class QuartzPass(unittest.TestCase):
    def test_vein_layout(self):
        turn = read("quartz-pass.json")
        spiral = read("spiral.json")
        self.assertEqual(spiral["blocks"][127:131], turn["blocks"][:4])
        self.assertEqual(spiral["walked_quartz_pass"], turn["walk"])
        self.assertEqual([r[:4] for r in turn["walk"]], [r[:4] for r in turn["blocks"][:4]])
        self.assertEqual(turn["bounds"], [[77, -92, 5], [79, -85, 9]])
        grid = {tuple(r[:3]): r[3] for r in turn["blocks"]}
        self.assertEqual(len(grid), 23)
        self.assertEqual(Counter(grid.values()), dict(T=12, B=5, S=3, L=3))
        self.assertEqual(turn["inventory"], Counter(
            "undergroundbiomes:igneous_stone_stairs@1" if c == "S" else turn["palette"][c]
            for c in grid.values()))
        self.assertTrue(set(grid).isdisjoint(tuple(r[:3]) for r in read("ladder-arch.json")["blocks"]))
        self.assertTrue(set(grid).isdisjoint(map(tuple, spiral["keep_clear"])))
        clear = set()
        for x, h, z, c, light in turn["walk"]:
            self.assertTrue(8 <= light <= 15)
            self.assertEqual(grid[x, h, z], c)
            self.assertEqual(turn["properties"][c], spiral["properties"][c])
            if c == "S":
                self.assertEqual(grid[x, h-1, z], "T")
                self.assertEqual(turn["properties"][c]["facing"], "south")
            clear.update((x, h+j, z) for j in range(1, 4))
        self.assertEqual(clear, set(map(tuple, turn["keep_clear"])))
        self.assertEqual(len(clear), 12)
        keep = {tuple(r[:3]): r[3] for r in turn["preserve"]}
        self.assertEqual(len(keep), 17)
        self.assertTrue(set(keep).isdisjoint(clear | set(grid)))
        for q in [(77, -87, 9), (77, -87, 8), (78, -86, 8), (79, -90, 7), (79, -91, 7)]:
            self.assertIn("actuallyadditions_block_misc_3", keep[q])
        for q in [(78, -87, 7), (79, -88, 7), (79, -88, 8), (79, -87, 7), (79, -87, 8)]:
            self.assertIn("_coal_ore", keep[q])
        arch = read("ladder-arch.json")
        self.assertEqual([r[:3] for r in arch["temporary"]], [[78, -87, 9]])
        self.assertIn((78, -87, 9), clear)
        self.assertTrue((set(grid) | clear).isdisjoint(tuple(r[:3]) for r in arch["preserve"]))
        self.assertEqual([r[:3] for r in turn["temporary"]], [[79, -91, 6]])
        self.assertEqual(grid[79, -89, 7], "L")
        self.assertEqual(grid[77, -88, 8], "L")
        self.assertEqual(grid[77, -90, 6], "L")
        nbt = structure(SITE / "quartz-pass.nbt")
        self.assertEqual(nbt["entities"], [])
        self.assertEqual(nbt["size"], [3, 8, 5])
        for block in nbt["blocks"]:
            q = tuple(x + dx for x, dx in zip(turn["bounds"][0], block["pos"]))
            c = grid.pop(q)
            self.assertEqual(nbt["palette"][block["state"]],
                             {"Name": turn["palette"][c].split("@")[0],
                              "Properties": turn["properties"][c]})
        self.assertFalse(grid)
        xml.parse(SITE / "quartz-pass.svg")
