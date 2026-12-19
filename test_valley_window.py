"""Verify the filled opening and the two inner rails at the gallery turn."""
from pathlib import Path
import json
import unittest


class ValleyWindow(unittest.TestCase):
    def test_landing(self):
        root = Path(__file__).parent / 'harvest-switchback'
        plan = json.loads((root / 'valley-window/plan.json').read_text())
        grid = {tuple(row[:3]): row[3] for row in plan['blocks']}
        self.assertEqual(len(grid), 12)
        self.assertEqual(len(plan['blocks']), 12)
        for z, row in enumerate(('SGS', 'GAG', 'GAG', 'SGS'), start=-17):
            self.assertEqual(''.join(grid[x, -6, z] for x in range(8, 11)), row)
        west = {(7, -5, z) for z in range(-18, -13)}
        north = {(x, -5, -18) for x in range(8, 11)}
        header = {(x, -3, -18) for x in range(8, 11)}
        self.assertEqual(len(plan['changes']), 11)
        self.assertEqual({tuple(q[:3]) for q in plan['changes'] if q[3] == 'R'}, west | north | header)
        self.assertEqual(plan['palette']['R']['meta'], 13)
        for path in [root, root / 'lantern-wall']:
            other = json.loads((path / 'plan.json').read_text())
            self.assertEqual(plan['anchor'], other['anchor'])
            self.assertFalse((set(grid) | west | north | header) & {tuple(q[:3]) for q in other['blocks']})
