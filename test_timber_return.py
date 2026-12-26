import json
import unittest
from pathlib import Path

class TimberReturn(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.plan = json.loads((Path(__file__).parent / 'hub-service-walk/farming/west-terraces.json').read_text())
        cls.service = cls.plan['service']
        cls.route = cls.service['timber_return']

    def test_saplings_return_through_station_face(self):
        timber = self.service['timber']
        drawer = self.service['timber_drawer']
        cycle = timber['saplingReturn']
        x, y, z = timber['at']
        self.assertEqual(drawer['at'], [x, y, z - 1])
        self.assertEqual(cycle['face'], 'north')
        self.assertEqual(timber['output'], cycle['face'])
        self.assertEqual(cycle['mode'], 'PUSH_PULL')
        self.assertEqual(cycle['item'], 'minecraft:sapling@2')
        self.assertEqual(cycle['lockedSlots'], [5, 6, 7, 8])
        self.assertEqual(cycle['after'], [64] * 4)
        self.assertEqual(sum(cycle['after']) - sum(cycle['before']), 205)
        self.assertEqual(cycle['drawerBefore'] - cycle['drawerAfter'], 205)
        full = drawer['logCapacity']
        self.assertEqual(cycle['logCounts'], [full, full - 1, full, full - 1, full])

    def test_retired_direct_log_return(self):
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
        self.assertEqual(self.plan['palette']['I'],'enderio:block_conduit_bundle@0')
        wires = {(0,-2,z) for z in range(24,33)}
        self.assertFalse(wires.intersection(map(tuple,self.route['branch'])))
        for k in self.service['insulated_mv_timber']:
            self.assertNotIn(k, self.route['branch'])

    def test_arrivals(self):
        seen = self.route['observations']
        self.assertEqual(seen['initialME'], seen['otherStorage'] + seen['drawer'][0])
        self.assertGreater(seen['laterME'], seen['otherStorage'] + seen['drawer'][-1])

class LiveReturns(unittest.TestCase):
    def test_conduit_routes(self):
        folder = Path(__file__).parent / 'hub-service-walk/farming'
        d = json.loads((folder/'terrace-returns.json').read_text())
        self.assertEqual(d['channel'], 'white')
        self.assertEqual(d['shared'][0], [1,-3,16])
        self.assertEqual(len(d['shared']), 63)
        cells = d['aubergine'] + d['birch'] + d['shared']
        self.assertEqual(len(cells), 101)
        self.assertEqual(len(set(map(tuple,cells))), 101)
        self.assertEqual(len(set(map(tuple,d['alsoFluid']))),78)
        self.assertTrue(all(q in cells for q in d['alsoFluid']))
        for branch in ('aubergine', 'birch'):
            path = d[branch] + d['shared']
            for a,b in zip(path,path[1:]):
                self.assertEqual(sum(abs(i-j) for i,j in zip(a,b)),1)
        self.assertEqual([(p['at'],p['face']) for p in d['ports']], [
            (d['aubergine'][0],'up'),(d['birch'][0],'west'),
            (d['shared'][-1],'north'),(d['shared'][-1],'east'),(d['shared'][-3],'down')])
        self.assertEqual([(p['mode'],p['redstone']) for p in d['ports']],
                         [('INPUT','IGNORE')]*2 + [('OUTPUT','NEVER')]*3)
