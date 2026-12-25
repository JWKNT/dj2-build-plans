import json
import unittest
from pathlib import Path
import xml.etree.ElementTree as xml

from test_tower_windows import structure


class Overlook(unittest.TestCase):
    root = Path(__file__).parent / 'library-loggia'

    def setUp(self):
        self.doc = json.loads((self.root / 'overlook.json').read_text())
        self.garden = json.loads((self.root / 'window-garden.json').read_text())
        self.frame = {(x,y,z): k for x,y,z,k,_ in self.doc['blocks']}

    def test_terrace(self):
        self.assertEqual(self.doc['origin'], self.garden['origin'])
        self.assertEqual(self.doc['bounds'], [[-6,2,7],[8,5,7]])
        self.assertTrue(all(z == 7 for x,y,z in self.frame))
        self.assertEqual({x for x,y,z in self.frame if y == 2}, {-6,0,8})
        self.assertEqual({x for x,y,z in self.frame if y == 3}, {-6,0,8})
        self.assertEqual({x for x,y,z in self.frame if y == 5}, set(range(-6,9)))
        self.assertEqual({p for p,k in self.frame.items() if k == 'L'}, {(-3,5,7),(4,5,7)})
        self.assertTrue(all((x,4,7) not in self.frame for x in range(3,6)))
        self.assertFalse(set(self.frame).intersection((x,y,z) for x,y,z,*_ in self.garden['blocks']))

    def test_clearance(self):
        lights = {(x,y,z): v for x,y,z,v in self.doc['walking']}
        self.assertEqual(set(lights), {(x,1,z) for x in range(-6,9) for z in (5,6)} - {(8,1,6)})
        self.assertGreaterEqual(min(lights.values()), 8)
        top = {(x,y,z): v for x,y,z,v in self.doc['roof']}
        self.assertEqual(set(top), {(x,6,7) for x in range(-6,9)})
        self.assertGreaterEqual(min(top.values()), 8)

    def test_template(self):
        data = structure(self.root / 'overlook.nbt')
        self.assertEqual(data['size'], [15,4,1])
        self.assertEqual(len(data['blocks']), 33)
        placed = {}
        for row in data['blocks']:
            x,y,z = row['pos']
            placed[x-6, y+2, z+7] = data['palette'][row['state']]
        palette = self.doc['palette']
        self.assertEqual(placed, {q: dict(Name=palette[k]['id'], Properties=palette[k]['properties'])
                                  for q,k in self.frame.items()})
        xml.parse(self.root / 'overlook.svg')
