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
        expect = {(x, y, 0): 'A' for x in (-4, 0) for y in range(3)}
        expect.update({(x, 3, z): 'L' for x in (-4, 0) for z in (-3, 0)})
        self.assertEqual(cells, expect)
        self.assertEqual(plan['palette']['A']['id'], 'minecraft:air')
        self.assertEqual(plan['palette']['L']['id'], 'chisel:glowstone1')
        self.assertEqual(plan['palette']['L']['meta'], 15)
        self.assertEqual({(x, y, z): c for x, y, z, c, _ in plan['changes']},
                         {(x, y, 0): c for x in (-4, 0) for y, c in enumerate('FRHP')})
        data = gzip.decompress((ROOT / 'structure.nbt').read_bytes())
        self.assertIn(b'chisel:glowstone1', data)
        self.assertIn(b'minecraft:air', data)

    def test_wayfinding(self):
        sign = json.loads((ROOT / 'heading.json').read_text())
        self.assertEqual(sign['properties']['Z']['facing'], 'north')
        self.assertEqual(sign['blocks'], [[0, 2, 0, 'Z', 'sign']])
        data = gzip.decompress((ROOT / 'heading.nbt').read_bytes())
        self.assertIn(b'minecraft:wall_sign', data)
        self.assertEqual(sign['lines'], ['FARM STAIRS', '- - - + - - -', 'Turn right', 'Via the Galley'])
        for line in sign['lines']:
            self.assertIn(line.encode(), data)
