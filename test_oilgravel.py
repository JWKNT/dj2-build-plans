import json
import math
from pathlib import Path
from unittest import TestCase


class Oilgravel(TestCase):
    def setUp(self):
        folder = Path(__file__).parent / 'hub-service-walk/excavator'
        self.plan = json.loads((folder / 'oilgravel.json').read_text())
        self.coal = json.loads((folder / 'north.json').read_text())

    def test_turn_and_access(self):
        oil = self.plan
        rotated = {(z, y, -x): self.coal['palette'][key]
                   for x, y, z, key in self.coal['blocks']}
        actual = {(x, y, z): oil['palette'][key] for x, y, z, key in oil['blocks']}
        self.assertEqual(len(actual), 68)
        self.assertEqual(rotated, actual)
        self.assertEqual(oil['hammerFace'], 'west')
        self.assertEqual(len(set(map(tuple, oil['supports']))), 12)
        self.assertFalse(set(map(tuple, oil['supports'])) & actual.keys())
        self.assertEqual(oil['console']['ticks'], 840)
        self.assertAlmostEqual(sum(oil['mix'].values()), 1)
        for name, port in [('powerSpan', 'power'), ('signalSpan', 'receiver')]:
            source, dest = oil[name]
            self.assertEqual(dest, oil['ports'][port])
            self.assertLess(math.dist(source, dest), 16)
