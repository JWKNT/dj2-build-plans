import json
from pathlib import Path
import unittest


class BlueBay(unittest.TestCase):
    def test_open_walk_and_continuous_rail(self):
        path = Path(__file__).parent / 'hub-drawer-gallery' / 'north-service'
        old = json.loads((path / 'plan.json').read_text())
        bay = json.loads((path / 'blue-bay' / 'plan.json').read_text())
        self.assertEqual(old['anchor'], bay['anchor'])
        cells = {tuple(q[:3]): q[3] for q in old['blocks']}
        self.assertEqual(len(bay['blocks']), 26)
        self.assertEqual(len(bay['changes']), 10)
        for x, y, z, code, _ in bay['blocks']:
            self.assertNotIn((x, y, z), cells)
            cells[x, y, z] = code
        for x, y, z, code, _ in bay['changes']:
            self.assertEqual(cells.pop((x, y, z)), code)
            self.assertEqual((abs(x - 1), y, code), (1, -5, 'E'))
            self.assertIn(-z, range(11, 16))
        walk = set()
        for north, half in enumerate((0, 1, 2, 2, 2, 1, 0), start=10):
            for x in range(1 - half, 2 + half):
                self.assertIn(cells[x, -6, -north], ('L', 'S', 'E'))
                self.assertNotIn((x, -5, -north), cells)
                walk.add((x, -north))
            for side in (-1, 1):
                x = 1 + side * (half + 1)
                self.assertEqual(cells[x, -6, -north], 'E')
                edge = 'M' if half == 0 else 'B' if north == 13 else 'E'
                self.assertEqual(cells[x, -5, -north], edge)
        self.assertEqual(cells[1, -6, -13], 'L')
        self.assertEqual(len(walk), 23)
        for x, z in walk:
            if z in (-10, -16):
                continue
            for a, b in ((x-1, z), (x+1, z), (x, z-1), (x, z+1)):
                if (a, b) not in walk:
                    self.assertIn((a, -5, b), cells)
