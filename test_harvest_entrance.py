from pathlib import Path
import gzip
import json
import unittest

ROOT = Path(__file__).parent / 'harvest-entrance'


class HarvestEntrance(unittest.TestCase):
    def test_clearance(self):
        plan = json.loads((ROOT / 'plan.json').read_text())
        self.assertEqual(plan['status'], 'Built')
        cells = {(x, y, z): c for x, y, z, c, phase in plan['blocks']}
        self.assertEqual(cells, {(x, 3, z): 'L' for x in (-4, 0) for z in (-3, 0)})
        self.assertEqual(plan['palette']['L']['id'], 'chisel:glowstone1')
        self.assertEqual(plan['palette']['L']['meta'], 15)
        self.assertEqual(plan['bounds'], [[-4, 3, -3], [0, 3, 0]])
        self.assertEqual(plan['changes'], [])
        data = gzip.decompress((ROOT / 'structure.nbt').read_bytes())
        self.assertIn(b'chisel:glowstone1', data)
        self.assertNotIn(b'minecraft:air', data)

    def test_oven_overlap(self):
        folder = ROOT.parent / 'oven-gallery'
        plan = json.loads((folder / 'plan.json').read_text())
        tiles = {(x, y, z): c for x, y, z, c, phase in plan['blocks']}
        self.assertEqual(len(tiles), 36)
        self.assertEqual(len(tiles), len(plan['blocks']))
        self.assertEqual(plan['changes'], [])
        for x in (1, 5):
            for y in range(3):
                self.assertNotIn((x, y, 10), tiles)
            self.assertEqual(tiles[x, 3, 10], 'L')
        self.assertEqual({q for q, c in tiles.items() if c == 'L'},
                         {(1, 3, 10), (5, 3, 10), (7, 1, 3), (7, 1, 9)})
        self.assertTrue(all((7, 1, z) not in tiles for z in (4, 6, 8)))
        data = gzip.decompress((folder / 'structure.nbt').read_bytes())
        self.assertIn(b'chisel:glowstone1', data)
        self.assertNotIn(b'minecraft:torch', data)
        self.assertNotIn(b'minecraft:air', data)

    def test_wayfinding(self):
        sign = json.loads((ROOT / 'heading.json').read_text())
        self.assertEqual(sign['properties']['Z']['facing'], 'north')
        self.assertEqual(sign['blocks'], [[0, 2, 0, 'Z', 'sign']])
        data = gzip.decompress((ROOT / 'heading.nbt').read_bytes())
        self.assertIn(b'minecraft:wall_sign', data)
        self.assertEqual(sign['lines'], ['FARM STAIRS', '- - - + - - -', 'Turn right', 'Via the Galley'])
        for line in sign['lines']:
            self.assertIn(line.encode(), data)
