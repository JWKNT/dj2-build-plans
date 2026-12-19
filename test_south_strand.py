import json
import unittest
from collections import Counter
from pathlib import Path


class SouthStrand(unittest.TestCase):
    def test_portal_clearance(self):
        root = Path(__file__).parent / 'harbour-of-doors'
        plan = json.loads((root / 'south-strand/plan.json').read_text())
        north = json.loads((root / 'north-beach/plan.json').read_text())
        self.assertEqual(plan['anchor'], north['anchor'])
        for c, block in plan['palette'].items():
            for field in ('id', 'meta', 'properties'):
                self.assertEqual(block[field], north['palette'][c][field])
        cells = {(x,y,z): c for x,y,z,c,_ in plan['blocks']}
        self.assertEqual(len(cells), len(plan['blocks']))
        self.assertEqual(Counter(cells.values()), dict(C=18, R=17, S=11, D=8, T=3))
        walk = {}
        for (x,y,z), c in cells.items():
            self.assertGreaterEqual(z, 6)
            self.assertGreaterEqual(x, 7 if z <= 10 else 6)
            if c == 'S':
                self.assertIn(cells[x,y-1,z], ('R', 'D'))
            if c == 'T':
                self.assertEqual(cells[x,y-1,z], 'C')
            elif (x,y+1,z) not in cells:
                walk[x,z] = y
        self.assertEqual(len(walk), 27)
        self.assertEqual(set(walk.values()), {-2, -1, 0})
        self.assertNotIn((6,-1,13), cells)
        walk[6,13] = -1  # Original sandstone step
        walk[6,10] = 0   # Existing timber corner
        reached = {(6,10)}
        for _ in range(len(walk)):
            reached |= {(a,b) for x,z in reached
                        for a,b in [(x+1,z), (x-1,z), (x,z+1), (x,z-1)]
                        if (a,b) in walk and abs(walk[x,z] - walk[a,b]) <= 1}
        self.assertEqual(reached, set(walk))
