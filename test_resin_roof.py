import json
import unittest
from collections import Counter
from pathlib import Path
from test_tower_windows import structure

farm = Path(__file__).parent / 'hub-service-walk/farming'

class ResinRoof(unittest.TestCase):
    def setUp(self):
        self.d = json.loads((farm / 'resin-roof.json').read_text())
        self.grid = {(x,y,z):k for x,y,z,k,stage in self.d['blocks']}

    def test_windows(self):
        deck = json.loads((farm / 'resin-deck.json').read_text())
        self.assertEqual(self.d['origin'], deck['origin'])
        self.assertEqual(self.d['axes'], deck['axes'])
        self.assertEqual(len(self.grid), 48)
        self.assertEqual(self.d['counts'], dict(M=24, D=8, G=12, L=4))
        self.assertEqual(Counter(self.grid.values()), self.d['counts'])
        for z in range(14,24):
            row = ''.join(self.grid[x,4,z] for x in range(-7,-3))
            low = ''.join(self.grid.get((x,3,z),'.') for x in range(-7,-3))
            self.assertEqual((row, low), ('DMLD','M..M') if (z-14)%3==0 else ('MGGM','....'))
        for z in (17,20):
            self.assertEqual(deck['rows'][z-13][2], self.grid[-5,4,z])
        for area in ('aisle', 'roof'):
            self.assertGreaterEqual(self.d[area]['minimum'], 8)
        self.assertEqual(self.d['roof']['positions'], 40)

    def test_structure(self):
        nbt = structure(farm / 'resin-roof.nbt')
        self.assertEqual(nbt['size'], [4,2,10])
        self.assertFalse(nbt['entities'])
        for voxel in nbt['blocks']:
            x,y,z = voxel['pos']
            spec = self.d['palette'][self.grid.pop((x-7,y+3,z+14))]
            self.assertEqual(nbt['palette'][voxel['state']],
                             {'Name':spec['id'], 'Properties':spec['properties']})
        self.assertFalse(self.grid)

class CrossbeamWindows(unittest.TestCase):
    def setUp(self):
        self.p = json.loads((farm / 'resin-crossing.json').read_text())
        self.cells = {(x,y,z):k for x,y,z,k,stage in self.p['blocks']}

    def test_connect(self):
        w = json.loads((farm / self.p['joins']).read_text())
        for field in ('origin','axes','palette'):
            self.assertEqual(self.p[field], w[field])
        old = {(x,y,z):k for x,y,z,k,stage in w['blocks']}
        self.assertFalse(set(old) & set(self.cells))
        self.assertEqual(len(self.cells), 50)
        self.assertEqual(self.p['counts'], dict(M=22, D=6, G=16, L=6))
        self.assertEqual(Counter(self.cells.values()), self.p['counts'])
        for z in range(17,21):
            self.assertIn((-4,4,z), old)
            self.assertEqual(''.join(self.cells[x,4,z] for x in range(-3,8)),
                             'MLMDMLMDMLD' if z in (17,20) else 'GGGMGGGMGGM')
        self.assertEqual({(x,z) for x,y,z in self.cells if y==3},
                         {(x,z) for x in (0,4,7) for z in (17,20)})
        for area, count in [('aisle',12),('roof',44)]:
            self.assertGreaterEqual(self.p[area]['minimum'], 8)
            self.assertEqual(self.p[area]['positions'], count)

    def test_template(self):
        t = structure(farm / 'resin-crossing.nbt')
        self.assertEqual(t['size'], [11,2,4])
        self.assertFalse(t['entities'])
        for block in t['blocks']:
            x,y,z = block['pos']
            k = self.cells.pop((x-3,y+3,z+17))
            state = self.p['palette'][k]
            self.assertEqual(t['palette'][block['state']],
                             dict(Name=state['id'], Properties=state['properties']))
        self.assertFalse(self.cells)

class EastSkylights(unittest.TestCase):
    def setUp(self):
        self.doc = json.loads((farm / 'resin-wings.json').read_text())
        self.row = {(x,y,z): k for x,y,z,k,_ in self.doc['blocks']}

    def test_pair(self):
        mid = json.loads((farm / self.doc['joins']).read_text())
        for k in ('origin','axes','palette'):
            self.assertEqual(mid[k], self.doc[k])
        grid = {(x,y,z): k for x,y,z,k,_ in mid['blocks']}
        self.assertTrue(self.row.keys().isdisjoint(grid))
        self.assertEqual(len(self.row), 54)
        self.assertEqual(Counter(self.row.values()), {'M':24,'D':6,'G':20,'L':4})
        self.assertEqual(self.doc['counts'], Counter(self.row.values()))
        grid.update(self.row)
        for z in range(14,24):
            beam = z in (14,17,20,23)
            self.assertEqual(''.join(grid[x,4,z] for x in range(8)), 'DMLMDMLD' if beam else 'MGGGMGGM')
            self.assertEqual(''.join(grid.get((x,3,z),'.') for x in range(8)), 'M...M..M' if beam else '........')
        for area, n in [('aisle',40),('roof',48)]:
            self.assertGreaterEqual(self.doc[area]['minimum'], 8)
            self.assertEqual(self.doc[area]['positions'], n)

    def test_structure(self):
        t = structure(farm / 'resin-wings.nbt')
        self.assertEqual(t['size'], [8,2,10])
        self.assertFalse(t['entities'])
        for block in t['blocks']:
            x,y,z = block['pos']
            spec = self.doc['palette'][self.row.pop((x,y+3,z+14))]
            self.assertEqual(t['palette'][block['state']],
                             dict(Name=spec['id'], Properties=spec['properties']))
        self.assertFalse(self.row)
