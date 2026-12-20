import unittest
from collections import Counter
from xml.etree import ElementTree
from test_northeast_arches import base, source
from test_tower_windows import structure


class DriveWindows(unittest.TestCase):
    def setUp(self):
        self.plan = source('northeast-glass')
        self.frame = source(self.plan['after'].split('.')[0])
        self.glass = {tuple(b[:3]) for b in self.plan['blocks']}
        self.open = set(map(tuple, self.plan['keep_clear']))

    def test_disjoint_layers(self):
        self.assertEqual(self.plan['anchor'], self.frame['anchor'])
        self.assertEqual(len(self.glass), 24)
        self.assertEqual(len(self.open), 40)
        self.assertTrue(self.glass.isdisjoint(self.open))
        self.assertEqual(self.open | self.glass, set(map(tuple, self.frame['keep_clear'])))
        self.assertEqual({(x, 3, z) for b in self.frame['bays'] for x, z in b['columns']},
                         {p for p in self.open if p[1] == 3})
        self.assertFalse(any(z == -16 for x, h, z in self.glass))
        self.assertEqual(Counter(h for x, h, z in self.glass), {2: 10, 4: 4, 5: 10})

    def test_mirrors_and_clearances(self):
        diagonals = {p for p in self.glass if p[0] < 16}
        self.assertEqual(diagonals, {(-z, h, -x) for x, h, z in diagonals})
        for x, h, z in self.glass:
            if h == 2:
                self.assertIn((x, 5, z), self.glass)
        aisle = self.plan['aisle']
        self.assertEqual(len(aisle), 19)
        self.assertEqual({tuple(r[:3]) for r in aisle},
                         {tuple(r[:3]) for r in self.frame['verified']['aisle']})
        for x, y, z, light in aisle:
            self.assertGreaterEqual(light, 8)
            self.assertTrue(self.glass.isdisjoint({(x, h, z) for h in range(y, y+3)}))
        svg = ElementTree.parse(base / 'northeast-glass.svg')
        self.assertEqual(len(svg.findall(".//*[@fill='#49cede']")), 24)

    def test_glass_template(self):
        doc = structure(base / 'northeast-glass.nbt')
        self.assertEqual(doc['palette'], [{'Name': 'chisel:glass', 'Properties': {'variation': '4'}}])
        self.assertEqual(doc['entities'], [])
        self.assertEqual(doc['size'], [8, 4, 11])
        self.assertEqual(len(doc['blocks']), 24)
        self.assertEqual(self.plan['palette'], {'G': 'chisel:glass@4'})
        for row, (x, h, z, code, _) in zip(doc['blocks'], self.plan['blocks']):
            self.assertEqual(code, 'G')
            self.assertEqual(row, {'pos': [x-9, h-2, z+15], 'state': 0})
