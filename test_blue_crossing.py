"""Check alignment of the two flights around the south ladder."""
from collections import Counter
import unittest
from test_service_hatch import SITE, read
from test_tower_windows import structure


class BlueCrossing(unittest.TestCase):
    def test_crossing(self):
        plan = read("blue-crossing.json")
        ref = read("spiral.json")
        self.assertEqual(plan["anchor"], ref["anchor"])
        self.assertEqual(plan["walk"], ref["walked_blue_crossing"])
        self.assertEqual([w[:4] for w in plan["walk"]], [r[:4] for r in ref["blocks"][83:91]])
        cells = {tuple(r[:3]): r[3] for r in plan["blocks"]}
        self.assertEqual(len(cells), 63)
        self.assertEqual(len(cells), len(plan["blocks"]))
        self.assertFalse(set(cells).intersection(map(tuple, ref["keep_clear"])))
        for name in ("ore-bend", "granite-stair", "pilot", "north-hatch", "south-crossing"):
            self.assertFalse(set(cells).intersection(tuple(r[:3]) for r in read(name + ".json")["blocks"]))
        self.assertEqual(cells[80, -64, 10], "B")
        self.assertEqual(cells[78, -65, 10], "L")
        self.assertEqual([cells[80, h, 11] for h in range(-63, -60)], list("XBX"))
        self.assertFalse(any(x == 80 and z in (8, 9) for x, h, z in cells))
        self.assertEqual(Counter(cells.values()), dict(N=3, E=2, B=8, L=5, T=22, X=23))
        self.assertEqual(cells[79, -62, 9], "B")
        self.assertEqual(cells[81, -62, 9], "B")
        self.assertNotIn((81, -59, 9), cells)
        headroom = set()
        for x, y, z, c, light in plan["walk"]:
            self.assertEqual(cells[x, y, z], c)
            self.assertTrue(8 <= light <= 15)
            self.assertEqual(cells[x, y + 4, z], "T")
            headroom.update((x, y + j, z) for j in range(1, 4))
            if c in "NE":
                self.assertEqual(cells[x, y - 1, z], "T")
                self.assertEqual(plan["properties"][c], ref["properties"][c])
        self.assertEqual(set(map(tuple, plan["keep_clear"])), headroom)
        self.assertEqual(plan["inventory"], Counter(
            "undergroundbiomes:igneous_stone_stairs@1" if c in "NE" else plan["palette"][c]
            for c in cells.values()))
        nbt = structure(SITE / "blue-crossing.nbt")
        self.assertEqual(nbt["entities"], [])
        for b in nbt["blocks"]:
            q = tuple(a + v for a, v in zip(b["pos"], plan["bounds"][0]))
            c = cells.pop(q)
            self.assertEqual(nbt["palette"][b["state"]],
                             {"Name": plan["palette"][c].split("@")[0], "Properties": plan["properties"][c]})
        self.assertFalse(cells)
