import json
import unittest
from collections import Counter
from pathlib import Path


class NorthBeach(unittest.TestCase):
    def setUp(self):
        root = Path(__file__).parent / 'harbour-of-doors'
        plan = json.loads((root / 'north-beach/plan.json').read_text())
        parent = json.loads((root / 'plan.json').read_text())
        self.assertEqual(plan['anchor'], parent['anchor'])
        self.g = {(x, y, z): code for x, y, z, code, _ in plan['blocks']}
        self.assertEqual(len(plan['blocks']), len(self.g))
        self.assertEqual(Counter(self.g.values()), dict(R=18, D=3, C=10, T=2, S=13))
        self.assertTrue(self.g.keys().isdisjoint(tuple(b[:3]) for b in parent['blocks']))

    def test_support_and_gate(self):
        for (x, y, z), c in self.g.items():
            self.assertLessEqual(x, 0)
            self.assertLessEqual(z, -6)
            below = x, y - 1, z
            if c == 'T':
                self.assertEqual(self.g[below], 'C')
            if c == 'S' and below != (-1, -1, -7):
                self.assertIn(self.g[below], ('R', 'D'))
        self.assertEqual(self.g[-1, 0, -7], 'S')
        self.assertNotIn((-1, -1, -7), self.g)
        for z in range(-10, -5):
            self.assertEqual(self.g[0, 0, z], 'C')

    def test_both_levels_connected(self):
        walk = {(x, z): y for (x, y, z), c in self.g.items()
                if (x, y + 1, z) not in self.g and c != 'T'}
        self.assertEqual(len(walk), 22)
        self.assertEqual(set(walk.values()), {0, -1})
        reached = {(-1, -6)}
        for _ in range(len(walk)):
            reached |= {(a, b) for x, z in reached
                        for a, b in [(x+1,z), (x-1,z), (x,z+1), (x,z-1)]
                        if (a, b) in walk and abs(walk[x,z] - walk[a,b]) <= 1}
        self.assertEqual(reached, set(walk))
