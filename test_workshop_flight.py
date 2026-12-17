import json
import unittest
from collections import Counter
from pathlib import Path
import xml.etree.ElementTree as ET


class Workshop(unittest.TestCase):
    def read(self, folder, name):
        project = Path(__file__).parent / folder
        root = ET.parse(project / f'{name}.svg').getroot()
        self.assertTrue(root.tag.endswith('svg'))
        data = json.loads((project / f'{name}.json').read_text())
        self.assertEqual(data['axes'], ['east', 'up', 'south'])
        palette = data['palette']
        blocks = {(x, y, z): c for x, y, z, c, _ in data['blocks']}
        self.assertEqual(len(data['blocks']), len(blocks))
        self.assertEqual(set(blocks.values()), set(palette))
        if data['status'] == 'Built':
            self.assertTrue(all(8 <= row[3] <= 15 for row in data['walking']))
            self.assertEqual(len(data['walking']), 8 if name == 'guard' else 12)
        return data, blocks

    def test_flight(self):
        data, blocks = self.read('library-loggia', 'flight')
        self.assertEqual(Counter(blocks.values()), dict(S=8, L=6, B=12, E=14))
        for x, y, z in blocks:
            self.assertEqual(blocks[x, y, z], blocks[-17-x, y, z])
        removed = {tuple(row[:3]) for row in data['clear']}
        self.assertEqual(len(removed), 16)
        self.assertTrue(removed.isdisjoint(blocks))
        treads = {tuple(row[:3]) for row in data['treads']}
        self.assertEqual(treads, {(x, i-4, i-7) for i in range(6) for x in (-9, -8)})
        self.assertTrue(treads.isdisjoint(removed | blocks.keys()))
        for x in range(-10, -6):
            for z in range(-4, -1):
                for y in [-4, -3]:
                    self.assertNotIn((x, y, z), blocks)

    def test_guard(self):
        data, blocks = self.read('hub-service-walk', 'guard')
        self.assertEqual(Counter(blocks.values()), dict(S=10, L=4, B=11, E=6))
        self.assertTrue(all(k == 'minecraft:air@0' for x, y, z, c, k in data['blocks']))
        for z in [16, 21]:
            for x in range(0, 3):
                self.assertIn((x, -3, z), blocks)
                self.assertEqual((x, -4, z) in blocks, x != 1)
                self.assertIn((x, -2, z), blocks)
        for z in range(16, 22):
            self.assertIn((3, -2, z), blocks)
            self.assertIn((3, -3, z), blocks)
            self.assertEqual((3, -4, z) in blocks, z not in (18, 19, 21))
            self.assertTrue(all((4, y, z) not in blocks for y in range(-5, 0)))
        self.assertNotIn(tuple(data['torch'][:3]), blocks)
