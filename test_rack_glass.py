import json
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET
from collections import Counter
from test_tower_windows import structure

path = Path(__file__).parent / "heavy-machinery"


class SouthPressSkylight(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((path / 'rack-glass.json').read_text())
        self.cells = {(x, y, z): k for x, y, z, k, group in self.plan['blocks']}

    def test_windows(self):
        self.assertEqual(self.plan['bounds'], [[48, 8, 5], [57, 8, 12]])
        self.assertEqual(len(self.cells), 62)
        self.assertEqual(len(self.plan['blocks']), 62)
        self.assertEqual(Counter(self.cells.values()), {'G': 24, 'C': 32, 'S': 4, 'L': 2})
        self.assertEqual(Counter(self.cells.values()), self.plan['counts'])
        self.assertGreaterEqual(min(self.plan['aisleLight'] + self.plan['roofLight']), 8)
        for z, row in enumerate(['G.GGG.GGGG', '..........', 'GGG.GGSGGG',
                                 'CCC.CCLCCC', 'CCC.CCSCCC', 'CCC.CCSCCC',
                                 'CCC.CCLCCC', 'GGG.GGSGGG'], 5):
            self.assertEqual(''.join(self.cells.get((x, 8, z), '.') for x in range(48, 58)), row)
        self.assertNotIn((51, 8, 9), self.cells)
        self.assertEqual(len(ET.parse(path / 'rack-glass.svg').findall('.//{*}g')), 62)

    def test_structure(self):
        model = structure(path / 'rack-glass.nbt')
        self.assertEqual(model['size'], [10, 1, 8])
        self.assertEqual(model['entities'], [])
        for block in model['blocks']:
            x, y, z = block['pos']
            code = self.cells.pop((x+48, y+8, z+5))
            tile = self.plan['palette'][code]
            self.assertEqual(model['palette'][block['state']],
                             {'Name': tile['id'], 'Properties': {'variation': str(tile['meta'])}})
        self.assertFalse(self.cells)
