"""Match both Java structures against the workshop plans and walk surveys."""
import json
from collections import Counter
from pathlib import Path
import unittest

from test_tower_windows import structure

ROOT = Path(__file__).resolve().parent


def read(name):
    return json.loads((ROOT / name).read_text())


class Workshop(unittest.TestCase):
    def model(self, name):
        plan = read(name + '/plan.json')
        row, = [r for r in read('index.json')['projects'] if r['id'] == name]
        self.assertEqual(row['revision'], plan['revision'])
        data = structure(ROOT / row['structure'])
        lo, hi = plan['bounds']
        self.assertEqual(data['size'], [b - a + 1 for a, b in zip(lo, hi)])
        grid = {tuple(p[:3]): p[3] for p in plan['blocks']}
        self.assertEqual(row['blocks'], len(grid))
        self.assertEqual(len(plan['blocks']), len(grid))
        pending = grid.copy()
        for block in data['blocks']:
            point = tuple(i + j for i, j in zip(lo, block['pos']))
            material = plan['palette'][pending.pop(point)]
            self.assertEqual(data['palette'][block['state']],
                             {'Name': material['id'], 'Properties': material['properties']})
        self.assertFalse(pending)
        return grid

    def test_lantern(self):
        g = self.model('crossing-lantern')
        self.assertEqual(len(g), 174)
        self.assertEqual(sum(y == 5 for x, y, z in g), 69)
        self.assertEqual(sum(y == 6 for x, y, z in g), 81)
        self.assertEqual(g[2, 5, 32], 'L')
        self.assertEqual(g[2, 6, 32], 'I')
        for x in range(-4, 5):
            for z in range(-4, 5):
                i, j = sorted([abs(x), abs(z)])
                expected = ('L' if i == 3 else 'B' if i == 2 else 'I') if j == 3 else None
                self.assertEqual(g.get((2 + x, 4, 32 + z)), expected)
        walk = read('crossing-lantern/walk.json')
        self.assertEqual(walk['before'], walk['after'])
        self.assertEqual(walk['freeHeights'], [1, 2, 3])
        self.assertEqual({(x, z) for x, z, l in walk['after']},
                         {(x, z) for x in range(-1, 6) for z in range(29, 36)})
        self.assertTrue(all(10 <= l <= 14 for x, z, l in walk['after']))

    def test_canopy(self):
        g = self.model('works-canopy')
        self.assertEqual(Counter(g.values()), {'B': 8, 'S': 17, 'E': 8})
        self.assertEqual(''.join(g[x, 5, 23] for x in range(-6, 5)), 'SBBBBSBBBBS')
        lanes = read('works-canopy/clearance.json')['aisle']
        self.assertEqual(len(lanes), 44)
        self.assertTrue(all(h == 4 and l >= 8 for x, z, h, l in lanes if z in (22, 23)))
        cases = read('works-canopy/station.json')['drawers']
        self.assertEqual([d['offset'] for d in cases], [[0, 1, 26], [3, 1, 26]])
        self.assertEqual(len({s for d in cases for s in d['slots']}), 8)
        self.assertTrue(all(d['refill'] == 32 and d['lockEmpty'] and d['lockPopulated'] for d in cases))
