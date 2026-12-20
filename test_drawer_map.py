"""Match each west wall quadrant to the storage assignment used by the farm."""
import unittest
from xml.etree import ElementTree as ET
from test_service_hatch import SITE, read


class DrawerMap(unittest.TestCase):
    def test_aisle_view(self):
        bank = read("ninefold-equipment.json")["settings"]["drawer_bank"]
        doc = ET.parse(SITE / "ninefold-drawers.svg")
        cells = doc.findall(".//*[@data-position]")
        seen = {}
        for cell in cells:
            x, y, z, j = map(int, cell.get("data-position").split(","))
            self.assertNotIn((x, y, z, j), seen)
            item = cell.get("data-item")
            seen[x, y, z, j] = item
            box = cell.find("{*}rect")
            self.assertEqual(int(box.get("x")), 51 + (20 - z) * 177 + (j // 2) * 81)
            self.assertEqual(int(box.get("y")), 211 + (-120 - y) * 168 + (j % 2) * 77)
            self.assertEqual(bool(cell.findall("{*}text")), item != "-")
        expected = {(77, h, z, j): "-" for z in range(13, 21)
                    for h in (-120, -121) for j in range(4)}
        for x, h, z, items in bank["templates"]:
            for j, item in enumerate(items):
                expected[x, h, z, j] = item
        self.assertEqual(seen, expected)
        assigned = [r for r in seen.values() if r != "-"]
        self.assertEqual(len(assigned), len(set(assigned)))
        self.assertEqual(len(assigned), 26)
