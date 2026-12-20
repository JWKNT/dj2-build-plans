"""Match the entrance and lighting samples to the garden path."""
from collections import Counter
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parent


class Canopy(unittest.TestCase):
    def setUp(self):
        d = ROOT / 'court-canopy'
        self.plan = json.loads((d / 'plan.json').read_text())
        self.path = json.loads((d / 'path.json').read_text())
        self.cells = {tuple(p[:3]): p[3] for p in self.plan['blocks']}

    def test_skylight(self):
        cells = self.cells
        self.assertEqual(Counter(cells.values()), dict(E=8, S=16, G=3, L=4, M=10))
        for x in (-8, -4):
            self.assertEqual(''.join(cells[x,h,-21] for h in range(5,9)), 'ESEL')
        for x in (-7, -6, -5):
            self.assertEqual(''.join(cells[x,7,z] for z in range(-22,-19)), 'SGS')
        for (x,h,z), c in cells.items():
            self.assertEqual(cells[-12-x,h,z], c)

    def test_garden_approach(self):
        garden = json.loads((ROOT / 'north-court' / 'path.json').read_text())
        for path in (garden, self.path):
            self.assertEqual(path['anchor'], self.plan['anchor'])
        path = {tuple(q[:3]): q[3] for q in self.path['route']}
        self.assertEqual(set(path), {(x,4,z) for x in (-7,-6,-5) for z in range(-26,-18)})
        self.assertGreaterEqual(min(path.values()), 8)
        self.assertFalse(set(self.cells) & {(x,h,z) for x,_,z in path for h in (4,5,6)})
        self.assertEqual(set(path) & {tuple(q[:3]) for q in garden['route']}, {(x,4,-19) for x in (-7,-6,-5)})
        floor = [''.join(self.cells.get((x,3,z),'.') for x in (-7,-6,-5)) for z in range(-26,-18)]
        self.assertEqual(floor, ['SMS','MLM','SMS','EME','SMS','MLM','SMS','EME'])

    def test_shared_landing(self):
        from xml.etree import ElementTree
        stair = ROOT / 'north-stair'
        ElementTree.parse(stair / 'landing.svg')
        plan = json.loads((stair / 'landing.json').read_text())
        tiles = {(x,y,z): plan['palette'][c] for x,y,z,c,_ in plan['blocks']}
        self.assertEqual(len(tiles), 41)
        self.assertEqual(Counter(q[3] for q in plan['blocks']), plan['counts'])
        self.assertEqual(set(tiles), {tuple(q[:3]) for q in plan['previous']})
        for name in ('plan', 'balcony'):
            part = json.loads((stair / (name+'.json')).read_text())
            self.assertEqual(plan['anchor'], part['anchor'])
            self.assertTrue(set(tiles).isdisjoint(tuple(q[:3]) for q in part['blocks']))
        lights = {(x,y,z): level for x,y,z,level in plan['walk']}
        self.assertEqual(len(lights), 44)
        self.assertEqual((min(lights.values()), max(lights.values())), (12,14))
        self.assertEqual(set(lights), {(x,y+1,z) for x,y,z in tiles} | {(x,6,-5) for x in (-1,0,1)})
        shared = {(x+10,y+2,z+18): c for (x,y,z),c in self.cells.items() if y==3}
        self.assertEqual(len(shared), 24)
        for pos, code in shared.items():
            target = self.plan['palette'][code]
            self.assertEqual(tiles[pos], target['id']+'@'+str(target['meta']))
        for x,y,z,level in self.path['route']:
            self.assertEqual(lights[x+10,y+2,z+18], level)
