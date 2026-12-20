"""Match the cutaway and Java structure to the westbound flight."""
from collections import Counter
import unittest
import xml.etree.ElementTree as xml

from test_service_hatch import SITE, read
from test_tower_windows import structure


class LadderArch(unittest.TestCase):
    def test_steps_and_shaft(self):
        turn = read("ladder-arch.json")
        spiral = read("spiral.json")
        self.assertEqual(spiral["blocks"][123:127], turn["blocks"][:4])
        self.assertEqual(spiral["walked_ladder_arch"], turn["walk"])
        self.assertEqual([r[:4] for r in turn["walk"]], [r[:4] for r in turn["blocks"][:4]])
        self.assertEqual(turn["bounds"], [[77, -89, 9], [81, -83, 11]])
        grid = {tuple(r[:3]): r[3] for r in turn["blocks"]}
        self.assertEqual(len(grid), 29)
        self.assertEqual(Counter(grid.values()), dict(T=14, B=9, E=3, L=3))
        self.assertEqual(turn["inventory"], Counter(
            "undergroundbiomes:igneous_stone_stairs@1" if c == "E" else turn["palette"][c]
            for c in grid.values()))
        self.assertTrue(set(grid).isdisjoint(tuple(r[:3]) for r in read("marble-turn.json")["blocks"]))
        self.assertTrue(set(grid).isdisjoint(map(tuple, spiral["keep_clear"])))
        clear = set()
        for x, h, z, c, light in turn["walk"]:
            self.assertTrue(8 <= light <= 15)
            self.assertEqual(grid[x, h, z], c)
            self.assertEqual(turn["properties"][c], spiral["properties"][c])
            if c == "E":
                self.assertEqual(grid[x, h-1, z], "T")
                self.assertEqual(turn["properties"][c]["facing"], "east")
            clear.update((x, h+j, z) for j in range(1, 4))
        self.assertEqual(clear, set(map(tuple, turn["keep_clear"])))
        self.assertEqual(len(clear), 12)
        keep = {tuple(r[:3]): r[3] for r in turn["preserve"]}
        self.assertEqual(len(keep), 22)
        self.assertTrue(set(keep).isdisjoint(clear | set(grid)))
        for h in range(-89, -81):
            self.assertEqual(keep[80, h, 9], "minecraft:ladder@3")
            self.assertNotEqual(keep[80, h, 8], "minecraft:air@0")
        self.assertEqual(keep[81, -86, 9], turn["palette"]["L"])
        self.assertEqual(keep[81, -82, 10], "chisel:marble2@7")
        for x, z, h, seq in [(81, 9, -85, "BT"), (79, 9, -87, "BLT"),
                             (80, 11, -86, "BLT"), (77, 10, -88, "BTB")]:
            self.assertEqual([grid[x, h+j, z] for j in range(len(seq))], list(seq))
        nbt = structure(SITE / "ladder-arch.nbt")
        self.assertEqual(nbt["entities"], [])
        self.assertEqual(nbt["size"], [5, 7, 3])
        for block in nbt["blocks"]:
            q = tuple(x + dx for x, dx in zip(turn["bounds"][0], block["pos"]))
            c = grid.pop(q)
            self.assertEqual(nbt["palette"][block["state"]],
                             {"Name": turn["palette"][c].split("@")[0],
                              "Properties": turn["properties"][c]})
        self.assertFalse(grid)
        xml.parse(SITE / "ladder-arch.svg")
