import json
from collections import Counter
from pathlib import Path
import unittest


class Infinity(unittest.TestCase):
    plan = json.loads((Path(__file__).parent / 'hub-service-walk' / 'thermal' /
                       'infinity.json').read_text())
    blocks = {tuple(row[:3]): row[3:] for row in plan['blocks']}
    floor = set(map(tuple, plan['floor']))
    clear = set(map(tuple, plan['air']))

    def test_layout(self):
        self.assertEqual(len(self.blocks), len(self.plan['blocks']))
        self.assertTrue(self.clear.isdisjoint(self.floor | self.blocks.keys()))
        for x, y, z in self.blocks:
            base = x, y - 1, z
            if self.blocks[x, y, z][0] == 'minecraft:dispenser@0':
                self.assertIn(base, self.clear)
            else:
                self.assertIn(base, self.floor | self.blocks.keys())
        self.assertEqual(self.plan['axes'], ['east', 'up', 'south'])

    def test_chambers(self):
        self.assertEqual(len(self.plan['load']), 2)
        for z in [0, 1]:
            self.assertIn((0, 0, z), self.floor)
            self.assertIn((0, 1, z), self.clear)
            self.assertIn('facing=down', self.blocks[0, 2, z][1])
            self.assertEqual(self.plan['load'][z], dict(at=[0, 2, z], slot=4,
                             item='minecraft:flint_and_steel', count=1))
            self.assertEqual(self.blocks[0, 3, z][0], 'minecraft:redstone_wire@0')
        self.assertEqual(self.blocks[-1, 1, 0][0], 'openblocks:vacuum_hopper@0')
        for y in [2, 3, 4]:
            self.assertIn((-1, y, 0), self.clear)
        for p in ('service', 'dialAccess'):
            x, y, z = self.plan[p]
            self.assertIn((x, y, z), self.clear)
            self.assertIn((x, y+1, z), self.clear)

    def test_stop(self):
        self.assertEqual(self.plan['timer'], dict(at=[1, 3, 0], side=0, rotation=3,
                                                  shape=0, intervalTicks=720))
        self.assertIn('powered=true', self.blocks[tuple(self.plan['stop']['at'])][1])
        self.assertTrue(self.plan['stop']['powered'])
        self.assertEqual(self.plan['stop']['at'], [1, 3, -1])
        self.assertIn('east=side', self.blocks[0, 3, 0][1])
        self.assertIn('south=side', self.blocks[0, 3, 0][1])
        self.assertIn('north=side', self.blocks[0, 3, 1][1])

    def test_materials(self):
        parts = {'minecraft:lever@14': 'minecraft:lever@0',
                 'minecraft:redstone_wire@0': 'minecraft:redstone@0',
                 'forgemultipartcbe:multipart_block@0': 'projectred-integration:gate@17'}
        self.assertEqual(Counter(parts.get(k, k) for k, _ in self.blocks.values()),
                         self.plan['materials'])
