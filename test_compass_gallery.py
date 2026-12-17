from collections import Counter
import json
from pathlib import Path
import unittest


class CompassGallery(unittest.TestCase):
    def test_fit(self):
        root = Path(__file__).parent
        plan, proof = [json.loads((root / 'compass-gallery' / f'{p}.json').read_text())
                       for p in ['plan', 'inspection']]
        for k in ['axes', 'anchor', 'revision']:
            self.assertEqual(plan[k], proof[k])
        self.assertEqual(sorted(proof['positions']), sorted(r[:4] for r in plan['blocks']))
        grid = {(x, y, z): c for x, y, z, c in proof['positions']}
        self.assertEqual(len(grid), len(proof['positions']))
        self.assertEqual(Counter(grid.values()), dict(C=4, M=4, E=16, S=16, L=8))
        services = json.loads((root / 'me-hub/services.json').read_text())
        self.assertTrue(set(grid).isdisjoint(tuple(r[:3]) for r in services['cells']))
        for (x, y, z), c in grid.items():
            self.assertEqual(max(abs(x), abs(z)), 6)
            self.assertIn(min(abs(x), abs(z)), [2, 3])
            self.assertEqual(grid[-x, y, z], c)
            self.assertEqual(grid[x, y, -z], c)
            self.assertEqual(grid[z, y, x], {'M': 'C', 'C': 'M'}.get(c, c))
            if c in ['C', 'M']:
                self.assertEqual(grid[x, y+1, z], 'L')
                self.assertEqual(grid[x, y-1, z], 'S')
                self.assertEqual(c, 'C' if abs(x) == 6 else 'M')
        self.assertEqual(proof['unchangedCenterPositions'], 48)
        self.assertEqual(len(proof['walkway']), 33)
        self.assertTrue(all(8 <= l <= 15 for x, y, z, l in proof['walkway']))
