"""Match each west wall quadrant to the storage assignment used by the farm."""
import unittest
from xml.etree import ElementTree as ET
from test_service_hatch import SITE, read


class DrawerMap(unittest.TestCase):
    def test_aisle_view(self):
        bank = read("ninefold-equipment.json")["settings"]["drawer_bank"]
        seen = {}
        for wall, filename in [(77,'ninefold-drawers.svg'),(83,'ninefold-east-drawers.svg')]:
            doc = ET.parse(SITE / filename)
            cells = doc.findall(".//*[@data-position]")
            self.assertEqual(len(cells), 64)
            for cell in cells:
                x, y, z, j = map(int, cell.get("data-position").split(","))
                self.assertEqual(x, wall)
                self.assertNotIn((x, y, z, j), seen)
                item = cell.get("data-item")
                seen[x, y, z, j] = item
                box = cell.find("{*}rect")
                column = (20-z) if x==77 else (z-13)
                self.assertEqual(int(box.get("x")), 51 + column * 177 + (j // 2) * 81)
                self.assertEqual(int(box.get("y")), 211 + (-120 - y) * 168 + (j % 2) * 77)
                self.assertEqual(bool(cell.findall("{*}text")), item != "-")
        expected = {(x, h, z, j): "-" for x in (77,83) for z in range(13, 21)
                    for h in (-120, -121) for j in range(4)}
        for x, h, z, items in bank["templates"]:
            for j, item in enumerate(items):
                expected[x, h, z, j] = item
        self.assertEqual(seen, expected)
        self.assertEqual(seen[83,-121,20,0], 'bewitchment:ectoplasm@0')
        self.assertEqual(seen[83,-121,20,1], 'minecraft:potato@0')
        self.assertEqual(seen[83,-121,20,2], 'thermalfoundation:material@771')
        self.assertEqual(seen[83,-121,20,3], 'minecraft:porkchop@0')
        self.assertEqual(seen[77,-120,19,2], 'thaumcraft:brain@0')
        self.assertEqual(seen[77,-120,19,3], 'minecraft:skull@4')
        assigned = [r for r in seen.values() if r != "-"]
        self.assertEqual(len(assigned), len(set(assigned)))
        self.assertEqual(len(assigned), 49)
