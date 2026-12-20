"""Match the cutaway and Java structure to the southbound flight."""
from collections import Counter
import unittest
import xml.etree.ElementTree as xml

from test_service_hatch import SITE, read
from test_tower_windows import structure


class MarbleTurn(unittest.TestCase):
    def test_stairs_and_spires(self):
        turn = read("marble-turn.json")
        spiral = read("spiral.json")
        self.assertEqual(spiral["blocks"][119:123], turn["blocks"][:4])
        self.assertEqual(spiral["walked_marble_turn"], turn["walk"])
        self.assertEqual([r[:4] for r in turn["walk"]], [r[:4] for r in turn["blocks"][:4]])
        self.assertEqual(turn["bounds"], [[81, -86, 7], [84, -79, 11]])
        grid = {tuple(r[:3]): r[3] for r in turn["blocks"]}
        self.assertEqual(len(grid), 30)
        self.assertEqual(Counter(grid.values()), dict(G=11, T=8, B=5, N=3, L=3))
        self.assertEqual(turn["inventory"], Counter(
            "undergroundbiomes:igneous_stone_stairs@1" if c == "N" else turn["palette"][c]
            for c in grid.values()))
        self.assertTrue(set(grid).isdisjoint(tuple(r[:3]) for r in read("cavern-span.json")["blocks"]))
        self.assertTrue(set(grid).isdisjoint(map(tuple, spiral["keep_clear"])))
        clear = set()
        for x, h, z, c, light in turn["walk"]:
            self.assertTrue(8 <= light <= 15)
            self.assertEqual(grid[x, h, z], c)
            self.assertEqual(turn["properties"][c], spiral["properties"][c])
            if c == "N":
                self.assertEqual(grid[x, h-1, z], "T")
                self.assertEqual(turn["properties"][c]["facing"], "north")
            clear.update((x, h+j, z) for j in range(1, 4))
        self.assertEqual(clear, set(map(tuple, turn["keep_clear"])))
        self.assertEqual(len(clear), 12)
        keep = {tuple(r[:3]): r[3] for r in turn["preserve"]}
        self.assertEqual(len(keep), 14)
        self.assertTrue(set(keep).isdisjoint(clear | set(grid)))
        for x, z, height in [(83, 9, 2), (84, 10, 3)]:
            self.assertEqual(keep[x, -86, z], "minecraft:stone@1")
            for j in range(height):
                self.assertEqual(keep[x, -85+j, z], "quark:granite_speleothem@" + str(height-1-j))
        for x, z, h, seq in [(83, 7, -83, "BGG"), (83, 8, -85, "TBGG"),
                             (84, 9, -85, "GGGG"), (83, 10, -85, "GGG")]:
            self.assertEqual([grid[x, h+j, z] for j in range(len(seq))], list(seq))
        nbt = structure(SITE / "marble-turn.nbt")
        self.assertEqual(nbt["entities"], [])
        self.assertEqual(nbt["size"], [4, 8, 5])
        for block in nbt["blocks"]:
            q = tuple(x + dx for x, dx in zip(turn["bounds"][0], block["pos"]))
            c = grid.pop(q)
            self.assertEqual(nbt["palette"][block["state"]],
                             {"Name": turn["palette"][c].split("@")[0],
                              "Properties": turn["properties"][c]})
        self.assertFalse(grid)
        xml.parse(SITE / "marble-turn.svg")
