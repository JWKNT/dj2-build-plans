"""Check alignment of the two flights below the south ladder."""
from collections import Counter
import unittest
from xml.etree import ElementTree as ET
from test_service_hatch import SITE, read
from test_tower_windows import structure


class CoalSeam(unittest.TestCase):
    def test_seam(self):
        plan = read("coal-seam.json")
        ref = read("spiral.json")
        self.assertEqual(plan["anchor"], ref["anchor"])
        self.assertEqual(plan["walk"], ref["walked_coal_seam"])
        self.assertEqual([w[:4] for w in plan["walk"]], [r[:4] for r in ref["blocks"][91:99]])
        diagram = ET.parse(SITE / "coal-seam.svg")
        labels = [label.text for label in diagram.findall(".//{*}text")]
        self.assertEqual(labels.count("Coal"), 2)
        self.assertEqual(labels.count("Silver"), 4)
        self.assertEqual(labels.count("Blue"), 2)
        cells = {tuple(r[:3]): r[3] for r in plan["blocks"]}
        self.assertEqual(len(cells), 64)
        self.assertEqual(len(cells), len(plan["blocks"]))
        self.assertFalse(set(cells).intersection(map(tuple, ref["keep_clear"])))
        for name in ("blue-crossing", "ore-bend", "granite-stair", "pilot", "north-hatch", "south-crossing"):
            self.assertFalse(set(cells).intersection(tuple(r[:3]) for r in read(name + ".json")["blocks"]))
        self.assertEqual(cells[78, -68, 6], "B")
        self.assertEqual(cells[82, -71, 6], "L")
        self.assertFalse(any(x == 80 and z in (8, 9) for x, h, z in cells))
        self.assertEqual(Counter(cells.values()), dict(S=3, W=3, B=6, L=5, T=26, X=21))
        self.assertEqual(plan["bounds"], [[77, -71, 5], [83, -61, 9]])
        ore = "undergroundbiomes:igneous_stone_coal_ore@1"
        self.assertEqual(plan["preserve"], [[78, -67, 8, ore], [78, -68, 7, ore]])
        supports = {tuple(r[:3]) for r in plan["preserve"]}
        self.assertTrue(supports.isdisjoint(cells))
        headroom = set()
        for x, y, z, c, light in plan["walk"]:
            self.assertEqual(cells[x, y, z], c)
            self.assertTrue(8 <= light <= 15)
            self.assertEqual(cells[x, y + 4, z], "T")
            headroom.update((x, y + j, z) for j in range(1, 4))
            if c in "SW":
                if (x, y - 1, z) in supports:
                    supports.remove((x, y - 1, z))
                else:
                    self.assertEqual(cells[x, y - 1, z], "T")
                self.assertEqual(plan["properties"][c], ref["properties"][c])
        self.assertFalse(supports)
        self.assertEqual(set(map(tuple, plan["keep_clear"])), headroom)
        self.assertEqual(plan["inventory"], Counter(
            "undergroundbiomes:igneous_stone_stairs@1" if c in "SW" else plan["palette"][c]
            for c in cells.values()))
        nbt = structure(SITE / "coal-seam.nbt")
        self.assertEqual(nbt["entities"], [])
        for b in nbt["blocks"]:
            q = tuple(a + v for a, v in zip(b["pos"], plan["bounds"][0]))
            c = cells.pop(q)
            self.assertEqual(nbt["palette"][b["state"]],
                             {"Name": plan["palette"][c].split("@")[0], "Properties": plan["properties"][c]})
        self.assertFalse(cells)
