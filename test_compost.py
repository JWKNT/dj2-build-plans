import json
from pathlib import Path
import unittest
from itertools import pairwise

base = Path(__file__).parent / 'hub-service-walk' / 'farming'
plan = json.loads((base / 'compost.json').read_text())
ranch = json.loads((base / 'ranch-detail.json').read_text())


def contiguous(path):
    return all(sum(abs(a-b) for a,b in zip(p,q)) == 1 for p,q in pairwise(path))


class CompostCourt(unittest.TestCase):
    def test_herd(self):
        x, h, z = plan['column'][0]['at']
        self.assertEqual(plan['origin'], ranch['origin'])
        self.assertEqual(ranch['layers']['0'][z-26][x-12], 'S')
        self.assertIn(ranch['layers']['-1'][z-26][x-12], 'BU')
        self.assertEqual(plan['adult_cells'], [[i,0,28] for i in (15,16,17)])
        for east,height,south in plan['adult_cells']:
            self.assertEqual(height,h+1)
            self.assertEqual(max(abs(x-east),abs(z-south)),1)
            self.assertEqual(ranch['layers']['-1'][south-26][east-12], 'B')

    def test_column(self):
        cells=[v['at'] for v in plan['column']]
        self.assertEqual(cells,[[16,h,29] for h in range(-1,-7,-1)])
        self.assertEqual(plan['column'][3]['facing'],'down')
        self.assertEqual(plan['column'][4]['lock'],'industrialforegoing:fertilizer@0')
        self.assertEqual(plan['column'][1]['extract'],'up')
        self.assertEqual(plan['column'][1]['insert'],'down')

    def test_branch(self):
        path=plan['basic_universal_cables']
        bundle=plan['column'][1]['at']
        self.assertTrue(contiguous([plan['source']]+path+[bundle]))
        self.assertEqual(len(path),20)
        self.assertEqual(len(set(map(tuple,path))),20)
        self.assertTrue(all(pos not in path for pos in plan['keep_clear']))
        self.assertTrue(all(v['at'] not in path for v in plan['column']))
        for x,h,z in path:
            if 12<=x<=20 and 26<=z<=34 and h>=-2:
                self.assertEqual(ranch['layers'][str(h)][z-26][x-12],'+')

    def test_sides(self):
        self.assertEqual(len(plan['sides']),8)
        sides={tuple(v['at']):v['block'] for v in plan['sides']}
        for h in range(-5,-1):
            self.assertEqual(sides[15,h,29],sides[17,h,29])
        for x in [15,17]:
            self.assertEqual(ranch['layers']['-2'][3][x-12],'G')
            self.assertEqual(ranch['layers']['-1'][3][x-12],'L')
        self.assertEqual(ranch['layers']['-2'][3][4],'J')

    def test_return(self):
        pickup=plan['return']
        ball=json.loads((base/'slime-collector.json').read_text())['return']
        chain=pickup['chain']
        self.assertEqual(pickup['item'],ball['item'])
        self.assertEqual(len(chain),8)
        self.assertEqual(len(set(map(tuple,chain))),len(chain))
        self.assertTrue(contiguous([plan['column'][4]['at']]+chain+[pickup['tee']]))
        self.assertIn(pickup['tee'],ball['chain'])
        self.assertEqual(pickup['servo']['at'],chain[0])
        self.assertEqual(chain[0],[16,-5,30])
        self.assertEqual(pickup['servo']['face'],'north')
        taken=ball['chain']+plan['basic_universal_cables']+plan['keep_clear']
        taken.extend(v['at'] for v in plan['column']+plan['sides'])
        self.assertFalse(any(q in taken for q in chain))
        for q in chain:
            for machine in plan['column'][:4]:
                self.assertFalse(contiguous([q,machine['at']]))
        self.assertTrue(contiguous([pickup['drawer'],pickup['inlet']]))
        self.assertNotEqual(pickup['drawer'],ball['drawer'])
        self.assertTrue(pickup['lock'])
        self.assertFalse(pickup['void'])
        self.assertEqual(pickup['whitelist'],[plan['column'][4]['lock']])
