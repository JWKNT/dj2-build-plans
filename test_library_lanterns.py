import json
from collections import Counter
from pathlib import Path
import unittest
from xml.etree import ElementTree

lib = Path(__file__).parent / 'library-loggia'


class Lanterns(unittest.TestCase):
    def setUp(self):
        plan = json.loads((lib / 'lanterns.json').read_text())
        self.assertEqual(plan['axes'], ['east', 'up', 'south'])
        self.keep = {(x, y, z): k for x, y, z, k in plan['retain']}
        self.tiles = {(x, y, z): c for x, y, z, c, old in plan['blocks']}
        self.assertEqual(len(self.tiles), len(plan['blocks']))
        self.assertFalse(self.keep.keys() & self.tiles.keys())
        self.old = Counter(b[-1] for b in plan['blocks'])

    def test_stock(self):
        self.assertEqual(self.old, {'minecraft:air@0': 41, 'chisel:diorite@7': 24})
        self.assertEqual(Counter(self.tiles.values()), dict(E=28, S=22, L=3, C=8, M=4))
        self.assertEqual(self.keep[0, 0, 0], 'minecraft:glowstone@0')
        self.assertEqual(list(self.keep.values()).count('chisel:limestone2@7'), 20)
        ElementTree.parse(lib / 'lanterns.svg')

    def test_mounts(self):
        self.assertEqual(self.keep[3, -1, -3], 'chisel:glowstone1@15')
        for x, z in [(-3, -3), (-3, 3), (3, 3)]:
            self.assertEqual(self.tiles[x, -1, z], 'L')
            self.assertEqual(self.tiles[x, 0, z], 'E')
        for (x, h, z), c in self.tiles.items():
            self.assertLessEqual(max(abs(x), abs(z)), 5)
            self.assertLess(z, 5)
            self.assertEqual(h, -1 if c == 'L' else 0)
