import gzip
import json
from pathlib import Path
import unittest


class HarvestStation(unittest.TestCase):
    def read_plan(self, project):
        root = Path(__file__).parent / project
        plan = json.loads((root / 'plan.json').read_text())
        self.assertEqual(plan['status'], 'Built')
        grid = {(x, y, z): k for x, y, z, k, stage in plan['blocks']}
        self.assertEqual(len(grid), len(plan['blocks']))
        return plan, grid, gzip.decompress((root / 'structure.nbt').read_bytes())

    def test_station_landing(self):
        plan, grid, structure = self.read_plan('harvest-station')
        self.assertEqual(len(grid), 65)
        self.assertEqual([grid[7, y, 0] for y in range(3)], list('VVO'))
        self.assertEqual(grid[6, 3, 0], 'L')
        for x in (5, 6):
            for y in range(3):
                self.assertNotIn((x, y, 0), grid)
        self.assertEqual(grid[-4, 2, 1], 'Y')
        for label in (b'HARVEST', b'Crop intake', b'Chest on right'):
            self.assertIn(label, structure)
        self.assertEqual(plan['palette']['Y']['properties']['facing'], 'south')

    def test_wall_lights(self):
        plan, grid, structure = self.read_plan('harvest-lanterns')
        expected = {}
        for z in (0, 6):
            expected[0, 0, z] = 'L'
            expected[0, 0, z-1] = expected[0, 0, z+1] = 'B'
            expected[0, 1, z] = 'S'
            expected[-1, 1, z] = 'B'
        self.assertEqual(grid, expected)
        self.assertEqual({tuple(r[:4]) for r in plan['changes']},
                         {(-1, -2, z, 'R') for z in (3, 6)})
        for code, meta in [('B', 11), ('S', 15)]:
            self.assertEqual(plan['palette'][code]['id'], 'chisel:tyrian')
            self.assertEqual(plan['palette'][code]['meta'], meta)
        self.assertIn(b'chisel:glowstone1', structure)
        self.assertNotIn(b'minecraft:torch', structure)
