import json
from pathlib import Path
import unittest


class GardenRoofWalk(unittest.TestCase):
    def test_route(self):
        root = Path(__file__).resolve().parent
        plan = json.loads((root/'garden-roof-walk/plan.json').read_text())
        garden = json.loads((root/'winter-gallery/plan.json').read_text())
        self.assertEqual(plan['anchor'],garden['anchor'])
        grid = {tuple(r[:3]):r[3] for r in plan['blocks']}
        self.assertEqual(len(grid),len(plan['blocks']))
        self.assertEqual({q for q,k in grid.items() if k=='N'},{(3,j,25-j) for j in range(6)})
        self.assertEqual({q for q,k in grid.items() if k=='E'},{(2,6,12),(2,6,13)})
        self.assertEqual({tuple(r[:3]) for r in plan['changes']},{(3,7,12),(3,7,13)})
        self.assertFalse(set(grid) & {tuple(r[:3]) for r in garden['blocks']})
        self.assertEqual(grid[3,5,19],'B')
        self.assertEqual(grid[3,2,21],'L')
        self.assertEqual(plan['palette']['G']['count'],45)
        for n in range(6):
            for h in range(1,4):
                self.assertNotIn((3,n+h,25-n),grid)
        for z in range(19,28):
            for h in (0,1):
                self.assertNotIn((4,h,z),grid)
        for z in range(3,26):
            self.assertIn((-1,6,z),grid)
            for x in (0,1):
                for h in range(6,9):
                    self.assertNotIn((x,h,z),grid)
