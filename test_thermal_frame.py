from collections import Counter
from pathlib import Path
import json
import unittest


class Frame(unittest.TestCase):
    room = Path(__file__).parent / 'hub-service-walk' / 'thermal'
    plan = json.loads((room / 'layout.json').read_text())
    frame = json.loads((room / 'frame.json').read_text())
    pieces = {tuple(row[:3]): row[3] for row in frame['blocks']}

    def test_palette(self):
        self.assertEqual(self.frame['anchor'], self.plan['anchor'])
        self.assertEqual(self.frame['palette'], self.plan['colors'])
        self.assertEqual(len(self.frame['blocks']), len(self.pieces))
        self.assertEqual(Counter(self.pieces.values()), self.frame['counts'])
        self.assertEqual(len(self.pieces), 69)
        low = [min(t) for t in zip(*self.pieces)]
        high = [max(t) for t in zip(*self.pieces)]
        self.assertEqual(low, self.frame['origin'])
        self.assertEqual([b - a + 1 for a, b in zip(low, high)], self.frame['size'])

    def test_sunrise_and_feed(self):
        rails = {(x, z) for x, _, z, _ in self.plan['rail']}
        for (x, h, z), color in self.pieces.items():
            self.assertIn((x, z), rails)
            self.assertGreater(h, -6)
            self.assertEqual(color, self.pieces[x, h, 24 - z])
        for h in (-5, -4, -3):
            for z in range(9, 16):
                self.assertNotIn((18, h, z), self.pieces)
            self.assertNotIn((12, h, 6), self.pieces)
        for x in range(14, 18):
            for h in (-4, -3, -2):
                self.assertNotIn((x, h, 6), self.pieces)

    def test_beam(self):
        cap = {(x, z) for x, h, z in self.pieces if h == -1}
        self.assertEqual(cap, {(18, z) for z in range(6, 19)} |
                         {(x, z) for z in (6, 18) for x in range(9, 18)})
        self.assertEqual(self.pieces[18, -1, 12], 'S')
        for z in (9, 15):
            self.assertEqual(self.pieces[18, -1, z], 'L')
