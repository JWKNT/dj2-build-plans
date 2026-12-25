from pathlib import Path
import json
import unittest


class ShowerSteps(unittest.TestCase):
    def test_return_to_deck(self):
        root = Path(__file__).parent / 'east-passage'
        plan = json.loads((root / 'shower-steps/plan.json').read_text())
        route = json.loads((root / 'plan.json').read_text())
        self.assertEqual(route['anchor'], plan['anchor'])
        grid = {tuple(b[:3]): b[3] for b in plan['blocks']}
        changes = {tuple(b[:3]): b[3] for b in plan['changes']}
        self.assertEqual(grid, {(x, 1, -4): 'K' for x in (8, 9, 10)})
        self.assertEqual(changes, {(8, 1, -4): 'R', (9, 1, -4): 'F', (10, 1, -4): 'R'})
        self.assertEqual(plan['palette']['K']['id'], 'minecraft:stone_brick_stairs')
        self.assertEqual(plan['palette']['K']['meta'], 2)
        self.assertEqual(plan['palette']['K']['properties'], dict(
            facing='south', half='bottom', shape='straight'))
        self.assertFalse(set(grid) & {tuple(b[:3]) for b in route['blocks']})
