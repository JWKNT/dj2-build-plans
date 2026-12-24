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
        parts = {'enderio:block_conduit_bundle@0': 'enderio:item_item_conduit@0',
                 'minecraft:lever@14': 'minecraft:lever@0',
                 'minecraft:redstone_wire@0': 'minecraft:redstone@0',
                 'forgemultipartcbe:multipart_block@0': 'projectred-integration:gate@17'}
        self.assertEqual(Counter(parts.get(k, k) for k, _ in self.blocks.values()),
                         self.plan['materials'])

    def test_grain_return(self):
        r = self.plan['itemReturn']
        self.assertEqual((r['side'], r['xpSides']), ('south', []))
        path = [(-1, 1, 0)] + list(map(tuple, r['conduits'])) + [tuple(r['destination'])]
        self.assertEqual(len(set(path)), 8)
        for start, end in zip(path, path[1:]):
            self.assertEqual(sum(abs(x - y) for x, y in zip(start, end)), 1)
        for q in path[1:-1]:
            self.assertEqual(self.blocks[q][0], 'enderio:block_conduit_bundle@0')
        self.assertEqual(r['sourcePort'], dict(face='north',mode='INPUT',redstone='IGNORE'))
        self.assertEqual(r['destinationPort'], dict(face='south',mode='OUTPUT',redstone='NEVER'))
        self.assertEqual(r['otherPorts'], [])
        self.assertEqual(r['drawerTrial'][1]-r['drawerTrial'][0], r['observedIncrease'])
        for q in r['floor']:
            self.assertEqual(self.blocks[tuple(q)][0], 'undergroundbiomes:igneous_stone@1')
        self.assertGreaterEqual(min(r['serviceLight']), 8)
        self.assertGreater(r['observedIncrease'], 0)
        self.assertEqual(r['hubDestination'], [p + shift for p, shift in
                                              zip(r['destination'], (85, -124, 9))])
        hall = Path(__file__).parent / 'east-machine-gallery'
        wall = json.loads((hall / 'ninefold-equipment.json').read_text())['settings']['drawer_bank']
        assigned = next(row[-1] for row in wall['templates'] if row[:3] == r['hubDestination'])
        self.assertEqual(assigned[r['drawerSlot']], r['template'])
