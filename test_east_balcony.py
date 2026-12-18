import json
import unittest
from pathlib import Path


class EastBalcony(unittest.TestCase):
    def setUp(self):
        root = Path(__file__).parent / 'east-balcony'
        self.plan = json.loads((root / 'plan.json').read_text())
        self.seq = json.loads((root / 'sequence.json').read_text())
        self.g = {tuple(row[:3]): row[3] for row in self.plan['blocks']}

    def test_floor_and_opening(self):
        self.assertEqual(self.plan['anchor'], self.seq['anchor'])
        self.assertEqual(len(self.g), 31)
        walk = {(x, 4, z) for x in (30, 31) for z in range(-3, 4)}
        self.assertEqual(walk, set(map(tuple, self.seq['walk_after_install'])))
        for x, y, z in walk:
            self.assertEqual(self.g[x, y-1, z], 'B' if z == 0 else 'V')
            for h in range(3):
                self.assertNotIn((x, y+h, z), self.g)
        self.assertTrue(all(x >= 30 for x,y,z in self.g))

    def test_barrier(self):
        self.assertEqual(set(map(tuple, self.seq['keep_corners'])), {(30,4,z) for z in (-4,4)})
        for z in range(-4, 5):
            self.assertIn(self.g[32,4,z], ['B', 'V'])
        for z in (-4, 4):
            self.assertEqual(self.g[31,4,z], 'V')
        for z in (-3, 0, 3):
            self.assertEqual(self.g[32,6,z], 'R')
            self.assertEqual(self.g[32,5,z], 'B' if z == 0 else 'V')

    def test_recovery(self):
        a = set(map(tuple, self.seq['temporary']))
        b = set(map(tuple, self.seq['reclaim_after_guard_and_floor']))
        self.assertEqual(a, {(31,4,z) for z in range(-3,4)})
        self.assertEqual(b, {(30,4,z) for z in range(-3,4)})
        self.assertFalse((a|b) & set(self.g))
        self.assertEqual(a|b, set(map(tuple,self.seq['walk_after_install'])))

    def test_finished_light_and_access(self):
        report = json.loads((Path(__file__).parent / 'east-balcony' / 'lighting.json').read_text())
        self.assertEqual(self.plan['revision'], 2)
        self.assertEqual(report['anchor'], self.plan['anchor'])
        self.assertEqual(len(report['upper']), 14)
        self.assertEqual({tuple(r[:3]) for r in report['upper']}, set(map(tuple, self.seq['walk_after_install'])))
        self.assertEqual(len(report['lower']), 7)
        self.assertEqual({tuple(r[:3]) for r in report['lower']}, {(29, -2, z) for z in range(-3, 4)})
        for x, y, z, light in report['upper']:
            self.assertTrue(8 <= light <= 15)
        for x, y, z, before, after in report['lower']:
            self.assertTrue(8 <= before <= 15)
            self.assertTrue(8 <= after <= 15)
