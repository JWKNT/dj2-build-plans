import json
from collections import Counter
from pathlib import Path
import unittest


class Bindery(unittest.TestCase):
    def test_service_walk(self):
        root = Path(__file__).parent / 'foundry-service-walk'
        aisle = json.loads((root/'plan.json').read_text())
        b = json.loads((root/'bindery/plan.json').read_text())
        e = json.loads((root/'bindery/equipment.json').read_text())
        self.assertEqual(aisle['anchor'], b['anchor'])
        self.assertEqual(e['anchor'], b['anchor'])
        shell = {(x,y,z):code for x,y,z,code,_ in b['blocks']}
        self.assertEqual(len(shell), len(b['blocks']))
        self.assertEqual(Counter(shell.values()), dict(R=15, B=22, S=10, L=4))
        old = {tuple(row[:3]): row[3] for row in aisle['blocks']}
        self.assertFalse(old.keys() & shell.keys())
        self.assertEqual([row[:4] for row in b['changes']], [[35,-5,2,'E']])
        self.assertEqual(old[35,-5,2], 'E')
        self.assertEqual({q for q in shell if q[1] == -6},
                         {(x,-6,z) for x in range(36,41) for z in range(5)})
        self.assertEqual({q for q,k in shell.items() if k == 'L'},
                         {(x,-6,z) for x in (37,39) for z in (1,3)})
        feed = [tuple(p) for p in [e['source'], *e['cable']['route'], e['machine']['position']]]
        self.assertEqual(feed[0], (38,-1,6))
        self.assertEqual(feed[-1], (38,-5,2))
        self.assertEqual(len(set(feed)), 9)
        self.assertFalse(set(feed) & (shell.keys() | old.keys()))
        for p,q in zip(feed,feed[1:]):
            self.assertEqual(sum(abs(a-b) for a,b in zip(p,q)), 1)
        for (x,y,z),k in shell.items():
            if k == 'R':
                self.assertEqual(max(abs(x-38),abs(z-2)), 2)
                self.assertIn(y, (-5,-4))
        approach = {(x,y,z) for x in range(36,40) for z in range(1,4)
                    for y in (-5,-4) if (x,z) != (38,2)}
        self.assertFalse(approach & (set(feed) | shell.keys()))
