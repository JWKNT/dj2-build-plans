import json
import unittest
from pathlib import Path

class TimberReturn(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.plan = json.loads((Path(__file__).parent / 'hub-service-walk/farming/west-terraces.json').read_text())
        cls.service = cls.plan['service']
        cls.route = cls.service['timber_return']

    def test_direct_log_return(self):
        branch = self.route['branch']
        shared = self.route['shared']
        self.assertEqual(len(branch), 35)
        self.assertEqual(shared[:-9], self.service['north_return']['route'][1:])
        self.assertEqual(branch[0], self.route['servo']['at'])
        self.assertEqual(self.route['servo']['allow'], ['minecraft:log@2'])
        self.assertEqual(self.route['servo']['face'], 'west')
        dst = self.route['receiver']
        self.assertTrue(dst['locked'])
        self.assertEqual(dst['front'], 'east')
        self.assertEqual(dst['controller_access'], self.service['north_return']['second_controller_access'])
        path = [self.service['timber_drawer']['at']] + branch + shared + [dst['at'], dst['controller_access']]
        self.assertEqual(len(path), len(set(map(tuple, path))))
        for a, b in zip(path, path[1:]):
            self.assertEqual(sum(abs(x - y) for x, y in zip(a,b)), 1)
        self.assertEqual(shared[-1], [40,-4,-8])
        self.assertEqual(dst['at'], [40,-5,-8])

    def test_floor_and_wire_clearance(self):
        g = self.plan['layers']['plots -1']
        x0, y0, z0 = g['first']
        grid = {(x+x0,y0,z+z0):k for z,row in enumerate(g['rows']) for x,k in enumerate(row)}
        self.assertEqual(sum(k=='T' for k in grid.values()), 203)
        self.assertEqual([q for q,k in grid.items() if k=='I'], [(1,-1,31)])
        self.assertEqual(self.plan['palette']['I'],'thermaldynamics:duct_32@0')
        wires = {(0,-2,z) for z in range(24,33)}
        self.assertFalse(wires.intersection(map(tuple,self.route['branch'])))
        for k in self.service['insulated_mv_timber']:
            self.assertNotIn(k, self.route['branch'])

    def test_arrivals(self):
        seen = self.route['observations']
        self.assertEqual(seen['initialME'], seen['otherStorage'] + seen['drawer'][0])
        self.assertGreater(seen['laterME'], seen['otherStorage'] + seen['drawer'][-1])
