import gzip
import json
import unittest
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as xml


class FoundryRoad(unittest.TestCase):
    def setUp(self):
        self.site = Path(__file__).parent / 'aster-foundry'
        self.plan = json.loads((self.site / 'road-inlay.json').read_text())
        self.floor = {(x, z): c for z, row in enumerate(self.plan['rows'], -3)
                      for x, c in enumerate(row, 29)}

    def test_diamonds(self):
        self.assertEqual(Counter(self.floor.values()), {'B': 24, 'E': 3, 'L': 11, 'S': 81})
        self.assertEqual(self.plan['counts'], Counter(self.floor.values()))
        for x in (31, 37, 43):
            self.assertEqual(self.floor[x, 0], 'L')
            self.assertEqual(self.floor[x + 1, 0], 'E')
            self.assertEqual(sum(c == 'B' and abs(u - x) + abs(v) == 2
                                 for (u, v), c in self.floor.items()), 8)
        for x in (30, 34, 38, 42):
            for z in (-3, 3):
                self.assertEqual(self.floor[x, z], 'L')

    def test_only_new_tiles(self):
        blocks = self.plan['blocks']
        self.assertEqual(len(blocks), 26)
        self.assertEqual({(x, y, z, code, task) for x, y, z, code, task in blocks},
                         {(x, 0, z, code, 'inlay') for (x, z), code in self.floor.items()
                          if code in 'BE' and (x, z) != (44, 0)})
        self.assertEqual(self.plan['keep'], [[42, 1, 3, 'wall sign']])
        self.assertEqual(self.plan['replace'], 'S')

    def test_structure_and_map(self):
        payload = gzip.decompress((self.site / 'road-inlay.nbt').read_bytes())
        self.assertEqual(payload.count(b'chisel:tyrian'), 2)
        self.assertNotIn(b'minecraft:air', payload)
        svg = xml.parse(self.site / 'road-inlay.svg')
        self.assertEqual(sum(t.text == 'B' for t in svg.findall('.//{*}text')), 24)
