import json
from pathlib import Path
import unittest


class PlinthStars(unittest.TestCase):
    def test_outward_faces(self):
        root = Path(__file__).parent / 'aster-plinth'
        faces = json.loads((root/'faces.json').read_text())
        plan = json.loads((root/'plan.json').read_text())
        stock = {tuple(b[:3]): b[3] for b in plan['blocks']}
        pairs = {}
        self.assertEqual(len(faces), 16)
        for f in faces:
            x, y, z = f['offset']
            self.assertEqual((abs(x), abs(z)), (2, 2))
            self.assertIn(f['face'], ('west' if x < 0 else 'east', 'north' if z < 0 else 'south'))
            self.assertEqual(f['depth'], 1)
            base, star = {1: 'LC', 2: 'CL'}[y]
            self.assertEqual(stock[x, y, z], base)
            rows = f['rows']
            self.assertEqual(len(rows), 16)
            self.assertEqual(rows, rows[::-1])
            for i, row in enumerate(rows):
                self.assertEqual(len(row), 16)
                self.assertEqual(row, row[::-1])
                self.assertLessEqual(set(row), set('CL'))
                self.assertEqual(row[:2], base*2)
                if i < 2:
                    self.assertEqual(row, base*16)
            mask = [i for i,c in enumerate(''.join(rows)) if c == star]
            self.assertEqual(len(mask), 56)
            pairs.setdefault((x, z, f['face']), {})[y] = mask
        self.assertEqual(len(pairs), 8)
        for pair in pairs.values():
            self.assertEqual(pair[1], pair[2])
