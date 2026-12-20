"""Check both diagonals, the pantry crown and the workshop aisle."""
import json
import unittest
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

hall = Path(__file__).parent / 'me-hub'


def read(name):
    return json.loads((hall / (name + '.json')).read_text())


class SouthwestArches(unittest.TestCase):
    def setUp(self):
        self.plan = read('southwest-arches')
        self.frame = {(x, y, z): c for x, y, z, c, bay in self.plan['blocks']}

    def test_opposite_windows(self):
        opposite = read('northeast-arches')
        reflected = {(-x, y, -z): c for x, y, z, c, name in opposite['blocks'] if name != 'north'}
        self.assertEqual(reflected.pop((-12, 2, 11)), 'S')
        self.assertEqual({q: c for q, c in self.frame.items() if q[2] != 16}, reflected)
        self.assertEqual(self.plan['palette'], opposite['palette'])
        self.assertEqual(Counter(self.frame.values()), dict(S=13, E=16, L=5))
        self.assertEqual(len(self.plan['blocks']), 34)
        self.assertEqual(''.join(self.frame[x, 6, 16] for x in range(-8, -3)), 'SELES')
        self.assertEqual({q for q in self.frame if q[1:] == (5, 16)}, {(-8, 5, 16), (-4, 5, 16)})

    def test_bay_coverage(self):
        existing = set(map(tuple, self.plan['existing']))
        empty = set(map(tuple, self.plan['keep_clear']))
        cells = {(x, h, z) for b in self.plan['bays'] for x, z in b['columns'] for h in range(2, 7)}
        self.assertEqual((len(existing), len(empty), len(cells)), (19, 52, 105))
        self.assertEqual(cells, existing | empty | self.frame.keys())
        self.assertIn((-12, 2, 11), existing)
        self.assertIn((-16, 3, 6), existing)
        lid = tuple(self.plan['lid_clear'])
        self.assertEqual(lid, (-15, 2, 6))
        for source in ['plan', 'southwest-workshop/plan', 'southwest-workshop/service-deck/plan',
                       'southwest-workshop/crafting-island/plan', '../harvest-pantry/plan']:
            blocks = {tuple(r[:3]) for r in read(source)['blocks']}
            self.assertFalse(blocks & (self.frame.keys() | {lid}), source)

    def test_aisle(self):
        rows = self.plan['aisle']
        self.assertEqual(len(rows), 46)
        self.assertEqual(len({tuple(row[:3]) for row in rows}), 46)
        for x, y, z, light in rows:
            self.assertGreaterEqual(light, 8)
            for h in range(y, y + 2):
                self.assertNotIn((x, h, z), self.frame)
        self.assertEqual(self.plan['inspection']['changed'], len(self.frame))
        ElementTree.parse(hall / 'southwest-arches.svg')
