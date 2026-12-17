from collections import Counter
import json
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET


class Garden(unittest.TestCase):
    def test_beds(self):
        folder = Path(__file__).parent / 'library-loggia'
        ET.parse(folder / 'sunflowers.svg')
        plan = json.loads((folder / 'sunflowers.json').read_text())
        blocks = {(x,y,z): c for x,y,z,c in plan['blocks']}
        self.assertEqual(len(blocks),len(plan['blocks']))
        self.assertEqual(Counter(blocks.values()), dict(H=8, C=8, W=16, T=4, F=8, U=8, L=4))
        for (x,y,z), c in blocks.items():
            self.assertEqual(blocks[-5-x,y,z], c)
            self.assertEqual(blocks[x,y,-z], c)
            self.assertTrue(1 <= abs(z) <= 4)
            if c == 'F':
                self.assertEqual(blocks[x,y-1,z], 'H')
                self.assertEqual(blocks[x,y+1,z], 'U')
            if c == 'C':
                step = -1 if z > 0 else 1
                self.assertIn(blocks[x,y,z+step], 'TC')
                self.assertEqual(blocks[x,y,z//abs(z)], 'T')
        for x,y,z in plan['feedAccess']:
            self.assertNotIn((x,y,z),blocks)
            self.assertNotIn((x,y+1,z),blocks)
        if plan['status']=='Built':
            self.assertEqual(plan['positions'],495)
            self.assertEqual(plan['drawer'],[-7,1,0,'east'])
            self.assertEqual(plan['drawerPositionsChecked'],60)
            cap = {(x,y,z): c for x,y,z,c,old in plan['drawerCap']}
            self.assertEqual(cap,{(-7,3,0):'W',(-7,2,-1):'W',(-7,2,0):'W',(-7,2,1):'W'})
            self.assertEqual(len(plan['floorLight']),58)
            self.assertTrue(all(8<=l<=15 for x,y,z,l in plan['floorLight']))
            lit = {(x,y,z) for x,y,z,l in plan['floorLight']}
            self.assertTrue(all(tuple(q) in lit for q in plan['feedAccess']))
