"""Check the lower walk templates against the full layout and aisle graph."""
from pathlib import Path
import json
from collections import Counter
import unittest
from xml.etree import ElementTree
from test_tower_windows import structure

root = Path(__file__).parent / 'hub-service-walk' / 'farming'


class WesternWalks(unittest.TestCase):
    def setUp(self):
        self.d = json.loads((root/'farm-walks.json').read_text())
        self.plan = {(x,h,z): c for x,h,z,c,stage in self.d['blocks']}

    def test_templates(self):
        self.assertEqual(len(self.plan),len(self.d['blocks']))
        self.assertEqual(Counter(self.plan.values()),self.d['counts'])
        actual = {}
        for part in self.d['templates']:
            n = structure(root / part['file'])
            low,high = part['bounds']
            self.assertEqual(n['size'],[b-a+1 for a,b in zip(low,high)])
            self.assertLessEqual(max(n['size']),32)
            self.assertEqual(n['entities'],[])
            self.assertEqual(len(n['blocks']),part['blocks'])
            for row in n['blocks']:
                self.assertNotIn('nbt',row)
                q = tuple(v+b for v,b in zip(row['pos'],low))
                self.assertNotIn(q,actual)
                self.assertTrue(all(0<=v<size for v,size in zip(row['pos'],n['size'])))
                actual[q] = n['palette'][row['state']]
        self.assertEqual(set(actual),set(self.plan))
        for q,item in actual.items():
            material = self.d['palette'][self.plan[q]]
            self.assertEqual(item,dict(Name=material['id'].split('@')[0],Properties=material['properties']))

    def test_crossings(self):
        self.assertEqual(len(self.d['walks']),7)
        entire = set()
        for w in self.d['walks']:
            x,z = w['fromCorner']
            a,b = w['toCorner']
            entire.update((i,j) for i in range(x,a+1) for j in range(z,b+1))
        floor = {(x,z) for x,h,z in self.plan if h==-7}
        rails = {(x,z) for x,h,z in self.plan if h==-6}
        self.assertEqual(entire,floor)
        self.assertEqual(len(floor),564)
        self.assertLessEqual(rails,floor)
        self.assertEqual({h for x,h,z in self.plan},{-7,-6})
        walk = floor-rails
        self.assertEqual(self.d['clear'],len(walk))
        self.assertEqual(sum(self.plan[x,-7,z]=='L' for x,z in walk),32)
        self.assertGreaterEqual(self.d['lightRange'][0],8)
        links = set(map(tuple,self.d['links']))
        self.assertEqual(links,{(12,29),(12,30),(25,-1),(25,0)})
        self.assertEqual(len(set(map(tuple,self.d['overhead']))),27)
        self.assertTrue(set(map(tuple,self.d['overhead'])) <= floor)
        reached = {(25,0)}
        queue = list(reached)
        for x,z in queue:
            for p in ((x+1,z),(x-1,z),(x,z+1),(x,z-1)):
                if p not in floor:
                    self.assertIn((x,z),links)
                    self.assertEqual(p,(x+1,z))
                if p in walk and p not in reached:
                    reached.add(p)
                    queue.append(p)
        self.assertEqual(walk,reached)
        self.assertEqual(ElementTree.parse(root/'farm-walks.svg').getroot().get('role'),'img')
