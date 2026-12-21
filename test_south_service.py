import json
import unittest
from collections import Counter
from pathlib import Path


class SouthService(unittest.TestCase):
    def test_join(self):
        root = Path(__file__).parent / 'hub-service-walk' / 'thermal'
        before = json.loads((root / 'service.json').read_text())
        after = json.loads((root / 'south-service.json').read_text())
        entry = {(x, y, z): k for x, y, z, k, _ in before['blocks']}
        for x, y, z, old in after['remove']:
            self.assertEqual(old, 'minecraft:iron_bars@0')
            self.assertEqual(entry.pop((x, y, z)), 'R')
        self.assertEqual(len(after['remove']), 9)
        new = {(x, y, z): k for x, y, z, k, _ in after['blocks']}
        self.assertEqual(Counter(new.values()), dict(G=63, R=21, N=16))
        self.assertFalse(entry.keys() & new.keys())
        deck = {**entry, **new}
        for x in range(8, 19):
            for z in range(6, 19):
                self.assertIn(deck[x, -13, z], 'GSN')
                if x in (8, 18) or z in (6, 18):
                    self.assertIn(deck[x, -12, z], 'RG')
                elif z == 11:
                    self.assertNotIn((x, -12, z), deck)
        self.assertGreaterEqual(after['blockLight'][0], 8)
        self.assertTrue((root / after['structure']).is_file())
