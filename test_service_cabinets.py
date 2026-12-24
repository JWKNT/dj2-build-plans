"""Verify the rear cabinets, their alignment with powered equipment and the approach."""
from collections import Counter
import hashlib
import unittest
from xml.etree import ElementTree

from test_service_hatch import SITE, read
from test_tower_windows import structure


class ServiceCabinets(unittest.TestCase):
    def setUp(self):
        self.plan = read('service-cabinets.json')
        self.blocks = {tuple(row[:3]): row[3] for row in self.plan['blocks']}

    def test_placement(self):
        base = read('plan.json')
        self.assertEqual(self.plan['anchor'], base['anchor'])
        self.assertEqual(self.plan['axes'], base['axes'])
        self.assertEqual(len(self.blocks), 32)
        self.assertEqual(Counter(self.blocks.values()), dict(S=8, B=5, E=3, G=4, H=12))
        for filename in ('plan', 'counter-canopy', 'riser', 'service-bridge', 'service-canopy'):
            taken = {tuple(row[:3]) for row in read(filename + '.json')['blocks']}
            self.assertFalse(taken & self.blocks.keys(), filename)
        for e in range(64, 81, 4):
            self.assertEqual(self.blocks[e, 2, -7], 'B')
            if 64 < e < 80:
                self.assertEqual(self.blocks[e, 1, -7], 'E')
        self.assertGreater(self.plan['minimum_sampled_gap'], 1)

    def test_reach(self):
        cases = self.plan['checks']
        self.assertEqual(len(cases), 4)
        for station, check in zip(read('equipment.json')['stations'], cases):
            e, h, s = station['machine']
            self.assertEqual(check['east'], e)
            self.assertEqual(check['extract_access'], [max(66, e-1), 1, -10])
            self.assertEqual(check['extract'], 'ignore redstone')
            self.assertTrue(check['auto_eject'])
            self.assertEqual((check['front'], check['north'], check['east_port']), ('south', 'Input', 'Output'))
            self.assertEqual(station['conduits'], [[e-1, 1, -7], [e, 1, -7]])
            taken = [station[k] for k in ('machine','intake','output','label')] + station['conduits']
            self.assertTrue(set(map(tuple,taken)).isdisjoint(self.blocks))
            for x in (e-1, e, e+1):
                self.assertEqual(self.blocks[x, 1, -8], 'H')
                self.assertEqual(self.blocks[x, 2, -7], 'G' if x == e else 'S')
        clear = {(x, 1, s) for x in range(65, 80) for s in (-10, -9)} - {(65, 1, -9)}
        self.assertEqual({(x, y, s) for x, y, s, n in self.plan['light'] if n >= 8}, clear)
        self.assertTrue(all((x, h, s) not in self.blocks for x, _, s in clear for h in (1, 2, 3)))

    def test_items_and_nbt(self):
        p = self.plan
        h = p['palette']['H']
        self.assertEqual(h['properties'], dict(facing='north', half='bottom', open='true'))
        self.assertEqual(h['meta'], 4)
        self.assertEqual(h['item'], 'twilightforest:twilight_oak_trapdoor@0')
        self.assertEqual(Counter(p['palette'][k]['item'] for k in self.blocks.values()), p['inventory'])
        f = SITE / 'service-cabinets.nbt'
        self.assertEqual(hashlib.sha256(f.read_bytes()).hexdigest(), p['sha256'])
        doc = structure(f)
        self.assertEqual(doc['size'], [17, 2, 2])
        self.assertEqual(len(doc['blocks']), 32)
        self.assertEqual(len(p['blocks']), 32)
        for row, block in zip(p['blocks'], doc['blocks']):
            self.assertEqual([x+y for x, y in zip(p['bounds'][0], block['pos'])], row[:3])
            spec = p['palette'][row[3]]
            self.assertEqual(doc['palette'][block['state']], {'Name': spec['id'], 'Properties': spec['properties']})
        ElementTree.parse(SITE / 'service-cabinets.svg')
