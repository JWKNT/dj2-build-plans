import unittest
import json
from pathlib import Path
from collections import Counter


class TreatedWood(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((Path(__file__).parent / 'oven-gallery' / 'treated-wood.json').read_text())
        self.points = {tuple(c['at']): c['role'] for c in self.plan['cells']}

    def test_clearance(self):
        self.assertEqual(len(self.points), 14)
        self.assertEqual(len(self.plan['cells']), len(self.points))
        self.assertEqual(self.points[0, 0, 0], 'tank')
        self.assertEqual(Counter(self.points.values()), Counter(
            pipe=4, fluxduct=4, supply=1, tank=1, transposer=1, input=1, output=1, cable=1))
        self.assertGreaterEqual(min(h for x, h, z in self.points), -3)

    def test_routes(self):
        for part, route, start in [
                ('pipe', [(0, -1), (0, -2), (0, -3), (1, -3)], 'tank'),
                ('fluxduct', [(4, -1), (4, -2), (4, -3), (3, -3)], 'supply')]:
            self.assertEqual(self.points[route[0][0], 0, 0], start)
            self.assertEqual([self.points[x, h, 0] for x, h in route], [part] * 4)
        self.assertEqual(self.points[2, -3, 0], 'transposer')

    def test_cladding(self):
        panel = self.plan['covers']
        self.assertEqual(panel['finish'], 'chisel:tyrian@13')
        self.assertEqual(len(panel['targets']), 12)
        actual = {(tuple(t['at']), t['face']) for t in panel['targets']}
        expected = {(p, f) for p, role in self.points.items() if role == 'fluxduct'
                    for f in ('north', 'south', 'down') if f != 'down' or p[1] == -3}
        expected.update({((4, -1, 0), 'west'), ((4, -2, 0), 'west')})
        self.assertEqual(actual, expected)

    def test_ports(self):
        self.assertEqual(self.points[2, -3, 1], 'input')
        self.assertEqual(self.points[2, -2, 0], 'output')
        self.assertEqual(self.points[3, -2, 0], 'cable')
        self.assertEqual(self.plan['bus']['side'], 'west')
        self.assertEqual(self.plan['bus']['channels'], 1)
        self.assertEqual(self.plan['machine']['sides'],
                         dict(down=0, up=2, north=0, south=1, west=1, east=0))
        self.assertTrue(self.plan['machine']['autoInput'] and self.plan['machine']['autoOutput'])
        for role, face in [('input', 'south'), ('output', 'north')]:
            drawer = self.plan['drawers'][role]
            self.assertEqual(drawer['front'], face)
            self.assertTrue(drawer['locked'])
            self.assertFalse(drawer['void'])


if __name__ == '__main__':
    unittest.main()
