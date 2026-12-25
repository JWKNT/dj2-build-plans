from pathlib import Path
import json
import unittest
from xml.etree import ElementTree
from test_tower_windows import structure


class WestArch(unittest.TestCase):
    def setUp(self):
        self.site = Path(__file__).parent / 'east-machine-gallery'
        self.data = json.loads((self.site / 'west-arch.json').read_text())
        self.cells = {(x, y, z): c for x, y, z, c, phase in self.data['blocks']}
        self.assertEqual(len(self.cells), 53)
        self.assertEqual(len(self.data['blocks']), 53)

    def test_sections(self):
        self.assertEqual(self.data['counts'], dict(S=6, B=4, D=4, L=3, C=20, G=16))
        expected = {(62, 8, 0): 'L'}
        for x in (59, 60, 61, 63):
            for z in range(-4, 5):
                expected[x, min(9 - abs(z), 8), z] = 'G' if z % 2 else 'C'
        for r, codes in enumerate(('SD', 'LB', 'BS', 'SD'), 1):
            for y, c in enumerate(codes, 8 - r):
                expected[62, y, r] = expected[62, y, -r] = c
        self.assertEqual(self.cells, expected)
        self.assertGreaterEqual(min(self.data['aisleLight']), 8)
        self.assertFalse(any(y <= 4 and abs(z) < 4 for x, y, z in self.cells))
        self.assertEqual(len(ElementTree.parse(self.site / 'west-arch.svg').findall('.//{*}g')), 26)

    def test_structure(self):
        model = structure(self.site / 'west-arch.nbt')
        self.assertEqual(model['size'], [5, 5, 9])
        self.assertEqual(model['entities'], [])
        for block in model['blocks']:
            x, y, z = block['pos']
            key = self.cells.pop((x + 59, y + 4, z - 4))
            tile = self.data['palette'][key]
            self.assertEqual(model['palette'][block['state']], {
                'Name': tile['id'], 'Properties': {'variation': str(tile['meta'])}})
        self.assertFalse(self.cells)
