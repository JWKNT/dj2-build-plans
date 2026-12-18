"""Verify the east guard at the lower turn of the harvest stairs."""
import json
from pathlib import Path
import unittest


class HarvestSwitchback(unittest.TestCase):
    def setUp(self):
        d = Path(__file__).parent / 'harvest-switchback'
        self.plan = json.loads((d / 'plan.json').read_text())
        self.grid = {(x,y,z): c for x,y,z,c,_ in self.plan['blocks']}

    def test_east_return(self):
        self.assertEqual(len(self.grid), len(self.plan['blocks']))
        self.assertEqual(self.plan['palette']['B']['meta'], 11)
        self.assertEqual(self.plan['palette']['S']['meta'], 15)
        for z,top in enumerate((-4,-3,-3,-3), start=1):
            self.assertEqual(self.grid[4,-5,z], 'B')
            for h in range(-4,top+1):
                self.assertEqual(self.grid[4,h,z], 'S')

    def test_both_lanes(self):
        for x in (2,3):
            for z,h in enumerate((-6,-5,-5,-5), start=1):
                self.assertEqual(self.grid[x,h,z], {1:'K', 2:'U'}.get(z,'M'))
                for rise in range(1,4):
                    self.assertNotIn((x,h+rise,z), self.grid)
