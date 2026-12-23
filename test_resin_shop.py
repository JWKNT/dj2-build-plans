import json
from collections import Counter
from pathlib import Path
import unittest

def cells(layer):
    x,y,z = layer['first']
    return {(x+i,y,z+j):c for j,row in enumerate(layer['rows'])
            for i,c in enumerate(row) if c != '.'}

class ResinShop(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root = Path(__file__).parent / 'hub-service-walk/farming'
        cls.plan = json.loads((root / 'resin-shop.json').read_text())
        base = json.loads((root / cls.plan['shared_walk']).read_text())
        cls.service = base['service']
        cls.main = cells(base['layers']['workshop walk -1'])
        cls.floor = cells(cls.plan['layers']['floor'])
        cls.rails = cells(cls.plan['layers']['guards'])

    def test_materials(self):
        self.assertEqual(Counter(self.floor.values()),dict(G=39,D=47,L=17))
        self.assertEqual(Counter(self.rails.values()),dict(V=16,D=2))
        self.assertFalse(self.floor.keys() & self.main.keys())
        self.assertEqual(len(self.main),33)
        self.assertEqual(set(self.plan['palette']),set(self.floor.values()) | set(self.rails.values()))

    def test_services(self):
        wire = set(map(tuple,self.plan['timber_mv_clearance']))
        duct = set(map(tuple,self.plan['timber_duct_below_walk']))
        self.assertTrue(duct <= set(map(tuple,self.service['timber_return']['branch'])))
        self.assertFalse((wire | duct) & (self.floor.keys() | self.rails.keys() | self.main.keys()))
        self.assertFalse(wire & duct)
        for z in range(14,21):
            self.assertNotIn((0,-1,z),self.floor)
            self.assertEqual([self.rails[x,0,z] for x in (-1,1)],['V','V'])
        self.assertEqual([self.rails[x,0,21] for x in (-1,0,1)],['D','V','D'])

    def test_clear_path(self):
        deck = self.floor.keys() | self.main.keys()
        self.assertTrue(all((x,y-1,z) in deck for x,y,z in self.rails))
        path = set(tuple(p) for points in self.plan['passages'].values() for p in points)
        self.assertEqual(len(path),28)
        self.assertFalse(path & self.rails.keys())
        self.assertTrue(all((x,y-1,z) in deck for x,y,z in path))
        reachable = set()
        todo = [(2,0,13)]
        while todo:
            x,y,z = todo.pop()
            if (x,y,z) in reachable or (x,y,z) in self.rails or (x,y-1,z) not in deck:
                continue
            reachable.add((x,y,z))
            todo.extend((x+a,y,z+b) for a,b in [(1,0),(-1,0),(0,1),(0,-1)])
        self.assertEqual(len(reachable),len(deck)-len(self.rails))
