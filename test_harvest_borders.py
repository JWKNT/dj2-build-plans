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

    def test_installed_border(self):
        root = Path(__file__).parent
        plan, proof = (json.loads((root / 'harvest-borders' / f'{name}.json').read_text())
                       for name in ('plan', 'inspection'))
        self.assertEqual(plan['revision'], proof['revision'])
        self.assertEqual(plan['anchor'], proof['anchor'])
        self.assertEqual(sorted(r[:4] for r in plan['blocks']),
                         sorted(r[:4] for r in proof['positions']))
        self.assertEqual(proof['walked'], len(plan['blocks']))
        self.assertTrue(all(8 <= r[4] <= 15 for r in proof['positions']))
        self.assertTrue(40 < proof['cartReturnSeconds'] < 85)
        self.assertGreater(proof['cartTrackPositionsSampled'], 160)
        loop = json.loads((root / 'harvest-track/loop.json').read_text())
        rails = {(x-9, z-24): f'{k}@{meta}' for x, z, k, meta, *_ in loop['cells']}
        for x, y, z, finish, light, rail in proof['positions']:
            self.assertEqual(rail, rails[x, z])
