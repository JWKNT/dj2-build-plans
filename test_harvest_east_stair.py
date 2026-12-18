"""Verify the rise, the clear aisle beneath the glass and the turn."""
from collections import Counter
import gzip
import json
from pathlib import Path
import unittest


class EastStair(unittest.TestCase):
    def test_turn(self):
        root = Path(__file__).parent / 'harvest-east-stair'
        plan = json.loads((root / 'plan.json').read_text())
        states = plan['palette']
        self.assertEqual(plan['status'], 'Built')
        expected = {(0, 0, 0): 'F', (1, 1, 0): 'S', (1, 2, 0): 'G'}
        for i in range(1, 7):
            expected[0, i, -i] = 'N'
            if i > 1:
                expected[0, i - 1, -i] = 'L' if i == 5 else 'S'
            for x in (-1, 1):
                for y in (i + 1, i + 2):
                    expected[x, y, -i] = 'G'
        self.assertEqual(len(plan['blocks']), 38)
        cells = {(x, y, z): c for x, y, z, c, phase in plan['blocks']}
        self.assertEqual(cells, expected)
        self.assertEqual(Counter(cells.values()), dict(F=1, N=6, S=5, G=25, L=1))
        self.assertEqual([r[:4] for r in plan['changes']], [[0, 0, 0, 'T']])
        self.assertEqual(states['G']['meta'], 4)
        for c, face in zip('FN', ('east', 'north')):
            self.assertEqual(states[c]['properties'], dict(facing=face, type='black_granite',
                                                           half='bottom', shape='straight'))
        self.assertFalse(any(x == -1 and y < 2 for x, y, z in cells))
        raw = gzip.decompress((root / 'structure.nbt').read_bytes())
        for c in set(cells.values()):
            self.assertIn(states[c]['id'].encode(), raw)
