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
