"""Test the walking route from the overlook through all three frames."""
from pathlib import Path
import json
import unittest

def plan(key):
    return json.loads((Path(__file__).parent / key / 'plan.json').read_text())

class CedarSpan(unittest.TestCase):
    def setUp(self):
        self.p = plan('cedar-span')
        self.blocks = {(x,y,z):k for x,y,z,k,_ in self.p['blocks']}
        self.cx = -26
        self.floor = {(x,z) for x,y,z in self.blocks if y == 0}
        self.lanes = {(x,z) for x,z in self.floor if (x,1,z) not in self.blocks}

    def test_sill(self):
        prior = plan('aster-iris')
        self.assertEqual(prior['anchor'],self.p['anchor'])
        deck = {(x,y,z):k for x,y,z,k,_ in prior['blocks']}
        self.assertTrue(set(deck).isdisjoint(self.blocks))
        for x in range(self.cx-2,self.cx+3):
            self.assertIn((x,0,-5),deck)
            self.assertIn((x,0,-6),self.blocks)
        removed = {(x,y,z):k for x,y,z,k,_ in self.p['changes']}
        self.assertEqual(set(removed),{(self.cx+i,1,-5) for i in (-1,0,1)})
        for q,k in removed.items():
            self.assertNotIn(q,deck)
            self.assertIn(k, ("M", "S"))
            self.assertIn((q[0], -6), self.lanes)

    def test_clearance_and_edges(self):
        self.assertEqual(len(self.blocks),162)
        self.assertEqual(len(set(self.blocks.values())),5)
        self.assertEqual(self.lanes,{(self.cx+i,z) for i in (-1,0,1) for z in range(-22,-5)})
        for x,z in self.lanes:
            for y in (1,2,3):
                self.assertNotIn((x,y,z),self.blocks)
        for z in range(-22,-5):
            for dx in (-2,2):
                self.assertIn((self.cx+dx,1,z),self.blocks)
                self.assertNotEqual(self.blocks[self.cx+dx,1,z],'H')
            self.assertEqual(self.blocks[self.cx,0,z],'W')

    def test_frames(self):
        for z in (-8,-14,-20):
            self.assertEqual(''.join(self.blocks[self.cx+i,4,z] for i in range(-2,3)),'PWLWP')
            for i in (-2,2):
                self.assertEqual(''.join(self.blocks[self.cx+i,y,z] for y in range(1,5)),'WPWP')
        lights = [q for q,k in self.blocks.items() if k=='L']
        self.assertEqual(len(lights),8)
        for x,z in self.lanes:
            self.assertLessEqual(min(abs(x-u)+abs(y-1)+abs(z-v)for u,y,v in lights),5)
