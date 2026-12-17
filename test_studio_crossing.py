from collections import Counter
import json
from pathlib import Path
import unittest


class StudioCrossing(unittest.TestCase):
    def test_studio(self):
        plan = json.loads((Path(__file__).parent/'studio-skylight'/'plan.json').read_text())
        floor = {(x,z): c for x,y,z,c,p in plan['blocks'] if y==0}
        self.assertEqual(Counter(floor.values()),dict(G=16,C=5,B=4))
        self.assertEqual(set(floor),{(x,z) for x in range(-2,3) for z in range(-2,3)})
        ends = {(x,z) for x,y,z,c,p in plan['blocks'] if y==1 and c=='P'}
        cuts = {(x,z) for x,y,z,c,p in plan['changes'] if y==1 and c=='S'}
        self.assertEqual(len(ends),8)
        self.assertEqual(len(cuts),20)
        self.assertTrue(ends<=cuts)
        for i in range(-2,3):
            for q in ((i,3),(i,-3),(-3,i),(3,i)):
                self.assertIn(q, ends if abs(i)==2 else cuts-ends)
        lights = {(x,z) for x,y,z,c,p in plan['blocks'] if y==1 and c=='L'}
        self.assertEqual(lights,{(-3,3),(3,3),(-3,-3),(3,-3)})
        for x,z in lights:
            self.assertEqual(sum(abs(x-u)+abs(z-v)==1 for u,v in ends),2)
        self.assertEqual(len(plan['blocks']),37)
        self.assertEqual(plan['palette']['P']['properties'],{'variant':'prismarine_bricks'})
        self.assertEqual(plan['palette']['L']['id'],'chisel:glowstone1')
        removed = {(x,z) for x,y,z,c,p in plan['changes'] if y==2 and c=='R'}
        self.assertEqual(removed,{(-2,3),(2,3)})
        self.assertTrue(removed <= ends)
        torch = plan['palette']['R']
        self.assertEqual((torch['id'],torch['meta'],torch['properties']),('minecraft:torch',5,{'facing':'up'}))
