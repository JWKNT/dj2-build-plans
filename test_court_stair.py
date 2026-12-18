"""Verify the profile, guards and both approaches against the clearance survey."""
from pathlib import Path
import json
import unittest

ROOT = Path(__file__).resolve().parent


class CourtStair(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((ROOT / 'court-stair/plan.json').read_text())
        self.path = json.loads((ROOT / 'court-stair/path.json').read_text())
        self.cells = {tuple(b[:3]): b[3] for b in self.plan['blocks']}

    def test_flight(self):
        self.assertEqual(len(self.cells), 30)
        stairs = self.plan['palette']['S']
        self.assertEqual(stairs['properties'], dict(facing='south', half='bottom', shape='straight'))
        self.assertEqual(stairs['id'], 'minecraft:stone_stairs')
        for i in range(6):
            y, z = 9-i, -13-i
            self.assertEqual(self.cells[0,y,z], 'S')
            self.assertEqual(self.cells[-1,y,z], 'E')
            self.assertEqual(self.cells[-1,y+1,z], 'G' if i%2 else 'A')
        self.assertEqual([self.cells[-1,h,-12] for h in (9,10)], ['E','A'])
        self.assertEqual(''.join(self.cells[1,10,z] for z in range(-13,-18,-1)), 'AGADA')

    def test_landings(self):
        path = {tuple(q[:3]): q[3] for q in self.path['route']}
        tops = [(0,9-i,-13-i) for i in range(6)] + [(0,9,-12),(0,3,-19)]
        self.assertEqual(set(path), {(x,y+h,z) for x,y,z in tops for h in (1,2,3)})
        self.assertGreaterEqual(min(path.values()), 8)
        self.assertEqual(self.plan['anchor'], self.path['anchor'])
        self.assertFalse(set(path) & set(self.cells))
        for name in ('loft-stair','roof-walk','court-canopy','north-court'):
            plan = json.loads((ROOT / name / 'plan.json').read_text())
            self.assertEqual(plan['anchor'], self.plan['anchor'])
            cells = {tuple(p[:3]) for p in plan['blocks']}
            self.assertFalse(cells & (set(path) | set(self.cells)))
            if name == 'loft-stair':
                self.assertIn((0,9,-12), cells)

    def test_pier(self):
        data = json.loads((ROOT / 'court-stair/landing.json').read_text())
        self.assertEqual(data['anchor'], self.plan['anchor'])
        self.assertEqual(''.join(self.cells[0,h,-12] for h in range(4,9)), 'BGBGB')
        route = {tuple(p[:3]): p[3] for p in data['route']}
        self.assertEqual(len(route), 9)
        self.assertGreaterEqual(min(route.values()), 8)
        self.assertFalse(set(self.cells) & set(route))
        windows = {(1,y,z) for y in (5,6) for z in (-17,-16,-14,-13)}
        self.assertEqual(set(map(tuple,data['windows'])), windows)
        self.assertFalse(windows & set(self.cells))
