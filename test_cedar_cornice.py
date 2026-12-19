import json
import unittest
from collections import Counter
from pathlib import Path


class CedarCornice(unittest.TestCase):
    def test_arch_clearance(self):
        root = Path(__file__).parent / 'harbour-of-doors/nether-landing'
        landing = json.loads((root / 'plan.json').read_text())
        plan = json.loads((root / 'cedar-cornice/plan.json').read_text())
        self.assertEqual(plan['anchor'], landing['anchor'])
        cells = {(x, y, z): c for x, y, z, c, _ in plan['blocks']}
        self.assertEqual(len(cells), len(plan['blocks']))
        self.assertEqual(Counter(cells.values()), dict(R=33, H=12))
        self.assertTrue(cells.keys().isdisjoint(
            (x, y, z) for x, y, z, *_ in landing['blocks']))
        for x, y, z in cells:
            self.assertLess(x, 8)
            self.assertGreaterEqual(y, 6)
            if abs(z) <= 2:
                self.assertGreaterEqual(y, 8)
        for z, h in ((-4, 6), (0, 8), (4, 6)):
            self.assertFalse(any((x, h, z) in cells for x in range(5, 8)))
        self.assertEqual(cells[7, 9, 0], 'R')
        self.assertEqual(cells[5, 6, -5], 'H')
        self.assertEqual(cells[6, 7, 6], 'H')
