from collections import Counter
import json
from pathlib import Path
import unittest


class MillStair(unittest.TestCase):
    def test_clearance(self):
        root = Path(__file__).parent
        iris = root / 'aster-iris'
        stair = json.loads((iris / 'mill-stair/plan.json').read_text())
        plan = {tuple(b[:3]): b[3] for b in stair['blocks']}
        self.assertEqual(Counter(plan.values()), dict(E=80, S=26, N=12, V=12, A=5))
        limits = set()
        for directory in [iris, root / 'me-hub/southwest-workshop/service-deck']:
            deck = json.loads((directory / 'plan.json').read_text())
            tiles = {tuple(b[:3]): b[3] for b in deck['blocks']}
            self.assertTrue(tiles.keys().isdisjoint(plan))
            limits.update(tuple(b[:3]) for b in stair['changes'] if tiles.get(tuple(b[:3])) == 'E')
        self.assertEqual(limits, {(x, 1, 3) for x in (-21, -20)} | {(-14, -5, z) for z in (5, 6, 7)})
        for z in range(4, 10):
            h = 4 - z
            for x in (-21, -20):
                self.assertEqual(plan[x, h, z], 'N')
                self.assertEqual(plan[x, h - 1, z], 'E')
            for x in (-22, -19):
                self.assertEqual(plan[x, h + 2, z], 'V')
                self.assertEqual(plan[x, h + 1, z], 'A' if z == 7 else 'E')
        walk = [(x, h, z) for (x, h, z), k in plan.items() if k in ('S', 'N') or k == 'A' and h == -6]
        self.assertEqual(len(walk), 41)
        for x, h, z in walk:
            self.assertTrue(all((x, y, z) not in plan for y in range(h + 1, h + 4)))

    def test_waterwheel_frame(self):
        root = Path(__file__).parent / 'mill-stair'
        stair = json.loads((root / 'plan.json').read_text())
        frame = json.loads((root / 'wheel.json').read_text())
        self.assertEqual(frame['anchor'], stair['anchor'])
        new = {(x, y, z): key for x, y, z, key, _ in frame['blocks']}
        old = {tuple(row[:3]) for row in frame['previous']}
        clear = {tuple(row) for row in frame['opening']}
        self.assertEqual(len(old), 11)
        self.assertEqual(Counter(new.values()), dict(S=6, B=4, L=2))
        self.assertEqual(clear, {(-2, y, z) for y in (2, 3, 4) for z in (-5, -4, -3)})
        self.assertEqual(old & clear, {(-2, y, -4) for y in (2, 3, 4)})
        self.assertTrue(clear.isdisjoint(new))
        self.assertEqual(new.keys() | clear | old,
                         {(-2, y, z) for y in range(1, 6) for z in range(-6, -1)
                          if y not in (1, 5) or z not in (-6, -2)})
        self.assertTrue((new.keys() | clear).isdisjoint(tuple(b[:3]) for b in stair['blocks']))
        self.assertEqual({q for q, c in new.items() if c == 'L'}, {(-2, 3, -6), (-2, 3, -2)})

    def test_mill_infill(self):
        root = Path(__file__).parent / 'mill-stair'
        data = json.loads((root / 'infill.json').read_text())
        stair = json.loads((root / 'plan.json').read_text())
        frame = json.loads((root / 'wheel.json').read_text())
        self.assertEqual(stair['anchor'], data['anchor'])
        self.assertEqual(data['palette']['Z'], 'chisel:glass@9')
        glass = {tuple(q[:3]) for q in data['blocks'] if q[3] == 'Z'}
        self.assertEqual(glass, {(-1, 0, -6), (-1, 0, -5)})
        self.assertTrue(glass.isdisjoint(tuple(q[:3]) for q in stair['blocks'] + frame['blocks']))
        self.assertEqual(len({(x, z) for x, z, _ in frame['walk']}), 13)
        self.assertTrue(all(8 <= light <= 15 for x, z, light in frame['walk']))
        self.assertEqual(frame['status'], 'Built')
