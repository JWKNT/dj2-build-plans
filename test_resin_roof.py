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
