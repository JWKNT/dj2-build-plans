import json
from pathlib import Path
import unittest
from xml.etree import ElementTree


class LoftTurn(unittest.TestCase):
    def test_turn(self):
        root = Path(__file__).parent / 'loft-stair'
        plan = json.loads((root / 'plan.json').read_text())
        markers = json.loads((root / 'waymarks.json').read_text())
        ElementTree.parse(root / 'waymarks.svg')
        self.assertEqual(plan['anchor'],markers['anchor'])
        grid = {(x,y,z): c for x,y,z,c,p in plan['blocks']}
        self.assertEqual(len(grid),125)
        self.assertEqual(sum(c=='N' for c in grid.values()),12)
        cleared = {(x,y,z): c for x,y,z,c,p in plan['changes']}
        self.assertEqual(cleared,{(2,4,-4):'D',(2,4,-5):'B',(2,5,-5):'A'})
        self.assertFalse(set(cleared)&set(grid))
        for z in (-4,-5):
            for y in (4,5,6):
                for x in range(2,8):
                    self.assertNotIn((x,y,z),grid)
        up, down = markers['panels']
        self.assertEqual(grid[tuple(up['at'])],up['base'])
        self.assertEqual((up['at'],up['side']),([2,5,-6],'east'))
        self.assertEqual((down['at'],down['side']),([6,4,-8],'south'))
        for panel in (up,down):
            rows = panel['rows']
            self.assertEqual(len(rows),16)
            self.assertTrue(all(len(r)==16 and r==r[::-1] for r in rows))
            self.assertEqual(''.join(rows).count(panel['base']),192)
            self.assertEqual(set(''.join(rows)),{'D','B'})
        self.assertEqual([r.translate(str.maketrans('BD','DB')) for r in up['rows'][::-1]],down['rows'])
