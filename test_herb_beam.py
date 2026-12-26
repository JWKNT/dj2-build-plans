import json
import unittest
from collections import Counter
from pathlib import Path
from test_tower_windows import structure


FARM = Path(__file__).resolve().parent / 'hub-service-walk' / 'farming'


class HerbBeam(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((FARM / 'herb-beam.json').read_text())
        self.tiles = {tuple(row[:3]): row[3] for row in self.plan['blocks']}

    def test_bays_and_step(self):
        self.assertEqual(len(self.tiles), 43)
        self.assertEqual(Counter(self.tiles.values()), {'B': 20, 'E': 14, 'S': 9})
        self.assertEqual(Counter(self.tiles.values()), self.plan['counts'])
        self.assertEqual(''.join(self.tiles[x, 0, 34] for x in range(-19, 2)), 'S' + 'BEEBS' * 4)
        self.assertEqual(''.join(self.tiles[x, 0, 33] for x in range(-13, -4)), 'BSBEEEBSB')
        self.assertEqual([self.tiles[x, 0, 33] for x in (-19, 1)], ['B', 'B'])
        self.assertEqual([self.tiles[-1, 0, z] for z in (24, 26)], ['B', 'B'])
        self.assertEqual(''.join(self.tiles.get((1, 0, z), '.') for z in range(22, 32)), 'BSEB.BSEEB')
        self.assertGreaterEqual(min(self.plan['lightBelow']), 8)

    def test_separate_from_paving(self):
        walk = json.loads((FARM / 'herb-walk.json').read_text())
        self.assertEqual(walk['origin'], self.plan['origin'])
        self.assertEqual(walk['keep'], self.plan['keep'])
        self.assertTrue(self.tiles.keys().isdisjoint(tuple(row[:3]) for row in walk['blocks']))
        for p in walk['keep']['ladder'] + [walk['keep']['oak'], walk['keep']['sign']]:
            self.assertNotIn(tuple(p), self.tiles)

    def test_java_structure(self):
        nbt = structure(FARM / 'herb-beam.nbt')
        self.assertFalse(nbt['entities'])
        self.assertEqual(nbt['size'], [21, 1, 13])
        self.assertEqual(len(nbt['blocks']), 43)
        for block in nbt['blocks']:
            x, y, z = block['pos']
            k = self.tiles.pop((x - 19, y, z + 22))
            self.assertEqual(nbt['palette'][block['state']],
                             {'Name': 'chisel:tyrian', 'Properties': {'variation': {'S': '15', 'B': '11', 'E': '13'}[k]}})
        self.assertFalse(self.tiles)
