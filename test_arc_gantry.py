"""Match both road beams to the live headers and keep the cable and access clear."""
from collections import Counter
import hashlib
import json
import unittest

from test_arc_access import base, load
from test_tower_windows import structure


class ArcGantry(unittest.TestCase):
    def setUp(self):
        self.g = load('gantry')
        self.grid = {(e, h, s): c for e, h, s, c, _ in self.g['blocks']}

    def test_structure(self):
        f = base / 'gantry.nbt'
        self.assertEqual(hashlib.sha256(f.read_bytes()).hexdigest(), self.g['sha256'])
        nbt = structure(f)
        self.assertEqual(nbt['size'], [5, 3, 11])
        self.assertEqual(len(self.grid), 38)
        self.assertEqual(len(nbt['blocks']), 38)
        self.assertEqual(Counter(self.grid.values()), self.g['counts'])
        self.assertEqual(len(self.g['blocks']), 38)
        for b, row in zip(nbt['blocks'], self.g['blocks']):
            self.assertEqual([v + d for v, d in zip(b['pos'], self.g['bounds'][0])], row[:3])
            name, meta = self.g['palette'][row[3]].split('@')
            self.assertEqual(nbt['palette'][b['state']],
                             {'Name': name, 'Properties': {'variation': meta}})

    def test_crossing(self):
        shell = {tuple(b[:3]) for b in load('plan')['blocks']}
        reserved = shell | {tuple(b[:3]) for b in load('arc-access')['blocks']}
        reserved.update(map(tuple, load('arc-access')['clear']))
        self.assertFalse(self.grid.keys() & reserved)
        for e in (49, 53):
            self.assertTrue(all((e, 8, s) in shell for s in [-6, 6]))
            self.assertTrue(all((e, 8, s) in self.grid for s in range(-5, 6)))
        for (e, h, s), c in self.grid.items():
            self.assertIn(e, (49, 53))
            self.assertEqual(self.grid[102-e, h, -s], c)
            self.assertTrue(h >= 8 or abs(s) >= 4)
            for low, high in load('equipment')['volumes'].values():
                self.assertFalse(all(a <= v <= b for a, v, b in zip(low, (e, h, s), high)))
        if self.g['status'] == 'Built':
            self.assertEqual([v['east'] for v in self.g['verification']], [49, 53])
            for v in self.g['verification']:
                self.assertGreater(v['sampled_gap'], 1)
                self.assertEqual(len(v['top_light']), 11)
                self.assertGreaterEqual(min(v['top_light']), 8)

    def test_furnace_sign(self):
        plan = load('arc-sign')
        nbt = structure(base / 'arc-sign.nbt')
        self.assertEqual(nbt['size'], [1, 1, 1])
        self.assertEqual(nbt['palette'], [{'Name': 'minecraft:wall_sign', 'Properties': {'facing': 'south'}}])
        self.assertEqual(len(nbt['blocks']), 1)
        sign = nbt['blocks'][0]['nbt']
        self.assertEqual(sign['id'], 'minecraft:sign')
        self.assertEqual(plan['lines'][0], 'ARC FURNACE')
        self.assertEqual([json.loads(sign[f'Text{i}'])['text'] for i in range(1, 5)], plan['lines'])
        e, h, s = plan['support']
        self.assertIn([e, h, s, 'E', 'piers'], load('plan')['blocks'])
        self.assertEqual(plan['blocks'], [[e, h, s+1, 'A', 'sign']])
        self.assertEqual(plan['bounds'], [[e, h, s+1]] * 2)
