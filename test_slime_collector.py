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
        self.assertEqual(path[0],d['feed']['extract']['at'])
        self.assertEqual(d['feed']['extract']['face'],'down')
        run=[d['feed']['from_drum']]+path+[d['outlet']['at']]
        for a,b in zip(run,run[1:]):
            self.assertEqual(sum(abs(j-i) for i,j in zip(a,b)),1)
        detail=json.loads((base / 'ranch-detail.json').read_text())
        a,_,b=detail['first']
        for x,h,z in path[:3]:
            code=detail['layers'][str(h)][z-b][x-a]
            self.assertEqual(detail['palette'][code], d['feed']['item'])
        self.assertEqual(path[-1],[13,5,37])
        self.assertEqual(d['feed']['insert'],dict(at=path[-1],face='down'))
        self.assertEqual(d['feed']['extract']['signal'],'IGNORE')
        self.assertEqual(d['feed']['item'],'enderio:item_liquid_conduit@0')
        self.assertEqual(self.court['outlets']['pink_slime']['item'],'enderio:item_liquid_conduit@1')
        self.assertEqual(self.grid[tuple(d['lever']['support'])],'F')
        self.assertNotIn(d['lever']['at'],path)

    def test_item_return(self):
        d=self.unit
        pipe=d['return']
        self.assertEqual(pipe['item'],'thermaldynamics:duct_32@0')
        path=list(map(tuple,pipe['chain']))
        self.assertEqual(len(path),14)
        self.assertEqual(len(set(path)),len(path))
        self.assertEqual(self.grid[path[0]],'.')
        self.assertTrue(set(path[1:]).isdisjoint(self.grid))
        self.assertTrue(set(path).isdisjoint(map(tuple,d['feed']['chain'])))
        chain=[tuple(d['hopper']['at'])]+path+[tuple(pipe['tee'])]
        for a,b in zip(chain,chain[1:]):
            self.assertEqual(sum(abs(c-v) for c,v in zip(a,b)),1)
        self.assertEqual(pipe['servo']['face'],'south')
        self.assertEqual(tuple(pipe['servo']['at']),path[0])
        x,y,z=path[0]
        self.assertEqual([x,y,z+1],d['hopper']['at'])
        self.assertTrue(all(y==-2 for x,y,z in path[2:]))
        self.assertEqual(pipe['tee'],[11,-2,26])
        self.assertTrue(pipe['lock'])
        self.assertFalse(pipe['void'])

    def test_removed_covers(self):
        d=self.unit
        p=d['feed']['chain']
        for side,direction in [('west',(-1,0,0)),('down',(0,-1,0))]:
            for cover in d['removed_covers'][side]:
                self.assertIn(cover,p)
                other=[v+i for v,i in zip(cover,direction)]
                self.assertNotIn(other,p+[d['feed']['from_drum'],d['outlet']['at']])
        run=[[14,5,z] for z in range(32,36)]
        self.assertCountEqual(d['removed_covers']['down'],run)
        self.assertCountEqual(d['removed_covers']['west'],[[14,4,31]]+run)

    def test_locked_drawer(self):
        r=self.unit['return']
        x,y,z=r['drawer']
        self.assertEqual(r['inlet'],[x,y+1,z])
        self.assertEqual(r['front'],'east')
        self.assertEqual(r['product'],'industrialforegoing:pink_slime@0')
        self.assertEqual(r['whitelist'],[r['product']])
        self.assertNotIn('minecraft:wheat@0',r['whitelist'])
        self.assertEqual(self.unit['hopper']['facing'],'down')
        self.assertNotIn([13,-1,37],r['chain'])
