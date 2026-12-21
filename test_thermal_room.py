import json
import unittest
from collections import Counter
from pathlib import Path


class ThermalRoom(unittest.TestCase):
    root = Path(__file__).parent / 'hub-service-walk'
    plan = json.loads((root / 'thermal/layout.json').read_text())

    def test_deck_and_guard(self):
        floor, rail = (self.plan[name] for name in ('floor', 'rail'))
        footprint = {(x, z) for x in range(8, 19) for z in range(6, 19)}
        self.assertEqual(len(floor), len(footprint))
        self.assertEqual({(x, z) for x, h, z, _ in floor if h == -7}, footprint)
        edge = {(x, -6, z) for x, z in footprint if x in (8, 18) or z in (6, 18)}
        guard = {tuple(row[:3]) for row in rail}
        steps = set(map(tuple, self.plan['stairsWest']))
        self.assertEqual(guard | steps, edge)
        self.assertFalse(guard & steps)
        self.assertEqual(len(rail), 41)
        self.assertEqual(self.plan['footing'], [7, -7, 16, 'E'])
        pieces = floor + rail + [self.plan['footing']]
        self.assertEqual(Counter(r[3] for r in pieces), dict(E=83, S=49, B=36, L=17))
        self.assertEqual(self.plan['structure']['placed'], len(pieces) + len(steps))

    def test_entrance(self):
        walk = json.loads((self.root / 'twin-lights/plan.json').read_text())
        original = {tuple(r[:3]): r[3] for r in walk['blocks']}
        self.assertEqual(self.plan['stairs']['facing'], 'west')
        self.assertEqual(self.plan['stairsWest'], [[8, -6, z] for z in range(11, 14)])
        self.assertEqual(self.plan['removeLast'], [[7, -5, z] for z in range(11, 14)])
        for z in range(11, 14):
            self.assertEqual(original[7, -5, z], 'R')
            self.assertEqual(original[7, -6, z], 'R')
        self.assertEqual(self.plan['inspection']['relayAbove'], [7, -3, 12])
        self.assertGreaterEqual(self.plan['inspection']['blockLightRange'][0], 8)

    def test_reserved_routes(self):
        stations = {tuple(s['at']) for s in self.plan['stations']}
        self.assertEqual(stations, {(x, -6, z) for x in range(9, 17) for z in (8, 16)})
        services = set()
        for lane in self.plan['services']:
            x, h, z = lane['fromXYZ']
            self.assertEqual(lane['toXYZ'], [16, h, z])
            self.assertLess(h, -7)
            services.update((i, h, z) for i in range(x, 17))
        self.assertEqual(len(services), 40)
        self.assertIn((12, -9, 6), services)
        self.assertNotIn((12, -8, 6), services)

    def test_north_row(self):
        from xml.etree import ElementTree
        image = ElementTree.parse(self.root / 'thermal/room.svg')
        symbols = {int(t.attrib['x']): (t.text, t.attrib['fill'])
                   for t in image.iter('{http://www.w3.org/2000/svg}text')
                   if t.attrib.get('y') == '300'}
        ids = [None, 1, 6, 7, 7, 8, 3, None]
        for i, label in enumerate(['IN', 'P', 'C', '1', '2', 'T', 'IS', 'OUT']):
            station = self.plan['stations'][i]
            self.assertEqual(station['at'], [9 + i, -6, 8])
            self.assertEqual(station['front'], 'south')
            if ids[i]:
                self.assertEqual(station['block'], f'thermalexpansion:machine@{ids[i]}')
            color = '#6de4dd' if station['installed'] else '#ffbd5a'
            self.assertEqual(symbols[130 + i * 44], (label, color))

    def test_coal_and_dark_metal(self):
        pulverizer, crucible, first, second, smelter, transposer = self.plan['recipes']
        self.assertEqual(crucible['inputs'], [pulverizer['result']])
        self.assertEqual(pulverizer['inputs'], ['minecraft:coal@0'])
        self.assertIn(first['secondary']['item'], smelter['inputs'])
        self.assertEqual(first['secondary']['chance'], .75)
        self.assertEqual(transposer['inputs'], [smelter['result'], 'refined_fuel 100 mB'])
        self.assertEqual(transposer['result'], 'contenttweaker:energized_dark_ingot')
        for src, n, dst, m in [(crucible, 6, first, 3), (first, 3, second, 2), (second, 2, transposer, 2)]:
            out, amount, unit = src['result'].split()
            feed, need, measure = dst['inputs'][-1].split()
            self.assertEqual((out, n * int(amount), unit), (feed, m * int(need), measure))

    def test_configured_machine_ports(self):
        expected = {10: (1, 3, 2), 11: (1, 0, 2), 12: (1, 3, 2), 13: (1, 3, 2),
                    14: (1, 2, 1), 15: (2, 1, 2)}
        for x, (west, north, east) in expected.items():
            row = self.plan['stations'][x - 9]
            self.assertTrue(row['installed'])
            self.assertTrue(row['autoOutput'])
            self.assertFalse(row['autoInput'])
            self.assertEqual(row['sides'], dict(down=0, up=0, north=north, south=0, west=west, east=east))
