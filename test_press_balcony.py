from collections import Counter
from pathlib import Path
import json
import unittest

class PressBalcony(unittest.TestCase):
    def test_passage_and_edge(self):
        d = json.loads((Path(__file__).resolve().parent/'press-balcony/plan.json').read_text())
        g = {tuple(r[:3]):r[3] for r in d['blocks']}
        self.assertEqual(len(g), len(d['blocks']))
        self.assertEqual(Counter(g.values()), dict(G=11, L=3, B=24, S=17))
        self.assertEqual({tuple(r[:3]) for r in d['changes']}, {(-1,1,0),(0,1,0)})
        for z in range(-10,0):
            self.assertEqual(g[-2,0,z], 'B')
            self.assertEqual(g[1,0,z], 'B')
            self.assertEqual(g[-1,0,z], 'S')
            self.assertEqual(g[0,0,z], 'L' if z in (-9,-6,-3) else 'S')
            self.assertIn((-2,1,z),g)
            for x in (-1,0):
                for y in (1,2):
                    self.assertNotIn((x,y,z),g)
        self.assertEqual(g[1,1,-10], 'G')

    def test_three_entrances(self):
        root = Path(__file__).resolve().parent
        def plan(name):
            return json.loads((root/name/'plan.json').read_text())
        walk = plan('wheel-walk')
        g = {tuple(r[:3]):r[3] for r in walk['blocks']}
        self.assertEqual(len(g),200)
        self.assertEqual(Counter(g.values()),dict(B=88,S=54,F=15,L=8,V=34,N=1))
        self.assertEqual(g[9,0,-17],'N')
        self.assertEqual(walk['palette']['N']['properties']['facing'],'north')
        old = {tuple(r[:3]) for r in plan('press-balcony')['blocks']}
        self.assertFalse(old.intersection(g))
        front = {tuple(r[:3]) for r in plan('wheel-front')['blocks']}
        for y in range(3):
            self.assertNotIn((-7,y,-6),front)
        light = json.loads((root/'wheel-walk/light.json').read_text())
        cells = {(x,z):level for x,y,z,level in light['positions'] if y == 1}
        self.assertEqual(len(cells),54)
        self.assertEqual((min(cells.values()),max(cells.values())),(11,14))
        for x,z in cells:
            self.assertIn(g[x,0,z],('S','L'))
            for y in range(1,4):
                self.assertNotIn((x,y,z),g)
        for x in (-1,0):
            for z in range(-21,-10):
                self.assertIn((x,z),cells)
        for z in (-21,-20):
            for x in range(-1,16):
                self.assertIn((x,z),cells)
        for z in (-19,-18):
            self.assertIn((9,z),cells)
