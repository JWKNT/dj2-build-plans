"""Geometry, through routes, planting and lighting for the ridge court."""
import json
from pathlib import Path
import unittest
from collections import Counter

def load(key):
    return json.loads((Path(__file__).parent / key / 'plan.json').read_text())

class Astrolabe(unittest.TestCase):
    def setUp(self):
        p = load('astrolabe-garden')
        stair = load('granite-descent')
        self.assertEqual(p['anchor'], stair['anchor'])
        self.g = {(x+26,-29-z,y+3):k for x,y,z,k,_ in p['blocks']}
        self.assertEqual(len(self.g),len(p['blocks']))
        self.assertEqual({tuple(r[:3])for r in p['changes']},
                         {(x,-2,-29) for x in (-27,-26,-25)})
        for x in (-27,-26,-25):
            self.assertIn([x,-3,-29,'E','deck'],stair['blocks'])

    def test_route(self):
        g = self.g
        for j in range(1,15):
            for x in range(-1,2):
                self.assertIn((x,j,0),g)
                for y in range(1,4):
                    self.assertNotIn((x,j,y),g)
        lamps = [(x,j) for (x,j,h),c in g.items() if h==0 and c=='L']
        self.assertEqual(len(lamps),8)
        for x,j,y in g:
            if y or (x,j,1) in g: continue
            self.assertLessEqual(min(abs(x-u)+abs(j-v)for u,v in lamps),6)
            for u,v in ((x+1,j),(x-1,j),(x,j+1),(x,j-1)):
                if v==0 and abs(u)<2:continue
                self.assertIn((u,v,0),g)

    def test_plants(self):
        g = self.g
        beds = [(x,j) for (x,j,y),k in g.items() if k=='D']
        self.assertEqual(Counter((x>0,j>8)for x,j in beds),{(i,j):7 for i in (True,False)for j in (True,False)})
        for x,j in beds:
            self.assertEqual((g[x,j,1],g[x,j,2]),('F','U'))

    def test_ring(self):
        g = self.g
        for (x,j,y),k in g.items():
            self.assertEqual(g[-x,j,y],k)
        self.assertEqual(g[0,13,9],'P')
        self.assertEqual(sum(1 for c in g.values() if c=='L'),10)
        for u in (-4,4):
            self.assertEqual(g[u,13,7],'L')
        path = {(x,y)for x,j,y in g if j==13 and y>=1 and abs(x)<5+(y>1)}
        seen = {(-2,1)}
        while True:
            more = {(x,y) for x,y in path if any(abs(x-u)+abs(y-v)==1 for u,v in seen)}
            if more<=seen:break
            seen |= more
        self.assertEqual(path,seen)
