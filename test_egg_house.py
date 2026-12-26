import json
import unittest
from collections import Counter
from pathlib import Path
from test_tower_windows import structure

farm = Path(__file__).resolve().parent / 'hub-service-walk' / 'farming'


class EggHouse(unittest.TestCase):
    def setUp(self):
        self.doc = json.loads((farm / 'egg-house.json').read_text())
        self.cells = {(x, y, z): c for x, y, z, c, stage in self.doc['blocks']}

    def test_feed(self):
        config = self.doc['configure']
        self.assertEqual(config['drawer'], [12, 0, 23])
        self.assertEqual(config['filter'], 'minecraft:egg@0')
        self.assertTrue(config['locked'])
        self.assertEqual(self.cells[tuple(config['drawer'])], 'B')
        for x in (13, 14):
            for z in (23, 24):
                p = (x, 0, z)
                visited = set()
                while p != tuple(config['drawer']):
                    self.assertNotIn(p, visited)
                    visited.add(p)
                    block = self.doc['palette'][self.cells[p]]
                    self.assertEqual(block['id'], 'minecraft:hopper')
                    self.assertEqual(block['properties']['enabled'], 'true')
                    dx, dz = {'west': (-1, 0), 'north': (0, -1)}[block['properties']['facing']]
                    p = (p[0]+dx, 0, p[2]+dz)

    def test_enclosure(self):
        self.assertEqual(self.doc['origin'], json.loads((farm / 'ranch-arcade.json').read_text())['origin'])
        self.assertEqual(len(self.cells), 25)
        self.assertEqual(len(self.doc['blocks']), len(self.cells))
        self.assertEqual(Counter(self.cells.values()), self.doc['counts'])
        for x in (13, 14):
            for z in (23, 24):
                self.assertNotIn((x, 1, z), self.cells)
                self.assertEqual(self.cells[x, 2, z], 'L' if z == 23 else 'M')
                self.assertEqual(self.cells[12 if x == 13 else 15, 1, z], 'G')
                self.assertEqual(self.cells[x, 1, 22 if z == 23 else 25], 'G')
        for x in range(12, 16):
            self.assertNotIn((x, 2, 25), self.cells)

    def test_structure(self):
        nbt = structure(farm / 'egg-house.nbt')
        self.assertEqual(nbt['size'], [4, 3, 4])
        self.assertFalse(nbt['entities'])
        for block in nbt['blocks']:
            x, y, z = block['pos']
            item = self.doc['palette'][self.cells.pop((x+12, y, z+22))]
            self.assertEqual(nbt['palette'][block['state']],
                             {'Name': item['id'], 'Properties': item['properties']})
        self.assertFalse(self.cells)
