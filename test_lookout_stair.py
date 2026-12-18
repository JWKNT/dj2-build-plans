"""Check both lanes and the guard around the two turns."""
from collections import Counter
import json
from pathlib import Path
import unittest
from xml.etree import ElementTree

folder = Path(__file__).parent / 'lookout-stair'


class LookoutStair(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((folder / 'plan.json').read_text())
        self.grid = {(x, y, z): c for x, y, z, c, _ in self.plan['blocks']}
        self.walk = {(x, z): y for x, y, z, c, phase in self.plan['blocks']
                     if phase in ('floor', 'step')}

    def test_supplies(self):
        self.assertEqual(len(self.grid), len(self.plan['blocks']))
        self.assertEqual(Counter(self.grid.values()),
                         dict(B=41, S=35, V=31, L=6, D=6, E=6, N=2))
        self.assertEqual(Counter(row[3] for row in self.plan['changes']),
                         dict(V=3, K=2, R=1))
        self.assertEqual(self.plan['palette']['R']['id'], 'minecraft:torch')
        for y in range(10):
            ElementTree.parse(folder / f'layer-{y}.svg')

    def test_slopes(self):
        self.assertEqual(len(self.walk), 30)
        for (x, z), y in self.walk.items():
            for dy in (1, 2, 3):
                self.assertNotIn((x, y + dy, z), self.grid)
            c = self.grid[x, y, z]
            if c in 'DEN':
                self.assertEqual(self.grid[x, y-1, z], 'B')
                facing = self.plan['palette'][c]['properties']['facing']
                dx, dz = dict(south=(0,1), north=(0,-1), east=(1,0))[facing]
                self.assertEqual(self.walk[x-dx, z-dz], y-1)
                self.assertIn(self.walk[x+dx, z+dz], (y, y+1))

    def test_guard(self):
        gaps = set()
        for (x, z), y in self.walk.items():
            for dx, dz in ((1,0), (-1,0), (0,1), (0,-1)):
                a, b = x + dx, z + dz
                if (a, b) in self.walk:
                    continue
                if (a, y+1, b) not in self.grid:
                    gaps.add((a, y+1, b))
                    continue
                self.assertIn(self.grid[a, y+1, b], 'SL')
                self.assertIn(self.grid[a, y+2, b], 'VSL')
        expected = {tuple(row[:3]) for row in self.plan['changes'] if row[3] in 'VK'}
        self.assertEqual(gaps, expected)

    def test_finished_gallery(self):
        gallery = folder.parent / 'middle-gallery'
        assembly = json.loads((gallery / 'plan.json').read_text())
        reserve = json.loads((gallery / 'reservations.json').read_text())
        protected = {tuple(row[:3]) for row in reserve['cells']}
        built = {(x, y, z): c for x, y, z, c, phase in assembly['blocks']}
        self.assertFalse(built.keys() & protected)
        for point, c in self.grid.items():
            a = self.plan['palette'][c]
            b = assembly['palette'][built[point]]
            for field in ('id', 'meta', 'properties'):
                self.assertEqual(a[field], b[field])
        for (x, z), y in self.walk.items():
            for dy in (1, 2, 3):
                self.assertIn((x, y+dy, z), protected)
        for row in self.plan['changes']:
            if row[3] in 'VK':
                self.assertIn(tuple(row[:3]), protected)
        survey = json.loads((folder / 'light.json').read_text())
        self.assertEqual({(x, y+1, z) for (x, z), y in self.walk.items()},
                         {tuple(q[:3]) for q in survey['cells']})
        self.assertGreaterEqual(min(q[3] for q in survey['cells']), 8)
