from pathlib import Path
from collections import Counter
import json
import unittest


class HarvestBorders(unittest.TestCase):
    def test_border(self):
        def load(key):
            return json.loads((Path(__file__).parent / key / 'plan.json').read_text())
        plan = load('harvest-borders')
        beds = load('harvest-basins')
        windows = load('harvest-overlook')
        grid = {tuple(r[:3]): r[3] for r in plan['blocks']}
        self.assertEqual(len(grid), len(plan['blocks']))
        self.assertEqual(Counter(grid.values()), dict(A=14, B=13, M=10, L=5))
        for neighbor in (windows, beds):
            self.assertEqual(neighbor['anchor'], plan['anchor'])
            self.assertTrue(set(grid).isdisjoint(tuple(r[:3]) for r in neighbor['blocks']))
        bays = {(x, 0, z) for x in [*range(-9, -3), *range(1, 7)] for z in range(-1, 7)}
        openings = {(-9, 0, 5), (-9, 0, 6), (-8, 0, 5), (-8, 0, 6), (6, 0, 0), (6, 0, 1)}
        soil = {tuple(r[:3]) for r in beds['blocks'] if r[1] == 0}
        self.assertEqual(set(grid), bays - soil - openings)
        original = load('amber-gateway')['palette']['A']
        self.assertEqual(original['id'], 'minecraft:stained_glass')
        for k in ('id', 'meta', 'properties'):
            self.assertEqual(plan['palette']['A'][k], original[k])
