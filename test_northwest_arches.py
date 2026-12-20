"""Validate stepped windows, cabinet clearance and the casting aisle."""
import json
import unittest
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

hall = Path(__file__).parent / 'me-hub'


def read(name):
    return json.loads((hall / (name + '.json')).read_text())


class NorthwestArches(unittest.TestCase):
    def setUp(self):
        self.plan = read('northwest-arches')
        self.frame = {(x, y, z): c for x, y, z, c, bay in self.plan['blocks']}

    def test_matching_three_windows(self):
        opposite = read('northeast-arches')
        reflected = {(-x, y, z): c for x, y, z, c, name in opposite['blocks'] if name != 'north'}
        windows = {tuple(row[:3]): row[3] for row in self.plan['blocks'] if row[-1] != 'Casting Stores'}
        self.assertEqual(windows, reflected)
        self.assertEqual(self.plan['palette'], opposite['palette'])
        self.assertEqual(Counter(self.frame.values()), dict(S=16, E=14, L=6))
        empty = set(map(tuple, self.plan['keep_clear']))
        self.assertEqual(len(empty), 52)
        self.assertFalse(empty & self.frame.keys())
        for bay in self.plan['bays'][:3]:
            for x, z in bay['columns']:
                for y in (3, 4):
                    self.assertIn((x, y, z), empty)

    def test_housing(self):
        self.assertEqual(''.join(self.frame[x, 6, -15] for x in range(-8, -2)), 'SELLES')
        self.assertEqual({(x, 5, -15) for x in (-4, -7)}, {q for q in self.frame if q[1:] == (5, -15)})
        keep = set(map(tuple, self.plan['cabinet_clear']))
        self.assertEqual(keep, {(-6, 3, -15), (-5, 3, -15)})
        for source in ['plan', 'northwest-casting/equipment', 'northwest-casting/plan',
                       'northwest-casting/casting-stores/equipment', 'northwest-casting/casting-stores/plan']:
            blocks = {tuple(r[:3]) for r in read(source)['blocks']}
            self.assertFalse(blocks & (self.frame.keys() | keep), source)

    def test_aisle(self):
        rows = self.plan['aisle']
        self.assertEqual(len(rows), 22)
        self.assertEqual(len(set(tuple(r[:3]) for r in rows)), 22)
        for x, y, z, light in rows:
            self.assertGreaterEqual(light, 8)
            for h in range(y, y+3):
                self.assertNotIn((x, h, z), self.frame)
        for a, b in zip(rows, rows[1:]):
            self.assertEqual(sum(abs(i-j) for i, j in zip(a[:3], b[:3])), 1)
        self.assertEqual(self.plan['inspection']['equipment_unchanged'], len(read('northwest-casting/equipment')['blocks']))
        ElementTree.parse(hall / 'northwest-arches.svg')
