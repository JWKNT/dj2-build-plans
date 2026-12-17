import json
from collections import Counter
from pathlib import Path
import unittest

lib = Path(__file__).parent / 'library-loggia'

class LibraryOffering(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((lib/'offering.json').read_text())

    def test_position(self):
        frame = json.loads((lib/'plan.json').read_text())
        self.assertEqual(self.plan['anchor'],frame['anchor'])
        self.assertEqual(self.plan['axes'],frame['axes'])
        existing = {tuple(row[:3]):row[3] for row in frame['blocks']}
        self.assertEqual(existing[-8,2,3],'E')
        self.assertEqual(self.plan['altar'],[-8,1,2])
        self.assertEqual(self.plan['clear'],[[-8,2,2],[-8,3,2]])
        for point in self.plan['clear']+[self.plan['altar']]:
            self.assertNotIn(tuple(point),existing)
        aisle = self.plan['verified']['crossing']
        self.assertEqual({(x,y,z) for x,y,z,l in aisle},
                         {(x,1,z) for x in range(-12,-3) for z in range(-2,2)})
        self.assertTrue(all(l>=8 for x,y,z,l in aisle))

    def test_transfer(self):
        left,star,right=self.plan['panels']
        self.assertEqual(left['rows'],right['rows'])
        self.assertEqual([a['at'] for a in (left,star,right)],
                         [[-7,1,2],[-8,2,3],[-9,1,2]])
        for a in (left,star,right):
            self.assertEqual(len(a['rows']),16)
            self.assertTrue(all(len(r)==16 for r in a['rows']))
            self.assertEqual(a['depth'],0 if a==star else 15)
            expected={'L':64,'E':192} if a==star else {'E':32,'L':16,'.':208}
            self.assertEqual(Counter(''.join(a['rows'])),expected)
