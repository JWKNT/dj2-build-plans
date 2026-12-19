import json
import unittest
from collections import Counter
from pathlib import Path


class NetherLanding(unittest.TestCase):
    def test_clearance_and_lights(self):
        root = Path(__file__).parent / 'harbour-of-doors'
        court = json.loads((root / 'plan.json').read_text())
        plan = json.loads((root / 'nether-landing/plan.json').read_text())
        self.assertEqual(plan['anchor'], court['anchor'])
        cells = {(x,y,z): c for x,y,z,c,_ in plan['blocks']}
        self.assertEqual(len(cells), len(plan['blocks']))
        self.assertEqual(Counter(cells.values()), dict(L=6, C=3, R=3))
        self.assertEqual({p for p,c in cells.items() if c == 'L'},
                         {(6,0,-1), (6,0,1), (4,0,0),
                          (7,6,-4), (7,6,4), (7,8,0)})
        for z in (-1,0,1):
            self.assertEqual(cells[4,1,z], 'R')
            self.assertEqual(cells[4,0,z], 'L' if not z else 'C')
        self.assertEqual(cells[6,0,2], 'C')
        self.assertNotIn((6,0,0), cells)
        for x,y,z in cells:
            self.assertLess(x, 8)
            self.assertGreaterEqual(y, 0)
            self.assertFalse(x in (5,6) and 1 <= y <= 3)
