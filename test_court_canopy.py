"""Match the entrance and lighting samples to the garden path."""
from collections import Counter
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parent


class Canopy(unittest.TestCase):
    def setUp(self):
        d = ROOT / 'court-canopy'
        self.plan = json.loads((d / 'plan.json').read_text())
        self.path = json.loads((d / 'path.json').read_text())
        self.cells = {tuple(p[:3]): p[3] for p in self.plan['blocks']}

    def test_skylight(self):
        cells = self.cells
        self.assertEqual(Counter(cells.values()), dict(E=4, S=8, G=3, L=2, R=10, A=10))
        for x in (-8, -4):
            self.assertEqual(''.join(cells[x,h,-21] for h in range(5,9)), 'ESEL')
        for x in (-7, -6, -5):
            self.assertEqual(''.join(cells[x,7,z] for z in range(-22,-19)), 'SGS')
        for (x,h,z), c in cells.items():
            self.assertEqual(cells[-12-x,h,z], c)

    def test_garden_approach(self):
        garden = json.loads((ROOT / 'north-court' / 'path.json').read_text())
        for path in (garden, self.path):
            self.assertEqual(path['anchor'], self.plan['anchor'])
        path = {tuple(q[:3]): q[3] for q in self.path['route']}
        self.assertEqual(set(path), {(x,4,z) for x in (-7,-6,-5) for z in range(-26,-18)})
        self.assertGreaterEqual(min(path.values()), 8)
        self.assertFalse(set(self.cells) & {(x,h,z) for x,_,z in path for h in (4,5,6)})
        self.assertEqual(set(path) & {tuple(q[:3]) for q in garden['route']}, {(x,4,-19) for x in (-7,-6,-5)})
        floor = [''.join(self.cells.get((x,3,z),'.') for x in (-7,-6,-5)) for z in range(-26,-18)]
        self.assertEqual(floor, ['R.R','AAA','R.R','AAA','R.R','RAR','R.R','AAA'])
