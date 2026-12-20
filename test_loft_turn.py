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
        guard = {(x,y,z): c for x,y,z,c,p in plan['blocks'] if p=='guard'}
        self.assertEqual(len(guard),28)
        self.assertEqual(len(grid),153)
        for x in range(3,17):
            self.assertEqual(guard[x,9,-11],'B')
            self.assertEqual(guard[x,10,-11],'G' if x in (4,8,11,15) else 'P')
            self.assertNotIn((x,10,-12),grid)
        self.assertEqual(grid[2,10,-11],'D')
        self.assertEqual(grid[17,9,-11],'D')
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

    def test_garden_facing(self):
        from test_tower_windows import structure
        root = Path(__file__).parent
        plan = json.loads((root/'loft-stair'/'plan.json').read_text())
        facing = json.loads((root/'kiln-bench'/'rising-lights.json').read_text())
        self.assertEqual(plan['anchor'], facing['anchor'])
        self.assertEqual(plan['axes'], facing['axes'])
        self.assertEqual(facing['status'], 'Built')
        exact = {tuple(b[:3]): facing['palette'][b[3]] for b in facing['blocks']}
        tiles = plan['palette']
        self.assertEqual({(x,y,z): tiles[k]['id']+'@'+str(tiles[k]['meta'])
                          for x,y,z,k,phase in plan['blocks'] if phase=='facing'}, exact)
        data = structure(root/'loft-stair'/'structure.nbt')
        actual = {}
        for b in data['blocks']:
            q = tuple(i+j for i,j in zip(b['pos'],plan['bounds'][0]))
            if q in exact:
                state = data['palette'][b['state']]
                actual[q] = state['Name']+'@'+state['Properties']['variation']
        self.assertEqual(actual, exact)
