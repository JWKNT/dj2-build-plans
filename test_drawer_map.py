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
        self.assertEqual(len(assigned), 51)
        self.assertEqual(seen[77,-121,20,3], 'enderio:block_enderman_skull@0')
        self.assertEqual(seen[83,-121,13,0], 'enderio:item_material@20')

    def test_capacity(self):
        bank = read('ninefold-equipment.json')['settings']['drawer_bank']
        extra = bank['capacity_upgrades']
        self.assertEqual((bank['void_upgrades'], bank['locked']), (32, 32))
        samples = {tuple(t[:3]):t[3] for t in bank['templates']}
        rows = extra['installed']
        self.assertEqual(len(rows), 5)
        doc = ET.parse(SITE / 'ninefold-drawers.svg')
        marks = {(int(r.get('x')), int(r.get('y'))): int(r.get('data-stacks'))
                 for r in doc.findall('.//*[@data-stacks]')}
        self.assertEqual(len(marks), 5)
        self.assertEqual([r['stacks_per_slot'] for r in rows], [32, 32, 96, 96, 64])
        for row, z in zip(rows, (13, 14, 16, 17, 18)):
            x, h, south = row['at']
            self.assertEqual((x, h, south), (77, -120 if z == 18 else -121, z))
            self.assertEqual(len(samples[x, h, z]), extra['slots_per_drawer'])
            factor = sum(extra['tier_multipliers'][str(t)] for t in row['tiers'])
            self.assertEqual(row['stacks_per_slot'], extra['base_stacks_per_slot'] * factor)
            self.assertEqual(marks[46 + (20-z)*177, 206 + (-120-h)*168], row['stacks_per_slot'])
