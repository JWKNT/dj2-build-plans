"""Keep the two windows aligned and the gallery openings accessible."""
from collections import Counter
from pathlib import Path
import json
import unittest

ROOT = Path(__file__).parent


class HarvestOverlook(unittest.TestCase):
    def test_crossing(self):
        plan = json.loads((ROOT / 'harvest-overlook/plan.json').read_text())
        cells = {(x, y, z): c for x, y, z, c, _ in plan['blocks']}
        self.assertEqual(len(cells), len(plan['blocks']))
        self.assertEqual(Counter(cells.values()), dict(G=16, B=12, M=12, L=8))
        for (x, y, z), c in cells.items():
            self.assertEqual(y, 0)
            self.assertIn(z, range(-5, -1))
            self.assertTrue(1 <= x <= 6 or -9 <= x <= -4)
            self.assertEqual(cells[-3-x, y, z], c)
            self.assertEqual(cells[x, y, -7-z], c)

    def test_rails(self):
        folder = ROOT / 'middle-gallery'
        rails, plan, reserve = (json.loads((folder / f'{key}.json').read_text())
                                for key in ('sills', 'plan', 'reservations'))
        self.assertEqual(rails['anchor'], plan['anchor'])
        cells = {(x, y, z): c for x, y, z, c, _ in rails['blocks']}
        expected = {(-20, 1, z): 'G' for z in [-15, -14, -12, -11, -9, -8]}
        expected.update({(2, 1, z): 'G' for z in range(5, 25)})
        expected[2, 1, 4] = 'M'
        self.assertEqual(cells, expected)
        self.assertEqual(len(rails['blocks']), len(expected))
        for row in plan['blocks'] + reserve['cells']:
            self.assertNotIn(tuple(row[:3]), cells)
