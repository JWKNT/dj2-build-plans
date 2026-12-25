from pathlib import Path
from xml.etree import ElementTree
import unittest
import json
from test_tower_windows import structure


class PressRoad(unittest.TestCase):
    def test_roof(self):
        path = Path(__file__).parent / "heavy-machinery"
        data = json.loads((path / "press-road.json").read_text())
        cells = {(x, y, z): c for x, y, z, c, phase in data["blocks"]}
        self.assertEqual(len(cells), 63)
        self.assertEqual(len(data["blocks"]), 63)
        self.assertEqual(data["counts"], {"D": 2, "B": 2, "S": 2, "G": 12, "C": 42, "L": 3})
        self.assertGreaterEqual(min(data["aisleLight"]), 8)
        self.assertGreaterEqual(min(data["roofLight"]), 8)
        for x in range(40, 47):
            for z in range(-4, 5):
                expected = "DLSBLBSLD"[z + 4] if x == 43 else "G" if abs(z) == 4 else "C"
                self.assertEqual(cells[x, 8, z], expected)
        model = structure(path / "press-road.nbt")
        self.assertEqual(model["size"], [7, 1, 9])
        self.assertEqual(model["entities"], [])
        for block in model["blocks"]:
            x, y, z = block["pos"]
            key = cells.pop((x + 40, y + 8, z - 4))
            tile = data["palette"][key]
            self.assertEqual(model["palette"][block["state"]], {
                "Name": tile["id"], "Properties": {"variation": str(tile["meta"])}})
        self.assertFalse(cells)
        self.assertEqual(len(ElementTree.parse(path / 'press-road.svg').findall('.//{*}g')), 63)
