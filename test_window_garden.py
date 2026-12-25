import json
from pathlib import Path
import unittest
import xml.etree.ElementTree as xml

from test_tower_windows import structure


class WindowGarden(unittest.TestCase):
    root = Path(__file__).parent / "library-loggia"

    def setUp(self):
        self.doc = json.loads((self.root / "window-garden.json").read_text())
        self.codes = {(x,y,z): k for x,y,z,k,_ in self.doc["blocks"]}

    def test_inlay_and_light(self):
        diamond = {(x,0,z) for x in range(1,8) for z in range(-1,6)
                   if abs(x-4)+abs(z-2) in (0,3)}
        self.assertEqual(diamond, {q for q,k in self.codes.items() if k == "A"})
        self.assertEqual({(8,1,z) for z in (0,3,6)}, {q for q,k in self.codes.items() if k == "L"})
        self.assertEqual({(8,2,z) for z in (1,2,6)}, {q for q,k in self.codes.items() if k == "F"})
        self.assertEqual({(8,1,z) for z in (1,2)}, {q for q,k in self.codes.items() if k == "W"})
        opened = {(x,1,z) for x in range(1,9) for z in range(-2,7)} - self.codes.keys()
        lights = {(x,y,z): v for x,y,z,v in self.doc['walking']}
        self.assertEqual(opened, lights.keys())
        self.assertEqual((len(lights), min(lights.values()), max(lights.values())), (67,9,14))
        self.assertTrue(all((x,1,4) in lights for x in range(1,9)))
        self.assertEqual([9,1,4], self.doc["entry"])

    def test_structure(self):
        data = structure(self.root / 'window-garden.nbt')
        self.assertEqual(data['size'], [8,3,8])
        self.assertEqual(len(data['blocks']),21)
        got = {}
        for block in data['blocks']:
            x,y,z = block['pos']
            got[x+1,y,z-1] = data['palette'][block['state']]
        palette = self.doc['palette']
        self.assertEqual(got, {q: dict(Name=palette[k]['id'], Properties=palette[k]['properties'])
                               for q,k in self.codes.items()})
        self.assertEqual(palette['F']['properties']['decayable'],'false')
        xml.parse(self.root / 'window-garden.svg')
