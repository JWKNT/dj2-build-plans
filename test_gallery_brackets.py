from pathlib import Path
from xml.etree import ElementTree
import unittest
import json
from test_tower_windows import structure


class GalleryBrackets(unittest.TestCase):
    def test_corbels(self):
        path = Path(__file__).parent / "east-machine-gallery"
        data = json.loads((path / "brackets.json").read_text())
        cells = {(x, y, z): c for x, y, z, c, phase in data["blocks"]}
        self.assertEqual(len(cells), 43)
        self.assertEqual(len(data["blocks"]), 43)
        self.assertEqual(data["counts"], {"D": 4, "B": 6, "S": 6, "G": 6, "C": 21})
        self.assertGreaterEqual(min(data["aisleLight"]), 8)
        self.assertGreaterEqual(min(data["roofLight"]), 8)
        for x in (55, 56, 57):
            for z in range(-4, 5):
                self.assertEqual(cells[x, 8, z], "G" if abs(z) == 4 else "C")
        for r, base, codes in ((4, 5, "BSD"), (3, 6, "SB"), (2, 7, "BS"), (1, 8, "D")):
            for z in (r, -r):
                for y, c in enumerate(codes, base):
                    self.assertEqual(cells[58, y, z], c)
        model = structure(path / "brackets.nbt")
        self.assertEqual(model["size"], [4, 4, 9])
        self.assertEqual(model["entities"], [])
        for block in model["blocks"]:
            x, y, z = block["pos"]
            key = cells.pop((x + 55, y + 5, z - 4))
            tile = data["palette"][key]
            self.assertEqual(model["palette"][block["state"]], {
                "Name": tile["id"], "Properties": {"variation": str(tile["meta"])}})
        self.assertFalse(cells)
        self.assertEqual(len(ElementTree.parse(path / 'brackets.svg').findall('.//{*}rect[@width="28"]')), 27)
