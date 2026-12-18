"""Check the walk between the two planters against the actual survey."""
from collections import Counter
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent / 'north-court'


class NorthCourt(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((HERE / 'plan.json').read_text())
        self.path = json.loads((HERE / 'path.json').read_text())
        self.cells = {tuple(b[:3]): b[3] for b in self.plan['blocks']}

    def test_beds(self):
        self.assertEqual(len(self.cells), 35)
        self.assertEqual(Counter(self.cells.values()), dict(W=6, F=2, L=4, P=2, G=4, R=10, A=7))
        for (x,h,z), code in self.cells.items():
            self.assertEqual(self.cells[-12-x,h,z], code)
            self.assertEqual(self.cells[x,h,-30-z], code)
        for x in (-8,-4):
            self.assertEqual([self.cells[x,4,z] for z in range(-17,-12)], list('LWWWL'))
            self.assertEqual([self.cells[x,5,z] for z in range(-16,-13)], list('GFG'))
            self.assertEqual(self.cells[x,6,-15], 'P')
        self.assertEqual(self.plan['palette']['G']['properties']['decayable'], 'false')
        self.assertEqual(sorted(self.path['pots']), [[x,6,-15,'minecraft:sapling@0'] for x in (-8,-4)])

    def test_paving(self):
        path = {tuple(p[:3]):p[3] for p in self.path['route']}
        self.assertEqual(set(path), {(x,4,z) for x in (-7,-6,-5) for z in range(-19,-10)})
        self.assertFalse(set(self.cells) & {(x,h,z) for x,_,z in path for h in (4,5,6)})
        self.assertGreaterEqual(min(path.values()), 8)
        floor = [''.join(self.cells.get((x,3,z),'.') for x in (-7,-6,-5)) for z in range(-18,-11)]
        self.assertEqual(floor, ['R.R','AAA','R.R','RAR','R.R','AAA','R.R'])
        self.assertEqual(self.path['anchor'], self.plan['anchor'])
        data = json.loads((HERE / 'coverage.json').read_text())
        self.assertEqual(data['anchor'], self.plan['anchor'])
        self.assertEqual(len({tuple(p[:3]) for p in data['samples']}),len(data['samples']))
        self.assertGreaterEqual(len(data['samples']), 50)
        self.assertLess(min(p[3] for p in data['samples']), 8)
        self.assertGreaterEqual(min(p[4] for p in data['samples']), 8)
