"""Check the northern passage against the two gables and the cabinet access route."""
import unittest
from collections import Counter
from xml.etree import ElementTree
from test_service_hatch import SITE, read
from test_tower_windows import structure


class NorthGable(unittest.TestCase):
    def test_match_hatch(self):
        plan = read('north-gable.json')
        cells = {(x,h,z): c for x,h,z,c,_ in plan['blocks']}
        expected = {(x,h,-4): c for x,h,z,c,_ in read('hatch-gable.json')['blocks'] if 76 < x < 84}
        self.assertEqual(cells, expected)
        self.assertEqual(len(cells), 23)
        self.assertEqual(Counter(plan['palette'][c] for c in cells.values()), plan['inventory'])
        self.assertEqual(Counter(cells.values()), dict(B=9, S=6, G=5, L=3))
        ElementTree.parse(SITE / 'north-gable.svg')

    def test_build_order(self):
        plan = read('north-gable.json')
        placed = {(76,5,-4), (80,4,-4), (84,5,-4)}
        for x,h,z,c,_ in plan['blocks']:
            self.assertNotIn((x,h,z), placed)
            self.assertTrue({(x-1,h,z), (x+1,h,z), (x,h-1,z)} & placed)
            placed.add((x,h,z))
        for other in ('east-frame', 'skylight', 'counter-canopy', 'sunrise', 'hatch-gable'):
            self.assertTrue((placed - {(76,5,-4), (80,4,-4), (84,5,-4)}).isdisjoint(
                tuple(b[:3]) for b in read(other + '.json')['blocks']), other)

    def test_walk_and_roof(self):
        plan = read('north-gable.json')
        self.assertEqual({(x,y,z) for x,y,z,n in plan['passage_light'] if n >= 8},
                         {(x,y,z) for x in range(81,84) for y in range(1,5) for z in range(-5,0)})
        self.assertEqual({(x,y,z) for x,y,z,n in plan['roof_light'] if n >= 8},
                         {(x,10-abs(80-x),-4) for x in range(77,84)})

    def test_structure(self):
        plan = read('north-gable.json')
        nbt = structure(SITE / 'north-gable.nbt')
        self.assertEqual(nbt['entities'], [])
        self.assertEqual(nbt['size'], [7,5,1])
        cells = {tuple(b[:3]): b[3] for b in plan['blocks']}
        for block in nbt['blocks']:
            pos = tuple(a+b for a,b in zip(plan['bounds'][0],block['pos']))
            code = cells.pop(pos)
            self.assertEqual(nbt['palette'][block['state']], {
                'Name': plan['palette'][code].split('@')[0],
                'Properties': plan['properties'][code]})
        self.assertFalse(cells)
