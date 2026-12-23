import json
import unittest
from pathlib import Path

base = Path(__file__).parent / 'hub-service-walk' / 'farming'


class CattleCourt(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((base / 'ranch.json').read_text())

    def test_work_boxes(self):
        plan = self.plan
        bench = json.loads((base / 'west-bench.json').read_text())
        for key in ('origin', 'axes'):
            self.assertEqual(plan[key], bench[key])
        self.assertEqual(plan['addons'], [])
        cells = plan['cells']
        self.assertEqual(set(cells), {'pair', 'calf'})
        for name, machine in plan['equipment'].items():
            x, y, z = machine['at']
            dz = {'north': -1, 'south': 1}[machine['facing']]
            work = 'calf' if name == 'factory' else 'pair'
            self.assertEqual(machine['work'], work)
            self.assertEqual(cells[work], [[x,y+i,z-dz] for i in (0,1)])
            if name == 'separator':
                self.assertEqual(machine['landing'], 'calf')
                self.assertEqual(cells['calf'][0], [x,y,z+dz])

    def test_clearance(self):
        p = self.plan
        low, high = p['floor_bounds']
        blocks = [row['at'] for row in p['equipment'].values()]
        blocks += [row['at'] for row in p['drums'].values()]
        blocks += p['reserve_for_fluid_connections']
        blocks += sum(p['cells'].values(), [])
        self.assertEqual(len(set(map(tuple,blocks))), 11)
        for x,y,z in blocks:
            self.assertTrue(low[0]<x<high[0] and low[2]<z<high[2] and y>low[1])
        x,y,z = p['equipment']['factory']['at']
        for i,(side,fluid) in enumerate([('west','pink_slime'), ('east','meat')]):
            sign = i*2-1
            self.assertEqual(p['drums'][side]['at'], [x+sign*2,y,z])
            self.assertEqual(p['drums'][side]['fluid'],fluid)
            self.assertIn([x+sign,y,z],p['reserve_for_fluid_connections'])
