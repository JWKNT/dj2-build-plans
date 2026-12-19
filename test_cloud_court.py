"""Overlay the ridge floor on the end of the bridge."""
import unittest
from collections import Counter
from test_lantern_crossing import load


class CloudCourt(unittest.TestCase):
    def test_floor(self):
        plan = load("aster-foundry/cloud-court")
        bridge = load("aster-foundry/cloud-walk")
        self.assertEqual(plan["anchor"], bridge["anchor"])
        floor = {(x-23, -20-z): c for x,y,z,c,_ in plan["blocks"] if y==0}
        self.assertEqual(set(floor), {(i,j) for i in range(-6,7) for j in range(-6,7)
                                     if abs(i)+abs(j)<=9})
        self.assertEqual(Counter(floor.values()), Counter(F=83,H=32,Q=22,A=8))
        bridge_blocks = {tuple(row[:3]) for row in bridge["blocks"]}
        self.assertFalse(bridge_blocks.intersection(tuple(r[:3]) for r in plan["blocks"]))
        for i in range(-1,2):
            self.assertEqual(floor[i,-6], "F")
            self.assertIn((23+i,0,-13), bridge_blocks)
        self.assertEqual({tuple(r[:4]) for r in plan["changes"]},
                         {(21,0,z,"G") for z in range(-19,-13)})
        lamps = [p for p,c in floor.items() if c=="A"]
        for (i,j),code in floor.items():
            self.assertEqual(floor[-i,j],code)
            if code == "A":
                self.assertEqual(floor[-j,i],"A")
            self.assertLessEqual(min(abs(i-u)+abs(j-v) for u,v in lamps), 6)

    def test_architecture(self):
        import json
        from pathlib import Path
        from xml.etree import ElementTree
        root = Path(__file__).parent/"aster-foundry"/"cloud-court"
        plan = load("aster-foundry/cloud-court")
        stations = json.loads((root/"stations.json").read_text())
        self.assertEqual(stations["anchor"], plan["anchor"])
        for view in ("front", "court"):
            ElementTree.parse(root/(view+".svg"))
        d = {(x,y,z): c for x,y,z,c,_ in plan["blocks"]}
        self.assertEqual(len(d), len(plan["blocks"]))
        self.assertEqual(Counter(d.values()), Counter(F=133,H=32,Q=66,A=13,B=1))
        self.assertEqual(d[23,5,-26], "B")
        for x,y,z in d:
            self.assertEqual(d[46-x,y,z], d[x,y,z])
            self.assertIn((x,0,z),d)
        for x in range(22,25):
            for z in range(-24,-13):
                for y in (1,2,3):
                    self.assertNotIn((x,y,z),d)
        for station in stations["stations"]:
            x,y,z = station["offset"]
            self.assertNotIn((x,y,z),d)
            self.assertIn((x,y-1,z),d)
            self.assertEqual(d[x+(23-x)//5,y-1,z+(-20-z)//5],"A")
