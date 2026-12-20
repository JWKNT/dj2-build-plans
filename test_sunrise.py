"""Check the sunrise window against the standing frame and tower approach."""
from collections import Counter
import hashlib
import unittest
from xml.etree import ElementTree

from test_service_hatch import SITE, read
from test_tower_windows import structure


class Sunrise(unittest.TestCase):
    def setUp(self):
        self.plan = read("sunrise.json")
        self.blocks = {tuple(r[:3]): r[3] for r in self.plan["blocks"]}

    def test_outline(self):
        frame = read(self.plan["base"])
        self.assertEqual(frame["anchor"], self.plan["anchor"])
        self.assertEqual(frame["axes"], self.plan["axes"])
        old = {tuple(r[:3]) for r in frame["blocks"]}
        self.assertEqual(len(old), 22)
        self.assertEqual(len(self.blocks), 38)
        self.assertFalse(old & self.blocks.keys())
        support = old | {(84, 1, s) for s in range(-4, 5)}
        for x, h, s, c, _ in self.plan["blocks"]:
            self.assertEqual(self.blocks[x,h,-s], c)
            self.assertIn((x,h-1,s), support)
            support.add((x,h,s))
        self.assertEqual(support, {(84, h, s) for s in range(-4, 5)
                                   for h in range(1, 10-max(abs(s)-1,0))})
        self.assertEqual([self.blocks[84,2,j] for j in range(-3,4)], list('ATOLOTA'))
        self.assertEqual(Counter(self.blocks.values()), dict(A=8,D=8,T=7,O=2,L=2,B=2,E=6,S=3))
        for name in ("plan", "hatch-gable", "hatch-arcade", "farm-directory", "skylight", "spiral"):
            self.assertFalse(self.blocks.keys() & {tuple(r[:3]) for r in read(name+".json")["blocks"]})

    def test_lighting(self):
        crown = {(84, 10-max(abs(s)-1,0), s) for s in range(-4,5)}
        road = {(x, 1, s) for x in range(81,84) for s in range(-3,4)} - {(83,1,0)}
        for key, targets in (("roof_light",crown),("road_light",road)):
            self.assertEqual({(x,h,s) for x,h,s,n in self.plan[key] if 8 <= n <= 15}, targets)
            self.assertEqual(len(self.plan[key]), len(targets))

    def test_export(self):
        p=self.plan
        self.assertEqual(Counter(p["palette"][c]["item"] for c in self.blocks.values()),p["inventory"])
        f=SITE/"sunrise.nbt"
        self.assertEqual(hashlib.sha256(f.read_bytes()).hexdigest(),p["sha256"])
        nbt=structure(f)
        self.assertEqual(nbt["size"], [1,8,7])
        self.assertEqual(len(nbt["blocks"]), 38)
        for row, block in zip(p["blocks"],nbt["blocks"]):
            self.assertEqual([x+y for x,y in zip(p["bounds"][0],block["pos"])],row[:3])
            spec=p["palette"][row[3]]
            self.assertEqual(nbt["palette"][block["state"]],{"Name":spec["id"],"Properties":spec["properties"]})
        ElementTree.parse(SITE/"sunrise.svg")
