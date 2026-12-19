import json
import unittest
from collections import Counter
from pathlib import Path


class AmberBend(unittest.TestCase):
    def test_shelf(self):
        root = Path(__file__).parent / 'harbour-of-doors/north-beach'
        beach = json.loads((root / 'plan.json').read_text())
        bend = json.loads((root / 'amber-bend/plan.json').read_text())
        self.assertEqual(beach['anchor'], bend['anchor'])
        cells = {(x,y,z): c for x,y,z,c,_ in bend['blocks']}
        self.assertEqual(len(cells), len(bend['blocks']))
        self.assertEqual(Counter(cells.values()), dict(C=13, R=11, D=11, S=10, L=2))
        for x,y,z,_,_ in beach['blocks']:
            for dy in range(3):
                self.assertNotIn((x,y+dy,z), cells)
        self.assertEqual({p for p,c in cells.items() if c == 'L'},
                         {(0,1,-11), (-1,2,-14)})
        walk = {}
        for (x,y,z), c in cells.items():
            if c == 'S':
                self.assertIn(cells[x,y-1,z], ('D','R'))
            if c == 'L':
                self.assertEqual(cells[x,y-1,z], 'C')
            if c in ('C','S') and (x,y+1,z) not in cells:
                walk[x,z] = y
        self.assertEqual(len(walk), 14)
        self.assertIn([-2,-1,-11,'S'], [b[:4] for b in beach['blocks']])
        walk[-2,-11] = -1
        visited = {(-2,-11)}
        for _ in range(len(walk)):
            visited |= {(u,v) for x,z in visited
                        for u,v in ((x-1,z),(x+1,z),(x,z-1),(x,z+1))
                        if (u,v) in walk and abs(walk[x,z]-walk[u,v]) <= 1}
        self.assertEqual(visited, set(walk))
