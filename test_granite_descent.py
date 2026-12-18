"""Three walking lanes on the north approach, from the balcony to the ridge."""
from pathlib import Path
import json
import unittest

def load(key):
    return json.loads((Path(__file__).parent / key / "plan.json").read_text())

class GraniteDescent(unittest.TestCase):
    def setUp(self):
        self.plan = load("granite-descent")
        self.bridge = load("cedar-span")
        self.tiles = {(x,y,z):k for x,y,z,k,_ in self.plan["blocks"]}

    def test_anchor_and_threshold(self):
        self.assertEqual(self.plan["anchor"], self.bridge["anchor"])
        span = {(x,y,z):k for x,y,z,k,_ in self.bridge["blocks"]}
        self.assertTrue(set(span).isdisjoint(self.tiles))
        removed = {(x,y,z) for x,y,z,_,_ in self.plan["changes"]}
        self.assertEqual(removed,{(x,1,-22) for x in range(-27,-24)})
        for x in range(-27,-24):
            self.assertNotIn((x,1,-22),span)
            self.assertIn((x,0,-22),span)
            self.assertEqual(self.tiles[x,0,-23],"S")

    def test_stairs(self):
        self.assertEqual(len(self.tiles),66)
        self.assertEqual(len(set(self.tiles.values())),5)
        self.assertEqual(self.plan["palette"]["S"]["properties"]["facing"],"south")
        for n in range(6):
            z = -23-n
            y = -min(3,n)
            for x in range(-27,-24):
                if n < 3:
                    self.assertEqual(self.tiles[x,y,z],"S")
                    self.assertIn((x,y-1,z),self.tiles)
                else:
                    self.assertIn(self.tiles[x,y,z],{"L","E","W"})
                for h in (1,2,3):
                    self.assertNotIn((x,y+h,z),self.tiles)
            for x in (-28,-24):
                self.assertIn((x,y+1,z),self.tiles)
        for x in (-28,-24):
            self.assertIn((x,-2,-29),self.tiles)
        for x in (-27,-26,-25):
            self.assertNotIn((x,-2,-29),self.tiles)

    def test_piers(self):
        for n,h in enumerate((-2,-5,-5,-5)):
            z = -23-n
            self.assertEqual(sorted(y for x,y,v in self.tiles if (x,v)==(-26,z) and self.tiles[x,y,v]=="A"),list(range(h,-n)))
