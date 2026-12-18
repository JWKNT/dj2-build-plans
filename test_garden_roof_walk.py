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

    def test_finished_roof(self):
        folder = Path(__file__).resolve().parent/'garden-roof-walk'
        plan = json.loads((folder/'plan.json').read_text())
        survey = json.loads((folder/'survey.json').read_text())
        self.assertEqual(survey['anchor'], plan['anchor'])
        self.assertEqual(survey['axes'], plan['axes'])
        lights = {tuple(row[:3]): row[3] for row in survey['light']}
        self.assertEqual(len(lights), len(survey['light']))
        self.assertEqual(len(lights), 59)
        self.assertGreaterEqual(min(lights.values()), 8)
        self.assertLessEqual(max(lights.values()), 15)
        self.assertFalse(set(lights) & {tuple(r[:3]) for r in plan['blocks']})
        self.assertEqual(survey['finish'], 'chisel:cobblestone')
        self.assertEqual(len(survey['carving']), 9)
        self.assertEqual({tuple(r) for r in survey['carving']},
                         {(3,6,z,7,5) for z in (5,10,15)} |
                         {(3,6,z,7,6) for z in (2,3,7,8,12,13)})
