"""Check the second turn against the long stair plan and the in-place vein."""
from collections import Counter
import unittest
from test_service_hatch import SITE, read
from test_tower_windows import structure


class OreBend(unittest.TestCase):
    def test_bend(self):
        plan = read("ore-bend.json")
        ref = read("spiral.json")
        self.assertEqual(plan["anchor"], ref["anchor"])
        self.assertEqual(plan["walk"], ref["walked_ore_bend"])
        self.assertEqual([r[:4] for r in plan["walk"]], [r[:4] for r in ref["blocks"][75:83]])
        cells = {tuple(r[:3]): r[3] for r in plan["blocks"]}
        self.assertEqual(len(cells), 53)
        self.assertEqual(len(cells), len(plan["blocks"]))
        self.assertFalse(set(cells).intersection(map(tuple, ref["keep_clear"])))
        for name in ("granite-stair", "pilot", "north-hatch"):
            self.assertFalse(set(cells).intersection(tuple(r[:3]) for r in read(name + ".json")["blocks"]))
        vein = {tuple(r[:3]) for r in plan["preserve"]}
        self.assertEqual(vein, {(81, -56, 5), (81, -55, 6), (81, -55, 5), (82, -56, 6)})
        self.assertFalse(set(cells).intersection(vein))
        self.assertEqual(cells[81, -57, 5], "L")
        for x, y, z, c, light in plan["walk"]:
            self.assertEqual(cells[x, y, z], c)
            self.assertTrue(12 <= light <= 14)
            if c in "SW":
                self.assertEqual(cells[x, y - 1, z], "T")
                self.assertEqual(plan["properties"][c], ref["properties"][c])
        self.assertEqual(plan["inventory"], Counter(
            "undergroundbiomes:igneous_stone_stairs@1" if c in "SW" else plan["palette"][c]
            for c in cells.values()))
        nbt = structure(SITE / "ore-bend.nbt")
        self.assertEqual(nbt["entities"], [])
        for b in nbt["blocks"]:
            q = tuple(a + v for a, v in zip(b["pos"], plan["bounds"][0]))
            c = cells.pop(q)
            self.assertEqual(nbt["palette"][b["state"]],
                             {"Name": plan["palette"][c].split("@")[0], "Properties": plan["properties"][c]})
        self.assertFalse(cells)
