import json
from pathlib import Path
import unittest


class ShowerWindow(unittest.TestCase):
    def test_lintel_and_clearance(self):
        root = Path(__file__).parent
        def load(folder):
            doc = json.loads((root / folder / 'plan.json').read_text())
            cells = {(x, y, z): c for x, y, z, c, _ in doc['blocks']}
            self.assertEqual(len(cells), len(doc['blocks']))
            return doc, cells

        plan, glass = load('east-passage/shower-window')
        self.assertEqual(glass, {(12, 2, -4): 'A', (12, 3, -4): 'V', (12, 4, -4): 'V'})
        for name in ['east-passage', 'east-passage/shower-steps', 'dawn-corner', 'east-lights']:
            doc, grid = load(name)
            self.assertEqual(doc['anchor'], plan['anchor'])
            self.assertTrue(grid.keys().isdisjoint(glass))
            if name == 'east-lights':
                self.assertEqual(grid[12, 5, -4], 'B')
            if name == 'dawn-corner':
                for letter in ['A', 'V']:
                    for field in ['id', 'meta', 'properties']:
                        self.assertEqual(plan['palette'][letter][field], doc['palette'][letter][field])
