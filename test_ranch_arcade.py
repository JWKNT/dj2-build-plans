import json
from collections import Counter
from pathlib import Path
import unittest
from test_tower_windows import structure

farm = Path(__file__).resolve().parent / "hub-service-walk" / "farming"


class RanchArcade(unittest.TestCase):
    def setUp(self):
        self.doc = json.loads((farm / "ranch-arcade.json").read_text())
        self.cells = {(x, y, z): code for x, y, z, code, phase in self.doc["blocks"]}

    def test_clearance(self):
        self.assertEqual(self.doc["origin"], json.loads((farm / "ranch.json").read_text())["origin"])
        self.assertEqual(len(self.cells), 93)
        self.assertEqual(self.doc["counts"], dict(M=44, G=24, D=18, L=7))
        self.assertEqual(Counter(self.cells.values()), self.doc["counts"])
        for (x, y, z), code in self.cells.items():
            self.assertEqual(self.cells[32-x, y, z], code)
            if 14 <= x <= 18:
                self.assertEqual((y, z), (4, 35))
            if y < 3:
                self.assertIn(x, (10, 22))
                self.assertIn(z, (30, 35))
        for x in (10, 22):
            for z in (30, 35):
                self.assertEqual([self.cells[x, y, z] for y in (1, 2, 3)], list("DGM"))

    def test_structure(self):
        nbt = structure(farm / "ranch-arcade.nbt")
        self.assertEqual(nbt["size"], [13, 4, 9])
        self.assertFalse(nbt["entities"])
        for block in nbt["blocks"]:
            x, y, z = block["pos"]
            item = self.doc["palette"][self.cells.pop((x+10, y+1, z+27))]
            self.assertEqual(nbt["palette"][block["state"]],
                             {"Name": item["id"], "Properties": item["properties"]})
        self.assertFalse(self.cells)
