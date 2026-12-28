import unittest
import json
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import Counter


class TreatedWood(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((Path(__file__).parent / 'oven-gallery' / 'treated-wood.json').read_text())
        self.points = {tuple(c['at']): c['role'] for c in self.plan['cells']}

    def test_clearance(self):
        self.assertEqual(len(self.points), 16)
        self.assertEqual(len(self.plan['cells']), len(self.points))
        self.assertEqual(self.points[0, 0, 0], 'tank')
        self.assertEqual(Counter(self.points.values()), Counter(
            pipe=4, power=4, coke=2, supply=1, tank=1, transposer=1, input=1, output=1, cable=1))
        self.assertGreaterEqual(min(h for x, h, z in self.points), -3)

    def test_routes(self):
        for part, route, start in [
                ('pipe', [(0, -1), (0, -2), (0, -3), (1, -3)], 'tank'),
                ('power', [(4, -1), (4, -2), (4, -3), (3, -3)], 'supply')]:
            self.assertEqual(self.points[route[0][0], 0, 0], start)
            self.assertEqual([self.points[x, h, 0] for x, h in route], [part] * 4)
        self.assertEqual(self.points[2, -3, 0], 'transposer')

    def test_power_access(self):
        self.assertEqual(self.plan['covers'], [])
        actual = {(tuple(cell['at']), f) for cell in self.plan['access'] for f in cell['faces']}
        self.assertEqual(len(actual), 12)
        expected = {(p, f) for p, role in self.points.items() if role == 'power'
                    for f in ('north', 'south', 'down') if f != 'down' or p[1] == -3}
        expected.update({((4, -1, 0), 'west'), ((4, -2, 0), 'west')})
        self.assertEqual(actual, expected)

    def test_coke_and_boards(self):
        cells = {tuple(c['at']): c for c in self.plan['cells']}
        self.assertEqual(cells[2, -2, 0]['block'], 'storagedrawers:basicdrawers@2')
        out = self.plan['drawers']['output']
        self.assertEqual((out['front'], out['material']), ('north', 'birch'))
        keys = ['thermalfoundation:material@802', 'minecraft:coal@0', 'immersiveengineering:treated_wood@0', None]
        self.assertEqual(out['slots'], [dict(index=i, item=k, capacity=512) for i, k in enumerate(keys)])
        self.assertEqual(self.plan['fuelReserve']['count'], 64)
        self.assertFalse(self.plan['fuelReserve']['automaticRefill'])
        for y, sides, extract, insert in [(0, ['north', 'south'], 'green', 'orange'),
                                         (-1, ['down'], 'orange', 'green')]:
            line = cells[2, y, 0]
            self.assertEqual(line['role'], 'coke')
            self.assertEqual(line['item'], 'enderio:item_item_conduit@0')
            self.assertEqual([p['side'] for p in line['ports']], sides)
            for p in line['ports']:
                self.assertEqual((p['mode'], p['signal'], p['priority']), ('IN_OUT', 'IGNORE', 0))
                self.assertEqual((p['extract'], p['insert']), (extract, insert))
        plate = cells[2, -1, 0]['ports'][0]
        self.assertEqual(plate['insertFilter'], dict(item=keys[0], type='enderio:item_limited_item_filter@0',
                                                     limit=64, matchMeta=True, matchNBT=True))
        self.assertEqual(plate['extractFilter'], dict(item=keys[1], type='enderio:item_limited_item_filter@0',
                                                      limit=64, matchMeta=True, matchNBT=True))
        fuel = self.plan['fuelReserve']
        self.assertEqual(fuel['item'], out['slots'][1]['item'])
        self.assertEqual(fuel['count'], plate['extractFilter']['limit'])
        self.assertEqual(fuel['scope'], 'oven extraction')

    def test_conduits(self):
        self.assertEqual(self.plan['facades'], [])
        for cell in self.plan['cells']:
            if cell['role'] == 'power':
                self.assertEqual(cell['block'], 'enderio:block_conduit_bundle@0')
                self.assertEqual(cell['item'], 'enderio:item_power_conduit@0')
        combined = {tuple(c['at']): c for c in self.plan['feed']}
        self.assertEqual(set(combined), {(0, 1, 0), (1, 1, 0), (0, 2, 0)})
        for offset in (0, 1):
            self.assertEqual(combined[offset, 1, 0]['item'], 'enderio:item_liquid_conduit@2')
            self.assertEqual(combined[offset, 1, 0]['role'], ('insert', 'extract')[offset])
        self.assertEqual(combined[0, 2, 0]['block'], 'extrautils2:trashcanfluid@3')

    def test_diagram(self):
        site = Path(__file__).parent / 'oven-gallery'
        svg = ET.parse(site / 'service.svg')
        labels = dict(overflow='X', insert='J', extract='I', tank='T', supply='E',
                      power='F', cable='C', output='O', transposer='M', pipe='P', coke='K')
        section = {(x, h): labels[row['role']] for row in self.plan['cells'] + self.plan['feed']
                   for x, h, z in [row['at']] if z == 0}
        draw = {(4 - (int(c.get('x')) - 573) // 66, 2 - (int(c.get('y')) - 204) // 66):
                c.get('data-service') for c in svg.findall('.//{*}rect[@data-service]')}
        self.assertEqual(draw, section)
        face = {(z, y): c for x, y, z, c, _ in json.loads((site / 'plan.json').read_text())['blocks']
                if x == 7 and z <= 9}
        self.assertEqual({(3 + (int(c.get('x')) - 36) // 64, (402 - int(c.get('y'))) // 64):
                          c.get('data-tile') for c in svg.findall('.//{*}rect[@data-tile]')}, face)

    def test_ports(self):
        self.assertEqual(self.points[2, -3, 1], 'input')
        self.assertEqual(self.points[2, -2, 0], 'output')
        self.assertEqual(self.points[3, -2, 0], 'cable')
        self.assertEqual(self.plan['bus']['side'], 'west')
        self.assertEqual(self.plan['bus']['channels'], 1)
        self.assertEqual(self.plan['machine']['sides'],
                         dict(down=0, up=2, north=0, south=1, west=1, east=0))
        self.assertTrue(self.plan['machine']['autoInput'] and self.plan['machine']['autoOutput'])
        for role, face in [('input', 'south'), ('output', 'north')]:
            drawer = self.plan['drawers'][role]
            self.assertEqual(drawer['front'], face)
            self.assertTrue(drawer['locked'])
            self.assertFalse(drawer['void'])


if __name__ == '__main__':
    unittest.main()
