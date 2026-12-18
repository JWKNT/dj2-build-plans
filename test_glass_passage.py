"""Verify the canopy-side turn, daylight strip and retained east barrier."""
import json
from collections import Counter
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parent


class Passage(unittest.TestCase):
    def setUp(self):
        folder = ROOT / 'glass-passage'
        plan = json.loads((folder / 'plan.json').read_text())
        convert = json.loads((folder / 'conversion.json').read_text())
        self.assertEqual(plan['anchor'], convert['anchor'])
        self.blocks = {tuple(b[:3]): b[3] for b in plan['blocks']}
        self.walk = set(map(tuple, convert['open_after_conversion']))
        self.rails = set(map(tuple, convert['recover_after_guards']))
        self.keep = set(map(tuple, convert['retain']))

    def test_walk(self):
        self.assertEqual(Counter(self.blocks.values()), dict(G=23, B=5, L=2, A=27, R=17))
        self.assertEqual({q for q,k in self.blocks.items() if k == 'G'}, {(x,3,-21) for x in range(-3,20)})
        self.assertEqual(self.rails, {(x,4,-20) for x in range(-3,19)})
        self.assertEqual(self.keep, {(19,4,-20)})
        self.assertLessEqual(self.rails, self.walk)
        self.assertEqual(len(self.walk), 60)
        self.assertFalse(self.walk & self.keep)
        for x,y,z in self.walk:
            self.assertIn(self.blocks[x,y-1,z], 'ARG')
            for dy in range(3):
                self.assertNotIn((x,y+dy,z), self.blocks)
        for x in range(-3,19):
            self.assertEqual({z for a,h,z in self.walk if x==a},
                             {-20,-19} if x < 3 else {-21,-20,-19})

    def test_sides(self):
        self.assertEqual([self.blocks[x,4,-21] for x in range(-3,3)], list('BLBBLB'))
        self.assertEqual(self.blocks[19,4,-21], 'B')
        for project in ('court-canopy','court-stair','north-court'):
            plan = json.loads((ROOT / project / 'plan.json').read_text())
            other = {tuple(b[:3]) for b in plan['blocks']}
            self.assertFalse(other & (self.rails | self.walk | set(self.blocks)))

    def test_lighting(self):
        d = ROOT / 'glass-passage'
        light = json.loads((d / 'lighting.json').read_text())
        plan = json.loads((d / 'plan.json').read_text())
        self.assertEqual(light['anchor'], plan['anchor'])
        self.assertEqual(len(light['upper']), 60)
        self.assertEqual({tuple(p[:3]) for p in light['upper']}, self.walk)
        self.assertGreaterEqual(min(p[3] for p in light['upper']), 8)
        self.assertEqual({tuple(p[:3]) for p in light['lower']}, {(x,-2,-21) for x in range(11,20)})
        self.assertTrue(all(8 <= p[4] <= 15 for p in light['lower']))
