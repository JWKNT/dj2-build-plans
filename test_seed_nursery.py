import gzip
import json
from pathlib import Path
import unittest
from xml.etree import ElementTree

SITE = Path(__file__).parent / 'hub-service-walk' / 'farming'


class SeedNursery(unittest.TestCase):
    def setUp(self):
        self.d = json.loads((SITE / 'nursery.json').read_text())
        self.blocks = {(x, h, z): sym for x, h, z, sym, _ in self.d['blocks']}

    def test_template(self):
        self.assertEqual(len(self.d['blocks']), 28)
        self.assertEqual(len(self.blocks), 28)
        self.assertEqual(self.d['covers'] + self.d['facades'], [])
        self.assertEqual(self.d['bounds'], [[-14, 1, 1], [-3, 2, 3]])
        self.assertEqual(self.d['materials']['roots:elemental_soil_air@0'], 6)
        self.assertEqual(self.d['materials']['immersiveengineering:treated_wood_slab@0'], 12)
        self.assertEqual(sum(self.d['materials'].values()), 28)
        obj = gzip.decompress((SITE / 'nursery.nbt').read_bytes())
        for row in self.d['palette'].values():
            self.assertIn(row['id'].encode(), obj)
        ElementTree.parse(SITE / 'nursery.svg')

    def test_beds(self):
        for c, sign in ((-12, 1), (-5, -1)):
            for dx, crop in ((-1, 'Y'), (0, 'C'), (1, 'F')):
                x = c + dx * sign
                self.assertEqual(self.blocks[x, 2, 2], crop)
                self.assertEqual([self.blocks[x, 1, z] for z in (1, 2, 3)], ['R', 'S', 'R'])
            for end in (c-2, c+2):
                self.assertEqual(self.blocks[end, 1, 2], 'T')
        self.assertFalse(any(x in (-9, -8) or h < 1 for x, h, z in self.blocks))
