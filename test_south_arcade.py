"""The south arcade joins the hatch tower without encroaching on the road."""
import unittest
from collections import Counter
from xml.etree import ElementTree as ET

from test_service_hatch import SITE, read
from test_tower_windows import structure


class SouthArcade(unittest.TestCase):
    def test_courses(self):
        d = read('south-arcade.json')
        self.assertEqual(d['bounds'], [[64,2,4],[76,5,4]])
        expected = {(x,h,4): c for h,row in enumerate([
            'B   B   B   B', 'S   S   S   S', 'BB BBB BBB BB', ' SLS SLS SLS '
        ], 2) for x,c in enumerate(row,64) if c != ' '}
        self.assertEqual(Counter(expected.values()), dict(B=14, S=10, L=3))
        self.assertEqual(Counter(d['palette'][c] for c in expected.values()), d['inventory'])
        built = {(x,1,4) for x in range(64,77)}
        for x,h,z,c,face in d['blocks']:
            self.assertEqual(c, expected.pop((x,h,z)))
            self.assertIn({'up': (x,h-1,z), 'east': (x-1,h,z),
                           'west': (x+1,h,z)}[face], built)
            built.add((x,h,z))
        self.assertFalse(expected)
        for old in ('hatch-arcade', 'hatch-gable', 'plan', 'road-markers'):
            p = read(old + '.json')
            self.assertEqual(d['anchor'], p['anchor'])
            self.assertFalse(set(tuple(b[:3]) for b in p['blocks']) &
                             {q for q in built if q[1] > 1})

    def test_lighting(self):
        d = read('south-arcade.json')
        self.assertEqual({(x,h,z) for x,h,z,n in d['roof_light'] if n >= 8},
                         {(x,5 if x%4==0 else 6,4) for x in range(64,77)})
        self.assertEqual({(x,h,z) for x,h,z,n in d['lane_light'] if n >= 8},
                         {(x,1,z) for x in range(64,77) for z in range(-3,4)})

    def test_structure(self):
        d = read('south-arcade.json')
        ET.parse(SITE / 'south-arcade.svg')
        n = structure(SITE / 'south-arcade.nbt')
        self.assertEqual(n['size'], [13,4,1])
        self.assertEqual(n['entities'], [])
        cells = {(x-64,h-2,z-4): c for x,h,z,c,_ in d['blocks']}
        for block in n['blocks']:
            code = cells.pop(tuple(block['pos']))
            self.assertEqual(n['palette'][block['state']], {
                'Name': d['palette'][code].split('@')[0],
                'Properties': d['properties'][code]})
        self.assertFalse(cells)
