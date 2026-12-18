from collections import Counter
from pathlib import Path
import json
import unittest

class PressBalcony(unittest.TestCase):
    def test_passage_and_edge(self):
        d = json.loads((Path(__file__).resolve().parent/'press-balcony/plan.json').read_text())
        g = {tuple(r[:3]):r[3] for r in d['blocks']}
        self.assertEqual(len(g), len(d['blocks']))
        self.assertEqual(Counter(g.values()), dict(G=13, L=3, B=24, S=17))
        self.assertEqual({tuple(r[:3]) for r in d['changes']}, {(-1,1,0),(0,1,0)})
        for z in range(-10,0):
            self.assertEqual(g[-2,0,z], 'B')
            self.assertEqual(g[1,0,z], 'B')
            self.assertEqual(g[-1,0,z], 'S')
            self.assertEqual(g[0,0,z], 'L' if z in (-9,-6,-3) else 'S')
            self.assertIn((-2,1,z),g)
            if z != -10:
                for x in (-1,0):
                    for y in (1,2):
                        self.assertNotIn((x,y,z),g)
        for x in range(-1,2):
            self.assertEqual(g[x,1,-10], 'G')
