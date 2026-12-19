import json
from pathlib import Path
import unittest


class TwinLights(unittest.TestCase):
    def test_three_lanes(self):
        root = Path(__file__).parent / 'hub-service-walk'
        original = json.loads((root / 'plan.json').read_text())
        plan = json.loads((root / 'twin-lights/plan.json').read_text())
        self.assertEqual(original['anchor'], plan['anchor'])
        old = {tuple(row[:3]): row[3] for row in original['blocks']}
        deck = {tuple(row[:3]): row[3] for row in plan['blocks']}
        lift = {tuple(row[:3]): row[3] for row in plan['changes']}
        self.assertFalse(old.keys() & deck.keys())
        self.assertEqual(len(deck), 46)
        self.assertEqual({q: c for q, c in deck.items() if q[2] == 21}, {
            (3, -4, 21): 'A', (7, -4, 21): 'A', (7, -3, 21): 'R', (7, -2, 21): 'R'})
        self.assertFalse(any((x, y, 21) in deck for x in (4, 5, 6) for y in range(-5, -1)))
        self.assertEqual(lift.pop((3, -4, 21)), 'T')
        self.assertEqual(lift.pop((6, -4, 21)), 'T')
        self.assertEqual(lift.pop((6, -5, 21)), 'F')
        self.assertEqual(lift, {(5, -5, z): 'R' for z in range(6, 22)})
        self.assertEqual(plan['palette']['R']['meta'], original['palette']['E']['meta'])
        self.assertEqual(plan['palette']['A']['id'], 'divinerpg:aqua_lamp')
        for z in range(7, 21):
            self.assertEqual(old[5, -5, z], 'E')
            self.assertEqual(old[5, -6, z], 'E')
            self.assertEqual(deck[6, -6, z], 'S')
            self.assertEqual(deck[7, -6, z], 'R')
            self.assertEqual(deck[7, -5, z], 'A' if old[4, -6, z] == 'L' else 'R')
            self.assertEqual(old[4, -6, z] == 'L', z in (9, 15, 20))
            self.assertEqual((3, -5, z) in old, z != 15)
