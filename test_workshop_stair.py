import json
from pathlib import Path
import unittest


class WorkshopStair(unittest.TestCase):
    def test_clear_run(self):
        path = Path(__file__).resolve().parent/'workshop-stair'
        plan = json.loads((path/'plan.json').read_text())
        grid = {tuple(r[:3]):r[3] for r in plan['blocks']}
        self.assertEqual((len(grid),len(plan['blocks'])),(27,27))
        self.assertEqual({p for p,c in grid.items() if c=='S'},{(0,j,j) for j in range(6)})
        self.assertEqual(plan['palette']['S']['properties']['facing'],'south')
        for j in range(6):
            for h in range(1,4):
                self.assertNotIn((0,j+h,j),grid)
        self.assertEqual(grid[0,1,2],'L')
        self.assertEqual(grid[0,9,5],'D')
        self.assertEqual(sum(1 for v in grid.values() if v=='G'),10)
        self.assertEqual({tuple(row[:3]) for row in plan['changes']},{(0,5,z) for z in range(2,6)})
