"""The stair must work without jumping and leave the planted aisle clear."""
import gzip
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).parent / 'harvest-west-stair'


class WestStair(unittest.TestCase):
    def test_walk_and_guard(self):
        plan = json.loads((ROOT / 'plan.json').read_text())
        palette = plan['palette']
        self.assertEqual(palette['T']['properties'], dict(half='bottom', facing='north', shape='straight'))
        self.assertEqual(palette['T']['id'], 'minecraft:stone_brick_stairs')
        for code, meta in [('B', 11), ('D', 13)]:
            self.assertEqual(palette[code]['id'], 'chisel:tyrian')
            self.assertEqual(palette[code]['meta'], meta)
            self.assertEqual(palette[code]['count'], 3)
        for letter, half in [('R', 'top'), ('H', 'bottom')]:
            self.assertEqual(palette[letter]['properties'], dict(half=half, facing='west', open='true'))
        cells = {tuple(r[:3]): r[3] for r in plan['blocks']}
        self.assertEqual(len(plan['blocks']), 41)
        lining = {(-1, y, z): 'S' for y in range(-3, 0) for z in range(6)}
        del lining[-1, -1, 0]  # existing oak slab
        lining[-1, -2, 2] = 'L'
        lining[-1, -1, 1] = lining[-1, -1, 2] = "L"
        lining.update({(1, -1, z): "O" for z in range(1, 10)})
        expected = dict(lining)
        for i in range(5):
            expected[0, -i, i] = 'T'
            if i:
                for h in range(-4, -i):
                    expected[0, h, i] = 'B' if h == -i - 1 else 'D'
        expected.update({(0, 1, z): k for z, k in enumerate('RRHS', 1)})
        self.assertEqual(cells, expected)
        self.assertTrue(all(x <= 0 or (x == 1 and y == -1 and 1 <= z <= 9) for x, y, z in cells))
        raw = gzip.decompress((ROOT / 'structure.nbt').read_bytes())
        for key in palette.values():
            self.assertIn(key['id'].encode(), raw)
        self.assertNotIn(b'thermaldynamics', raw)
