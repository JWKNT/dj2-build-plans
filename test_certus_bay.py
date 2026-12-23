import json
import math
from pathlib import Path
from unittest import TestCase


class CertusBay(TestCase):
    def setUp(self):
        root = Path(__file__).parent / 'hub-service-walk' / 'excavator'
        self.plan = json.loads((root / 'certus.json').read_text())
        self.oil = json.loads((root / 'oilgravel.json').read_text())
        self.blocks = {(x, y, z): k for x, y, z, k in self.plan['blocks']}

    def test_rotation(self):
        self.assertEqual(len(self.blocks), 68)
        self.assertEqual(self.blocks, {(-x, y, -z): k for x, y, z, k in self.oil['blocks']})
        self.assertEqual(self.plan['palette'], self.oil['palette'])
        self.assertEqual(set(map(tuple, self.plan['supports'])),
                         {(-x, y, -z) for x, y, z in self.oil['supports']})
        self.assertEqual(self.plan['hammer'], {'block': [4, 0, 0], 'face': 'east'})
        self.assertEqual(self.blocks[4, 0, 0], 'H')

    def test_access(self):
        p = self.plan
        deck = p['deck']
        self.assertEqual(len(deck['rows']), 13)
        self.assertTrue(all(len(row) == 17 and set(row) <= set(deck['palette']) for row in deck['rows']))
        west, y0, north = deck['first']
        occupied = {(x, y, z) for x, y, z, _ in p['console']['survey']}
        lamp = tuple(p['console']['testLamp'])
        self.assertEqual(occupied.intersection(self.blocks), {lamp})
        self.assertEqual(self.blocks[lamp], 'R')
        out = p['output']
        service = {tuple(out[k]) for k in ('drawer', 'bus')} | set(map(tuple, out['reservedPost']))
        service.add(tuple(p['power']['connector']))
        works = set(self.blocks) | set(map(tuple, p['supports']))
        self.assertEqual(len(works), 80)
        self.assertFalse(service & (works | occupied))
        self.assertTrue(all(west <= x < west + 17 and north <= z < north + 13 and y > y0
                            for x, y, z in works | occupied | service))
        for x, y, z in p['staging'].values():
            self.assertEqual(y, y0 + 1)
            self.assertFalse(any((x, v, z) in works | occupied | service for v in range(y, 5)))

    def test_power(self):
        p = self.plan['power']
        self.assertLess(math.dist(p['source'], p['relay']), 16)
        self.assertLess(math.dist(p['relay'], p['connector']), 16)
        self.assertEqual(p['connector'], [3, -1, -2])
        self.assertIn((3, -1, -1), self.blocks)
