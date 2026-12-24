import json
import unittest
from collections import Counter
from pathlib import Path
import xml.etree.ElementTree as xml

class WestForgeWalk(unittest.TestCase):
    def test_clearance(self):
        root = Path(__file__).parent/'hub-service-walk'
        base = json.loads((root/'plan.json').read_text())
        west = root/'forge-crossing-west'
        plan = json.loads((west/'plan.json').read_text())
        self.assertEqual(plan['anchor'],base['anchor'])
        old = {tuple(r[:3]):r[3] for r in base['blocks']}
        new = {tuple(r[:3]):r[3] for r in plan['blocks']}
        self.assertEqual(len(new),61)
        self.assertFalse(new.keys() & old.keys())
        self.assertEqual(Counter(new.values()),{'S':8,'B':24,'L':4,'G':25})
        for x,y,z,k,_ in plan['changes']:
            self.assertEqual(old.pop((x,y,z)),k)
        built = old | new
        for x in range(-8,4):
            for y in (-5,-4):
                self.assertNotIn((x,y,19),built)
            self.assertIn((x,-6,19),built)
            for z in (18,20):
                self.assertIn((x,-5,z),built)
                self.assertIn((x,-6,z),built)
        self.assertEqual(new[-9,-5,19],'G')
        self.assertEqual(sorted(q[0] for q,k in new.items() if k=='L'),[-9,-6,-3,0])
        if plan['status']=='Built':
            self.assertEqual(len(plan['lightWestToEast']),12)
            self.assertGreaterEqual(min(plan['lightWestToEast']),8)
        xml.parse(west/'crossing.svg')
