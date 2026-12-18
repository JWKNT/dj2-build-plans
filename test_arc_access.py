"""Check the furnace access, both maintenance lanes and overhead clearance."""
from pathlib import Path
import json
import unittest
from collections import Counter
from math import dist
from xml.etree import ElementTree

base = Path(__file__).parent / 'heavy-machinery'


def load(name):
    return json.loads((base / (name + '.json')).read_text())


class FurnaceAccess(unittest.TestCase):
    def setUp(self):
        self.plan = load('arc-access')
        self.grid = {(x,h,z): c for x,h,z,c,_ in self.plan['blocks']}

    def test_stairs(self):
        route = self.plan['walk']
        self.assertEqual(len(self.grid),len(self.plan['blocks']))
        self.assertEqual(Counter(self.grid.values()),self.plan['counts'])
        self.assertEqual(route[0],[57,0,-4])
        for (a,b,c),(x,y,z) in zip(route,route[1:]):
            self.assertEqual(abs(a-x)+abs(c-z),1)
            self.assertIn(y-b,(0,1))
            if y==b:
                self.assertEqual(self.grid[x,y,z],'G')
            else:
                self.assertEqual(self.grid[x,y,z],{(0,-1):'N',(-1,0):'W'}[x-a,z-c])
                if y>1:
                    self.assertEqual(self.grid[x,y-1,z],'T')
        self.assertTrue((base/'arc-access.nbt').is_file())
        ElementTree.parse(base/'arc-access.svg')

    def test_clearance(self):
        clear = {(x,y+h,z) for x,y,z in self.plan['walk'] for h in (1,2,3)}
        self.assertEqual(clear,set(map(tuple,self.plan['clear'])))
        self.assertFalse(clear & self.grid.keys())
        all_cells = clear | self.grid.keys()
        self.assertFalse(all_cells & {tuple(row[:3]) for row in load('plan')['blocks']})
        for (a,b,c),(d,e,f) in load('equipment')['volumes'].values():
            self.assertFalse(any(a<=x<=d and b<=y<=e and c<=z<=f for x,y,z in all_cells))
        self.assertTrue(all(-10<=z<=-4 for x,y,z in all_cells))
        self.assertGreater(self.plan['sampled_wire_gap'],1.5)

    def test_feeds(self):
        x,y,z = self.plan['walk'][self.plan['reach_from_walk_index']]
        ports = {tuple(r[:3]) for r in load('arc-layout')['parts'] if r[1]==5 and r[0]==52}
        self.assertEqual(ports,{tuple(r[:3])for r in self.plan['top_face_distances']})
        for a,b,c,length in self.plan['top_face_distances']:
            self.assertAlmostEqual(length,dist((x,y+2.62,z),(a,b+1,c)),places=2)
            self.assertLess(length,4.3)

    def test_glazing(self):
        p = self.plan
        rails = {q for q,c in self.grid.items() if c=='V'}
        self.assertEqual(p['palette']['V'], 'chisel:glass@4')
        self.assertEqual(len(rails), 16)
        self.assertEqual(p['verification']['glass_verified'], len(rails))
        self.assertGreater(p['sampled_wire_gap_to_glass'], .6)
        self.assertGreaterEqual(min(p['verification']['foot_light']), 8)
        self.assertEqual(len(p['verification']['foot_light']), len(p['walk']))
        self.assertEqual(p['verification']['round_trip'], list(range(9))+list(range(7,-1,-1)))
        self.assertEqual(p['bounds'], [[f(axis) for axis in zip(*self.grid)] for f in (min,max)])
        self.assertFalse(any(x==55 and -8<=z<=-6 for x,y,z in rails))

    def test_commissioned_furnace(self):
        layout = load('arc-layout')
        wire = load('arc-power')
        points = {tuple(r[:3]) for r in layout['parts']}
        self.assertEqual(len(points),77)
        self.assertEqual(sum(layout['counts'].values()),77)
        self.assertEqual(wire['installed'][-1]['end'],layout['rear_connector'])
        self.assertEqual(wire['installed'][-1]['start'],wire['ceiling_relays'][-1])
        self.assertEqual(wire['wire_type'],'ELECTRUM_INS')
        self.assertEqual(layout['verification']['charged_IF'],64000)
        self.assertEqual(layout['verification']['electrode_slots'],[23,24,25])
        self.assertTrue(self.plan['verification']['control_access'])
        self.assertEqual(self.plan['verification']['feed_positions_seen'],3)
        self.assertTrue(all(self.grid[55,y,-5]=='T' for y in range(1,5)))
        self.assertEqual(self.grid[55,3,-6],'T')
        self.assertFalse(self.grid.keys() & points)
