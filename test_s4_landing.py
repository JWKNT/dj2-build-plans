import gzip
import json
import unittest
from pathlib import Path
from xml.etree import ElementTree


class Stair(unittest.TestCase):
    def test_works_connection(self):
        base = Path(__file__).parent
        site = base / 'harbour-of-doors'
        d = json.loads((site / 's4-landing.json').read_text())
        rail = json.loads((base / 'hub-service-walk/excavator/east-rail.json').read_text())
        self.assertCountEqual(d["remove"], [[x - 59, y + 2, z + 36, c]
                                      for x, y, z, c in rail['blocks'][:7]])
        grid = {(x, y, z): c for x, y, z, c, _ in d['blocks']}
        self.assertEqual(len(grid), 40)
        for x in range(-36, -33):
            for z, y in ((11, 1), (12, 2)):
                self.assertEqual(grid[x, y, z], 'T')
            for z in range(11, 19):
                for y in (3, 4):
                    self.assertNotIn((x, y, z), grid)
        for x, y, z, c in d['remove']:
            self.assertNotIn((x, y, z), grid)
        raw = gzip.decompress((site / 's4-landing.nbt').read_bytes())
        self.assertIn(b'igneous_stone_stairs_south', raw)
        ElementTree.parse(site / 's4-landing.svg')
