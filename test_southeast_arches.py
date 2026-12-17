"""The counter supplies a sill block shared with the southeast arches."""
import json
import unittest
from collections import Counter
from pathlib import Path

base = Path(__file__).parent / "me-hub"

def source(name):
    return json.loads((base / (name + ".json")).read_text())

class SoutheastArches(unittest.TestCase):
    def setUp(self):
        self.plan = source("southeast-arches")
        self.tiles = {(x,h,z):k for x,h,z,k,_ in self.plan["blocks"]}

    def test_mirrored_frames(self):
        north = source("northeast-arches")
        expected = {(x,h,-z):k for x,h,z,k,_ in north["blocks"] if z != -16}
        self.assertEqual(expected.pop((16,2,4)), "S")
        self.assertEqual(expected, self.tiles)
        self.assertEqual(Counter(self.tiles.values()), {"S":11,"E":12,"L":4})
        self.assertEqual(len(self.plan["blocks"]), 27)

    def test_sightlines_and_backing(self):
        hall = source("plan")
        self.assertEqual(hall["anchor"], self.plan["anchor"])
        self.assertEqual(hall["axes"], self.plan["axes"])
        frame = {tuple(row[:3]) for row in hall["blocks"]}
        counter = source("east-counter")
        backing = [row for row in counter["blocks"] if row[0] == 16]
        self.assertEqual(self.plan["preserve_counter"],backing)
        protected = frame | {tuple(row[:3]) for row in counter["blocks"]}
        openings = set(map(tuple,self.plan["keep_clear"]))
        self.assertEqual(len(openings),49)
        self.assertTrue(openings.isdisjoint(self.tiles))
        self.assertTrue(protected.isdisjoint(openings | self.tiles.keys()))
        bays = {(x,h,z) for b in self.plan["bays"] for x,z in b["columns"] for h in range(2,7)}
        self.assertEqual(bays,openings | self.tiles.keys() | {tuple(r[:3]) for r in backing})
        self.assertTrue(all(p in openings for p in bays if p[1]==4))

    def test_aisle(self):
        from math import dist
        path = self.plan["verified"]["aisle"]
        self.assertEqual(len(path),18)
        self.assertEqual(path[-1][:3],[13,1,4])
        self.assertTrue(all(dist(a[:3], b[:3]) == 1 for a,b in zip(path,path[1:])))
        for x,y,z,level in path:
            self.assertGreaterEqual(level,8)
            self.assertNotIn((x,y,z), self.tiles)
            self.assertNotIn((x,y+1,z), self.tiles)
            self.assertNotEqual((x,z), (13,7))
