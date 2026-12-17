from collections import Counter
import json
from pathlib import Path
import unittest


class HarvestBasins(unittest.TestCase):
    def test_beds(self):
        def plan(name):
            return json.loads((Path(__file__).parent / name / 'plan.json').read_text())

        beds = plan('harvest-basins')
        deck = plan('harvest-overlook')
        self.assertEqual(beds['anchor'], deck['anchor'])
        grid = {(x, y, z): c for x, y, z, c, phase in beds['blocks']}
        self.assertEqual(len(grid), len(beds['blocks']))
        self.assertEqual(Counter(grid.values()), dict(D=38, B=10, L=2, M=6, W=2))
        self.assertTrue(set(grid).isdisjoint(tuple(r[:3]) for r in deck['blocks']))
        for (x, y, z), c in grid.items():
            self.assertEqual(c, grid[-3-x, y, z])
            self.assertIn(z, range(-1, 5))
            self.assertTrue(2 <= x <= 5 or -8 <= x <= -5)
            if c == 'W':
                self.assertEqual(y, 1)
                self.assertEqual(grid[x, 0, z], 'B')
                rim = [grid[x+i, y, z+j] for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))]
                self.assertEqual(Counter(rim), dict(L=1, M=3))
            if c == 'D':
                self.assertEqual(y, 0)
                self.assertNotIn((x, y+1, z), grid)
                self.assertTrue(any(v == 'W' and max(abs(x-a), abs(z-b)) <= 4
                                    for (a, _, b), v in grid.items()))

    def test_materials(self):
        import gzip
        folder = Path(__file__).parent / 'harvest-basins'
        plan = json.loads((folder / 'plan.json').read_text())
        ids = {'D': ('minecraft:dirt', 0), 'W': ('minecraft:water', 0),
               'M': ('chisel:hardenedclay1', 0), 'B': ('chisel:tyrian', 11),
               'L': ('chisel:glowstone1', 15)}
        self.assertEqual({c: (p['id'], p['meta']) for c, p in plan['palette'].items()}, ids)
        raw = gzip.decompress((folder / 'structure.nbt').read_bytes())
        for block, _ in ids.values():
            self.assertIn(block.encode(), raw)
        self.assertNotIn(b'storagedrawers:', raw)
        self.assertNotIn(b'chisel:cobblestone2', raw)

    def test_planting(self):
        folder = Path(__file__).parent / 'harvest-basins'
        plan, proof = [json.loads((folder / f'{name}.json').read_text())
                       for name in ('plan', 'inspection')]
        self.assertEqual(plan['revision'], proof['revision'])
        self.assertEqual(plan['anchor'], proof['anchor'])
        self.assertEqual(len(proof['positions']), 58)
        self.assertEqual(len(proof['rails']), 128)
        hydrated = {(x, z) for x, y, z, k in proof['positions'] if k == 'minecraft:farmland@7'}
        self.assertEqual(len(hydrated), 38)
        self.assertEqual(hydrated, {(x, z) for x, z, crop, light in proof['crops']})
        for x, z, crop, light in proof['crops']:
            self.assertEqual(crop, 'minecraft:wheat' if x < -3 else 'mysticalworld:aubergine_crop')
            self.assertGreaterEqual(light, 9)
