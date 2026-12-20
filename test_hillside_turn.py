"""Check the hillside extension against the original staircase and its ladder clearance."""
from collections import Counter
import unittest
from test_service_hatch import SITE, read
from test_tower_windows import structure


class HillsideTurn(unittest.TestCase):
    def test_extension(self):
        turn = read("hillside-turn.json")
        plan = read("spiral.json")
        self.assertEqual(turn["walk"], plan["walked_hillside"])
        self.assertEqual([r[:4] for r in turn["walk"]], [r[:4] for r in plan["blocks"][48:55]])
        self.assertEqual(turn["walk"][-1][:4], [82, -39, 10, "B"])
        self.assertTrue(all(8 <= r[4] <= 15 for r in turn["walk"]))
        cells = {(x, h, z): c for x, h, z, c, stage in turn["blocks"]}
        self.assertEqual(len(cells), len(turn["blocks"]))
        self.assertTrue(all((80, y, z) not in cells for y in range(-123, 1) for z in (7, 9)))
        self.assertFalse(set(cells).intersection(map(tuple, plan["keep_clear"])))
        self.assertEqual(len(turn["keep_clear"]), 21)
        for x, h, z, c, light in turn["walk"]:
            self.assertEqual(cells[x, h, z], c)
            if c in ("N", "W"):
                self.assertEqual(cells[x, h - 1, z], "T")
            for dy in (1, 2, 3):
                self.assertIn([x, h + dy, z], turn["keep_clear"])
        self.assertEqual(Counter("undergroundbiomes:igneous_stone_stairs@1" if c in ("N", "W")
                                 else turn["palette"][c] for c in cells.values()), turn["inventory"])
        obj = structure(SITE / "hillside-turn.nbt")
        self.assertEqual(len(obj["blocks"]), len(cells))
        for block in obj["blocks"]:
            q = tuple(a + b for a, b in zip(turn["bounds"][0], block["pos"]))
            c = cells.pop(q)
            self.assertEqual(obj["palette"][block["state"]],
                             {"Name": turn["palette"][c].split("@")[0], "Properties": turn["properties"][c]})
        self.assertFalse(cells)
