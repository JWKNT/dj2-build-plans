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
        self.assertEqual(len(deck), 42)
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
