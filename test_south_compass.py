import json
import unittest
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

library = Path(__file__).parent / 'library-loggia'


class StoneCompass(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((library / 'compass.json').read_text())
        ceiling = json.loads((library / 'lanterns.json').read_text())
        self.assertEqual(self.plan['anchor'], ceiling['anchor'])
        self.assertEqual(self.plan['axes'], ceiling['axes'])
        self.fixed = {tuple(r[:3]) for r in ceiling['blocks'] + ceiling['retain']}

    def group(self, name):
        rows = self.plan[name]
        cells = {(x, h, z): c for x, h, z, c, old in rows}
        self.assertEqual(len(rows), len(cells))
        self.assertFalse(set(cells) & self.fixed)
        return cells

    def test_returns(self):
        wings = self.group('wings')
        self.assertEqual(Counter(wings.values()), {'E': 16, 'S': 8})
        for (x, h, z), c in wings.items():
            self.assertEqual(wings[-x, h, z], c)
        readings = self.plan['checked']['approaches']
        self.assertEqual(len(readings), 24)
        self.assertTrue(all(row[-1] >= 8 for row in readings))
        self.assertEqual({(x,z) for x,h,z in wings}, {(x,z) for x,h,z,l in readings})
        ElementTree.parse(library / 'compass.svg')

    def test_center_lamp(self):
        paving = self.group('paving')
        under = self.group('backing')
        self.assertEqual(Counter(paving.values()), {'E': 16, 'S': 4, 'W': 10})
        self.assertEqual(Counter(under.values()), {'S': 6, 'B': 9})
        self.assertEqual(self.plan['lamp'], [-1, -5, 0, 'L'])
        for x, h, z in under:
            self.assertIn((x,h+1,z), paving)
        for (x,h,z), c in paving.items():
            self.assertEqual(h, -5)
            self.assertNotEqual((x,z), (-1,0))
            self.assertEqual(paving[-2-x,h,z], c)
            self.assertEqual(paving[x,h,-z], c)
