"""Check the Gallery counter before carving and both 16 by 16 relief layers."""
import json
from pathlib import Path
import unittest
import xml.etree.ElementTree as xml
from test_tower_windows import structure


class GalleryBin(unittest.TestCase):
    root = Path(__file__).parent / 'me-hub'

    def setUp(self):
        self.plan = json.loads((self.root / 'gallery-bin.json').read_text())
        self.cells = {tuple(row[:3]): row[3] for row in self.plan['blocks']}

    def test_clearances(self):
        free = {tuple(row[:3]): row[3] for row in self.plan['clearance']}
        lanes = {(x, y, z) for x in [13, 14] for y in range(1, 4) for z in [4, 5, 6]}
        rear = {(x, y, 6) for x in [10, 11, 12] for y in [1, 2]}
        lids = {(x, 2, 5) for x in [8, 10, 12]}
        self.assertEqual(set(free), lanes | rear | lids)
        self.assertGreaterEqual(min(free.values()), 8)
        self.assertTrue(set(free).isdisjoint(self.cells))
        self.assertEqual(self.cells[12, 1, 5], 'O')
        self.assertEqual(self.cells[11, 2, 4], 'W')

    def test_carving(self):
        vent, picture = self.plan['panels']
        for panel, symbol in [(vent, '.'), (picture, 'E')]:
            grid = panel['rows']
            self.assertEqual(len(grid), 16)
            self.assertTrue(all(len(r) == 16 and set(r) <= {'.', 'E'} for r in grid))
            self.assertEqual(''.join(grid).count(symbol), 68)
        self.assertEqual(self.cells[tuple(vent['at'])], 'E')
        self.assertNotIn(tuple(picture['at']), self.cells)
        self.assertEqual(self.cells[tuple(picture['backing'][:3])], 'M')
        self.assertEqual([vent['depth'], picture['depth']], [0, 15])
        svg = xml.parse(self.root / 'gallery-bin.svg')
        for x in [12, 10, 8]:
            panel = svg.find(f".//*[@id='tile{x}']")
            self.assertEqual(len(panel.findall('{*}rect')), 69)

    def test_template(self):
        nbt = structure(self.root / 'gallery-bin.nbt')
        self.assertEqual(nbt['size'], [2, 4, 3])
        self.assertEqual(nbt['entities'], [])
        self.assertEqual(len(nbt['blocks']), 12)
        for row in nbt['blocks']:
            coord = tuple(i+j for i, j in zip(row['pos'], self.plan['bounds'][0]))
            code = self.cells.pop(coord)
            self.assertEqual(nbt['palette'][row['state']], {
                'Name': self.plan['palette'][code].split('@')[0],
                'Properties': self.plan['properties'][code]})
            if code == 'W':
                lines = [json.loads(row['nbt'][f'Text{i}'])['text'] for i in range(1, 5)]
                self.assertEqual(lines, self.plan['labels'][0][-1])
            else:
                self.assertNotIn('nbt', row)
        self.assertFalse(self.cells)
