"""Verify the squeezer walk and the two existing lamp returns."""
import json
from pathlib import Path
import unittest
from test_tower_windows import structure

FARM = Path(__file__).resolve().parent / 'hub-service-walk' / 'farming'


class DieselWindow(unittest.TestCase):
    def test_guard(self):
        p = json.loads((FARM / 'diesel-window.json').read_text())
        garden = json.loads((FARM / 'west-garden.json').read_text())
        self.assertEqual(garden['origin'], p['origin'])
        self.assertGreaterEqual(p['walkLight'][0], 8)
        cells = {(x,y,z): k for x,y,z,k,_ in p['blocks']}
        self.assertEqual(len(p['blocks']), 20)
        for x,y,expected in [(-21,-5,'TSSSST'),(-21,-4,'PGGGGP'),
                             (-20,-5,'SSSSSS'),(-20,-4,'L....L')]:
            self.assertEqual(''.join(cells.get((x,y,z), '.') for z in range(-14,-8)), expected)
        nbt = structure(FARM / 'diesel-window.nbt')
        self.assertEqual(nbt['size'], [2,2,6])
        self.assertFalse(nbt['entities'])
        for block in nbt['blocks']:
            x,y,z = block['pos']
            ref = p['palette'][cells.pop((x-21,y-5,z-14))]
            self.assertEqual(nbt['palette'][block['state']],
                             {'Name':ref['id'], 'Properties':ref['properties']})
        self.assertFalse(cells)
