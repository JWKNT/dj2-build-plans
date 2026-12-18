"""Ensure the service ladder fits within the east gallery stair core."""
import gzip
import json
from pathlib import Path
import unittest

SITE = Path(__file__).parent / 'east-machine-gallery'


def read(name):
    return json.loads((SITE / name).read_text())


class ServiceHatch(unittest.TestCase):
    def test_access(self):
        depths = read('depths.json')
        deck = read('plan.json')
        hatch = read(depths['access'])
        self.assertEqual(deck['anchor'], hatch['anchor'])
        self.assertEqual(depths['axes'], hatch['axes'])
        shell = {tuple(r[:3]): r[3] for r in deck['blocks']}
        new = {tuple(r[:3]): r[3] for r in hatch['blocks']}
        self.assertEqual(len(new), len(hatch['blocks']))
        self.assertEqual(len(new), 60)
        self.assertEqual([[*q, shell[q]] for q in new if q in shell], hatch['remove'])
        self.assertEqual(hatch['remove'], [[80, 0, 9, 'S']])
        self.assertTrue(set(new).isdisjoint(tuple(r[:3]) for r in depths['treads']))
        self.assertEqual(shell[80, 0, 8], 'L')
        self.assertEqual(new[80, 1, 9], 'H')
        self.assertEqual(hatch['properties']['H'], dict(facing='east', half='bottom', open='false'))
        self.assertEqual({q for q, k in new.items() if k == 'R'},
                         {(80, h, 9) for h in range(-34, 1)})
        self.assertEqual({q for q, k in new.items() if k == 'L'},
                         {(80, 4, 7), (80, 4, 9), (79, 4, 8), (81, 4, 8)})
        raw = gzip.decompress((SITE / 'hatch.nbt').read_bytes())
        for code in set(new.values()):
            self.assertIn(hatch['palette'][code].split('@')[0].encode(), raw)

    def test_hillside(self):
        depth = read('depths.json')
        arch = read(depth['hillside'])
        ladder = read(depth['access'])
        self.assertEqual(arch['anchor'], ladder['anchor'])
        self.assertEqual(arch['axes'], ladder['axes'])
        built = {tuple(row[:3]): row[3] for row in arch['blocks']}
        opening = set(map(tuple, arch['keep_clear']))
        self.assertEqual(len(built), 15)
        self.assertEqual(len(opening), 9)
        self.assertTrue(opening.isdisjoint(built))
        self.assertEqual({q for q, k in built.items() if k == 'L'},
                         {(79, -35, 10), (81, -35, 10), (80, -31, 10)})
        reserved = set(built) | opening
        self.assertTrue(reserved.isdisjoint(tuple(row[:3]) for row in ladder['blocks']))
        for x, y, z, _ in depth['treads']:
            self.assertTrue(reserved.isdisjoint((x, y + h, z) for h in range(4)))
        self.assertIn([78, -30, 10, None], depth['treads'])
        raw = gzip.decompress((SITE / 'hillside.nbt').read_bytes())
        for k in set(built.values()):
            self.assertIn(arch['palette'][k].split('@')[0].encode(), raw)
