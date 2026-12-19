"""Check both directions of travel at the lower landing."""
from collections import Counter
import json
from pathlib import Path
import unittest


class LanternWall(unittest.TestCase):
    def setUp(self):
        root = Path(__file__).parent / 'harvest-switchback'
        stairs = json.loads((root / 'plan.json').read_text())
        self.plan = json.loads((root / 'lantern-wall/plan.json').read_text())
        self.assertEqual(stairs['anchor'], self.plan['anchor'])
        self.grid = {(x, y, z): c for x, y, z, c, _ in self.plan['blocks']}
        self.assertEqual(len(self.grid), len(self.plan['blocks']))
        self.assertFalse(self.grid.keys() & {tuple(b[:3]) for b in stairs['blocks']})

    def test_wall(self):
        rows = ['SSBBBBBSS', 'BBSBBBSBB', 'BBBSBSBBB', 'BSBBSBBSB', 'GSGSBSGSG', 'BABBSBBAB']
        for depth, row in enumerate(rows, 1):
            for south, tile in enumerate(row, -9):
                self.assertEqual(self.grid[3, -depth, south], tile)
        self.assertEqual(self.grid[1, -6, -12], 'A')
        self.assertEqual(self.plan['palette']['G']['meta'], 9)

    def test_clear_passage(self):
        for x in (1, 2):
            for z in range(-11, 1):
                for y in range(-6, -3):
                    self.assertNotIn((x, y, z), self.grid)
        changes = {tuple(b[:3]): b[3] for b in self.plan['changes']}
        self.assertEqual(len(changes), len(self.plan['changes']))
        self.assertEqual(Counter(changes.values()), dict(Q=9, I=7, P=5))
        self.assertEqual({q for q, c in changes.items() if c == 'P'},
                         {q for q, c in self.grid.items() if c == 'A'})

    def test_arch(self):
        self.assertEqual(len(self.grid), 73)
        expected = ['.SBBBS.', '.BSSSB.', '.S...S.', 'BB...BB', '.A...A.']
        for depth, row in enumerate(expected, 1):
            for south, tile in enumerate(row, -8):
                self.assertEqual(self.grid.get((0, -depth, south), '.'), tile)
        for south in (-6, -5, -4):
            for y in range(-6, -2):
                self.assertNotIn((0, y, south), self.grid)
        self.assertEqual(Counter(self.grid.values()), dict(B=41, S=23, G=4, A=5))
