"""Check the loft landing, its separate Java structure and the ceiling below."""
import json
import unittest
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree
from test_tower_windows import structure

base = Path(__file__).parent / 'loft-stair'


class LoftRings(unittest.TestCase):
    def setUp(self):
        self.p = json.loads((base / 'rings.json').read_text())
        self.cells = {(x,y,z):c for x,y,z,c,_ in self.p['blocks']}

    def test_position(self):
        plan = json.loads((base / 'plan.json').read_text())
        self.assertEqual(self.p['anchor'], plan['anchor'])
        self.assertEqual(self.p['axes'], plan['axes'])
        self.assertEqual(self.p['bounds'], [[2,9,-17],[8,9,-14]])
        self.assertEqual(set(self.cells), {(x,9,z) for x in range(2,9) for z in range(-17,-13)})
        self.assertTrue(set(self.cells).isdisjoint(tuple(r[:3]) for r in plan['blocks']))
        self.assertEqual(Counter(self.cells.values()), dict(B=12,S=14,L=2))
        self.assertEqual(self.p['counts'], Counter(self.cells.values()))
        self.assertEqual({(x,y,z,c) for x,y,z,c,op in self.p['blocks'] if op=='keep'},
                         {(3,9,-15,'L'),(7,9,-15,'L')})
        self.assertEqual(self.p['supports_to_keep'],
                         [[x,8,-16,'minecraft:wooden_slab[half=top,variant=oak]'] for x in range(5,8)])
        for (x,y,z),c in self.cells.items():
            self.assertEqual(c, self.cells[10-x,y,z])
        self.assertEqual(ElementTree.parse(base/'rings.svg').getroot().get('role'), 'img')

    def test_structure(self):
        data = structure(base/'rings.nbt')
        self.assertEqual(data['size'], [7,1,4])
        self.assertFalse(data['entities'])
        self.assertEqual(len(data['blocks']),28)
        read = {}
        for block in data['blocks']:
            q = tuple(i+j for i,j in zip(block['pos'], self.p['bounds'][0]))
            state = data['palette'][block['state']]
            read[q] = state['Name']+'@'+state['Properties']['variation']
        self.assertEqual(self.p['palette'], dict(B='chisel:tyrian@11',S='chisel:tyrian@15',L='chisel:glowstone1@15'))
        self.assertEqual(read, {q:self.p['palette'][c] for q,c in self.cells.items()})

    def test_light(self):
        if self.p['status']=='Planned':
            self.assertNotIn('walk',self.p)
            return
        self.assertEqual(self.p['status'],'Built')
        self.assertEqual({(x,y-1,z) for x,y,z,t in self.p['walk'] if 8<=t<=15},set(self.cells))
        self.assertGreater(len(self.p['room_light']),15)
        for x,y,z,before,after in self.p['room_light']:
            self.assertEqual(y,4)
            self.assertIn((x,9,z), self.cells)
            self.assertTrue(8<=before<=after<=15)
