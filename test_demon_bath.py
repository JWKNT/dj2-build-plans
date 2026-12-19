from collections import Counter
import json
from pathlib import Path
import unittest


class FoundryBath(unittest.TestCase):
    def test_shell(self):
        b = Path(__file__).parent / 'aster-foundry'
        floor = json.loads((b / 'plan.json').read_text())
        d = json.loads((b / 'demon-bath/plan.json').read_text())
        self.assertEqual(floor['anchor'], d['anchor'])
        g = {(x,y,z):c for x,y,z,c,_ in d['blocks']}
        self.assertEqual(len(g), len(d['blocks']))
        self.assertEqual(Counter(g.values()), dict(B=4, C=8, F=5, K=4))
        self.assertEqual({q for q,c in g.items() if c == 'B'},
                         {(43,1,-4), (43,1,-6), (42,1,-5), (44,1,-5)})
        self.assertEqual(g[43,0,-5], 'C')
        self.assertEqual({q for q,c in g.items() if c == 'F'},
                         {(x,2,-6) for x in (42,43,44)} | {(42,2,-5), (44,2,-5)})
        self.assertFalse({(43,1,-5),(43,2,-5),(43,2,-4)} & g.keys())
        self.assertEqual([r[:4] for r in d['changes']], [[43,1,-4,'E']])
        self.assertEqual({tuple(r[:3]) for r in floor['blocks']} & g.keys(), {(43,1,-4)})
        self.assertTrue(all(z<=-4 for x,y,z in g))
