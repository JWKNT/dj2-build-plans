import json
import unittest
from collections import Counter
from pathlib import Path


class LampWall(unittest.TestCase):
    def test_wall_and_walk(self):
        root = Path(__file__).parent / 'harbour-of-doors/south-strand'
        strand = json.loads((root / 'plan.json').read_text())
        wall = json.loads((root / 'lamp-wall/plan.json').read_text())
        self.assertEqual(wall['anchor'], strand['anchor'])
        cells = {(x,y,z): c for x,y,z,c,_ in wall['blocks']}
        self.assertEqual(len(cells), len(wall['blocks']))
        self.assertEqual(Counter(cells.values()), dict(C=11, R=12, L=2))
        self.assertEqual({p for p,c in cells.items() if c == 'L'},
                         {(10,2,10), (10,0,14)})
        for (x,y,z), c in cells.items():
            self.assertTrue((x == 10 and 9 <= z <= 14)
                            or (z == 15 and x in (8,9)))
            if c == 'L':
                self.assertEqual(cells[x,y-1,z], 'C')
        self.assertNotIn((10,-3,9), cells)
        for x,y,z,_,_ in strand['blocks']:
            for dy in range(3):
                self.assertNotIn((x,y+dy,z), cells)
