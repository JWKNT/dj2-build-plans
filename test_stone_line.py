"""Check the installed refill against the installed forge and its protected parts."""
import json
from pathlib import Path
from collections import Counter
import unittest
from xml.etree import ElementTree

ROOT=Path(__file__).resolve().parent

def read(name):
    return json.loads((ROOT/name).read_text())

class StoneLine(unittest.TestCase):
    def setUp(self):
        self.d=read('stone-line/aisle.json')
        self.line=read('stone-line/plan.json')
        self.apron=read('forge-apron/plan.json')
        self.built={tuple(r[:3]):r[3] for r in self.line['blocks']}
        self.apron_blocks={tuple(r[:3]):r[3] for r in self.apron['blocks']}

    def test_route(self):
        d=self.d
        self.assertEqual(d['anchor'],self.line['anchor'])
        self.assertEqual(d['axes'],self.line['axes'])
        parts=Counter(r[3] for r in d['blocks'])
        west,east,north=d['ports']
        self.assertEqual(parts.pop('enderio:block_conduit_bundle@0'),4)
        parts['enderio:item_item_conduit@0']=4
        self.assertEqual((east['mode'],north['mode']),('extract','insert'))
        self.assertEqual(parts,d['external_stock'])
        drawer,*riser=[r[:3] for r in d['blocks']]
        self.assertEqual(riser,[[-1,h,2] for h in range(-1,3)])
        self.assertEqual(drawer,[0,-1,2])
        self.assertEqual((west['at'],west['face'],west['state']),(riser[0],'west','disconnected'))
        self.assertEqual((east['at'],east['face']),(riser[0],'east'))
        self.assertEqual((north['at'],north['face'],north['destination']),(riser[-1],'north',[-1,2,1]))
        target=self.line['palette'][self.built[tuple(north['destination'])]]
        self.assertEqual((target['id'],target['properties']['facing']),('minecraft:hopper','east'))
        self.assertEqual(d['service_clearance'],[[-1,y,3] for y in range(-1,3)])

    def test_frame_and_access(self):
        d=self.d
        self.assertEqual(d['frame']['support'],[0,-1,0])
        for q in [(0,-1,0),(0,-1,2)]:
            tile=self.apron['palette'][self.apron_blocks[q]]
            self.assertEqual((tile['id'],tile['meta']),('chisel:factory',14))
        self.assertEqual(d['replace'],[[0,-1,2,'chisel:factory@14']])
        self.assertEqual(d['frame']['face'],'east')
        self.assertEqual(d['frame']['state'],'installed')
        keep=set(map(tuple,d['service_clearance']))|{(1,-1,k) for k in (0,1,2)}
        planned={tuple(r[:3]) for r in d['blocks']}
        self.assertTrue(keep.isdisjoint(planned))
        self.assertTrue(set(self.built).isdisjoint(keep))
        self.assertEqual(planned,{tuple(r[:3]) for r in self.line['blocks'] if r[-1]=='aisle'})
        for x,y,z,key,role in d['blocks']:
            tile=self.line['palette'][self.built[x,y,z]]
            self.assertEqual(key,tile['id']+'@'+str(tile['meta']))
        self.assertEqual(len(self.built),11)
        self.assertEqual(d['ports'][1]['signal'],'ignore')
        self.assertEqual(d['connections_bottom_up'],[['up','east'],['down','up'],['down','up'],['down','north']])
        self.assertEqual([(t['input'],t['cobble'],t['stone_before'],t['stone_after']) for t in d['tests']],
                         [('aisle',8,0,8),('roof',8,8,16)])
        self.assertEqual(planned.intersection(self.apron_blocks),{(0,-1,2)})
        self.assertEqual('Built',d['status'])
        svg=ElementTree.parse(ROOT/'stone-line/aisle.svg')
        self.assertIn('BOTH TESTED',list(svg.getroot().itertext()))

    def test_forge_utilities(self):
        p=self.d['transposer']
        for a,b in zip(p['path'],p['path'][1:]):
            self.assertEqual(sum(abs(i-j) for i,j in zip(a,b)),1)
        self.assertGreater(p['limit_fe_tick'],p['observed_fe_tick'])
        c=self.d['creosote']
        self.assertFalse(c['extract']['round_robin'])
        self.assertEqual(c['insert']['down'],dict(to='tank',priority=1))
        self.assertEqual(c['insert']['up'],dict(to='trash',priority=0))
        self.assertEqual(c['tank_test_mb'],1000)
        self.assertTrue(c['overflow_tested'])
        t=c['overflow_run']
        self.assertEqual(t['oven_buffers_mb'],[0,0])
        self.assertEqual(t['last_oven'],'north')
        self.assertEqual(t['cycles']*t['mb_per_coal'],t['produced_mb'])
        self.assertEqual(t['after_mb'],80000)
        self.assertEqual(t['before_mb']+t['produced_mb']-t['after_mb'],t['overflow_mb'])
        self.assertEqual(t['overflow_mb'],254)
        self.assertEqual(self.d['conduit_trial'],dict(cobble=8,stone=8))
