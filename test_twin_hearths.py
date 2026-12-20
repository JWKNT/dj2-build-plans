from collections import Counter
from pathlib import Path
import json
import unittest

class TwinHearths(unittest.TestCase):
    def test_fit(self):
        base = Path(__file__).parent / 'hub-east-link/lantern-crossing'
        walk = json.loads((base / 'plan.json').read_text())
        plan = json.loads((base / 'twin-hearths/plan.json').read_text())
        self.assertEqual(plan['anchor'], walk['anchor'])
        g = {(x,y,z):c for x,y,z,c,_ in plan['blocks']}
        self.assertEqual(len(g),len(plan['blocks']))
        self.assertEqual(Counter(g.values()), dict(B=8, G=12, M=6, N=6, P=2))
        self.assertFalse(set(g) & {tuple(r[:3]) for r in walk['blocks']})
        self.assertTrue(all(abs(z)>1 and y>0 for x,y,z in g))
        for t in (-1,1):
            for x in range(17,20):
                self.assertEqual(g[x,1,3*t], 'N')
                self.assertNotIn((x,2,3*t),g)
                self.assertEqual(g[x,3,3*t], 'M')
                self.assertEqual(g[x,2,2*t], 'G')
                self.assertEqual(g[x,2,4*t], 'G')
            self.assertEqual(g[20,2,3*t],'P')

    def test_grid_bench(self):
        walk = Path(__file__).parent / 'hub-east-link/lantern-crossing'
        hearths = walk / 'twin-hearths'
        bench = json.loads((hearths / 'grid-bench.json').read_text())
        pieces = {(x,y,z): letter for x,y,z,letter,_ in bench['blocks']}
        self.assertEqual(len(pieces), len(bench['blocks']))
        for parent in (walk, hearths):
            other = json.loads((parent / 'plan.json').read_text())
            self.assertEqual(bench['anchor'], other['anchor'])
            self.assertFalse(set(pieces) & {tuple(row[:3]) for row in other['blocks']})
        self.assertEqual(Counter(bench['palette'][k] for k in pieces.values()), bench['inventory'])
        self.assertEqual(pieces[22,1,3], 'R')
        self.assertEqual(pieces[23,1,3], 'M')
        self.assertEqual(bench['palette']['M'], 'extrautils2:passivegenerator@7')
        self.assertEqual(bench['properties']['M']['generatortype'], 'player_wind_up')
        self.assertEqual(bench['palette']['R'], 'extrautils2:resonator@0')
        self.assertCountEqual(bench['moved_from'], [[13,1,-9,'R'],[14,1,-8,'M']])
        for y, row in enumerate(('DGGD','SGGS','DSSD'), 2):
            self.assertEqual(''.join(pieces[x,y,4] for x in range(21,25)), row)
        self.assertEqual(len(pieces), 14)
        self.assertEqual({(x,y,z) for x,y,z,_ in bench['access_light']},
                         {(x,1,z) for x in range(21,25) for z in range(-1,3)})
        for x,y,z,light in bench['access_light']:
            self.assertGreaterEqual(light, 8)
            for h in range(1,4):
                self.assertNotIn((x,h,z), pieces)
