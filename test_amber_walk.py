from collections import Counter
from pathlib import Path
import json
import unittest


def load(path):
    return json.loads((Path(__file__).parent / path).read_text())


class AmberWalk(unittest.TestCase):
    def test_gateway(self):
        plan = load('amber-gateway/plan.json')
        check = load('amber-gateway/inspection.json')
        for name in ('revision', 'axes', 'anchor'):
            self.assertEqual(plan[name], check[name])
        self.assertEqual(sorted(check['positions']), sorted(p[:4] for p in plan['blocks']))
        self.assertEqual(len(check['positions']), 68)
        self.assertEqual(Counter(r[-1] for r in check['retained']), {
            'pot/minecraft:red_flower@0': 2, 'minecraft:glowstone@0': 6,
            'minecraft:oak_stairs@0': 3, 'minecraft:oak_stairs@1': 3,
            'minecraft:stained_glass@11': 2})
        self.assertEqual(len(check['walkLightNorthToSouth']), 7)
        for row in check['walkLightNorthToSouth']:
            self.assertEqual(len(row), 5)
            self.assertTrue(all(8 <= i <= 15 for i in row))

    def test_steps(self):
        plan = load('amber-steps/plan.json')
        self.assertEqual(plan['anchor'], load('amber-gateway/plan.json')['anchor'])
        expected = {(i, 0, -5): c for i, c in enumerate('BLGDQDGLB', -4)}
        expected.update({(x, 1, -5): 'M' for x in (-4, 4)})
        self.assertEqual(len(plan['blocks']), len(expected))
        self.assertEqual({tuple(r[:3]): r[3] for r in plan['blocks']}, expected)
        for c in 'DGQ':
            props = plan['palette'][c]['properties']
            self.assertEqual((props['facing'], props['half'], props['shape']),
                             ('south', 'bottom', 'straight'))

    def test_crossings(self):
        plan = load('amber-steps/plan.json')
        check = load('amber-steps/inspection.json')
        for name in ('revision', 'axes', 'anchor'):
            self.assertEqual(plan[name], check[name])
        self.assertEqual(sorted(check['positions']), sorted(p[:4] for p in plan['blocks']))
        self.assertEqual(check['walkedBothWays'], list(range(-2, 3)))
        clear = {(x, y, z) for x, y, z, light in check['clear'] if light >= 8}
        expected = {(x, 0, -6) for x in range(-4, 5)}
        expected.update((x, y, z) for x in range(-2, 3) for y in (1, 2) for z in (-6, -5, -4))
        self.assertEqual(clear, expected)
