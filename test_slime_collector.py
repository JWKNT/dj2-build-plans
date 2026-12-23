import json
import unittest
from pathlib import Path
from collections import Counter

base = Path(__file__).parent / 'hub-service-walk' / 'farming'


class SlimeCollector(unittest.TestCase):
    def setUp(self):
        self.court = json.loads((base / 'ranch.json').read_text())
        self.unit = d = json.loads((base / 'slime-collector.json').read_text())
        x, y, z = d['corner']
        self.grid = {(x+i,y+h,z+j):c for h,layer in enumerate(d['layers'])
                     for j,row in enumerate(layer) for i,c in enumerate(row)}

    def test_shell(self):
        self.assertEqual(Counter(self.grid.values()),
                         Counter(M=21,B=2,G=8,L=4,F=4,H=1,R=1,X=1,O=1,**{'.':2}))
        p=self.unit['outlet']
        x,y,z=p['at']
        self.assertEqual(p['cell'],[x,y-1,z])
        self.assertEqual([self.grid[x,h,z]for h in range(5)],list('HRX.O'))
        self.assertEqual(self.grid[x,0,z-1],'.')
        for i,j in [(-1,0),(1,0),(0,-1),(0,1)]:
            self.assertEqual(self.grid[x+i,y-1,z+j],'G')
            self.assertEqual(self.grid[x+i,y,z+j],'F')
            self.assertEqual(self.grid[x+i,1,z+j],'M')
        self.assertEqual(self.unit['rail']['at'], [x,1,z])
        self.assertEqual(self.unit['hopper']['at'], [x,0,z])

    def test_path(self):
        d=self.unit
        for k in ('origin','axes'):
            self.assertEqual(self.court[k],d[k])
        path=d['feed']['chain']
        self.assertEqual(len(set(map(tuple,path))),12)
        self.assertTrue(set(map(tuple,path)).isdisjoint(self.grid))
        self.assertEqual(path[0],d['feed']['servo']['at'])
        self.assertEqual(d['feed']['servo']['face'],'down')
        run=[d['feed']['from_drum']]+path+[d['outlet']['at']]
        for a,b in zip(run,run[1:]):
            self.assertEqual(sum(abs(j-i) for i,j in zip(a,b)),1)
        detail=json.loads((base / 'ranch-detail.json').read_text())
        a,_,b=detail['first']
        for x,h,z in path[:3]:
            code=detail['layers'][str(h)][z-b][x-a]
            self.assertEqual(detail['palette'][code], d['feed']['item'])
        self.assertEqual(path[-1],[13,5,37])
        self.assertEqual(self.grid[tuple(d['lever']['support'])],'F')
        self.assertNotIn(d['lever']['at'],path)
