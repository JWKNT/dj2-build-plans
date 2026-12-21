import json
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent / 'aster-foundry'


def read(name):
    return json.loads((HERE / (name + '.json')).read_text())


class FoundryTests(unittest.TestCase):
    def setUp(self):
        self.routes = read('routing-study')['banks']
        self.shell = {tuple(r[:3]) for r in read('plan')['blocks']}
        equipment = read('equipment')
        self.at = {tuple(r['position']): r for r in equipment['installed']}
        self.trim = {tuple(r['position']): r for r in equipment['trim']}
        self.assertEqual(len(self.at), len(equipment['installed']))
        self.assertEqual(len(self.trim), len(equipment['trim']))

    def test_power_and_access(self):
        occupied = self.shell | set(self.at) | set(self.trim)
        self.assertEqual(len(occupied), len(self.shell) + len(self.at) + len(self.trim))
        for bank in self.routes.values():
            for p in map(tuple, bank['installed']['cable_cells']):
                self.assertNotIn(p, occupied)
                occupied.add(p)
        for r in self.at.values():
            for field in ['access', 'keep_clear']:
                if field in r:
                    self.assertNotIn(tuple(r[field]), occupied)
        for x in range(32, 39):
            self.assertIn([x, 0, -6], self.routes['ore']['installed']['cable_cells'])
        for x in range(35, 39):
            self.assertEqual(self.at[x, 1, -6]['power'], [x, 0, -6])
        for x in (39, 40):
            self.assertIn((x, 0, -6), self.shell)

    def test_carbon_route(self):
        bank = self.routes['steel']
        path = bank['installed']['item_flow']['carbon_route']
        self.assertEqual(path, [[36, 1, 6], *bank['item_conduit'], [34, 2, 7]])
        for a, b in zip(path, path[1:]):
            self.assertEqual(sum(abs(i - j) for i, j in zip(a, b)), 1)
        for pos in path[1:-1]:
            self.assertEqual(self.at[tuple(pos)]['name'], 'Itemduct')
        servo = self.at[36, 1, 7]['servo']
        self.assertEqual(servo['face'], 'north')
        self.assertEqual(servo['allow'], ['mekanism:compressedcarbon@0'])
        self.assertEqual(servo['redstone'], 'ignored')
        for x in (33, 34):
            self.assertEqual(self.at[x, 2, 7]['name'], 'Carbon chest half')
            self.assertEqual(self.at[x, 1, 7]['destination'], [x, 1, 6])
            self.assertEqual(self.at[x, 1, 6]['infusion_input'], 'south')
        for x in (32, 33, 34):
            self.assertEqual(self.at[x, 1, 6]['item_eject'], 'west')
        self.assertTrue(self.at[31, 1, 6]['item_locked'])

    def test_front_test(self):
        t = self.at[36, 1, 6]['load_test']
        self.assertEqual(t['steel_returned'], 8)
        self.assertEqual(t['iron_before'] - t['iron_after'], t['steel_returned'])
        self.assertEqual(t['enriched_before'], t['enriched_after'])
        self.assertEqual(t['carbon_before'], t['carbon_after'])
        self.assertEqual(t['mekanism:compressedcarbon@0'], 2)

    def test_signs_and_panels(self):
        for x in (37, 38):
            self.assertEqual(self.trim[x, 1, 6]['item'], 'chisel:tyrian@11')
        for x in (31, 35, 36):
            self.assertEqual(self.trim[x, 2, 5]['item'], 'minecraft:wall_sign@2')
        for (x, h, z), row in self.trim.items():
            if 'text' in row:
                self.assertEqual(len(row['text']), 4)
                self.assertIn((x, h, z + (1 if z > 0 else -1)), self.shell)

    def test_drawings(self):
        for f in HERE.glob('*.svg'):
            ET.parse(f)
        for f in ('north-bank.svg', 'steel-bank.svg', 'cutaway.svg'):
            text = (HERE / f).read_text()
            self.assertNotIn('>Spare<', text)
            self.assertNotIn('Future refill', text)
