from collections import Counter
import gzip
import json
from pathlib import Path
import unittest
from xml.etree import ElementTree

ROOT = Path(__file__).parent / 'harvest-flumes'


class HarvestFlumes(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((ROOT / 'plan.json').read_text())
        self.wire = json.loads((ROOT / 'wiring.json').read_text())
        self.cells = {tuple(r[:3]): r[3] for r in self.plan['blocks']}
        self.points = set(map(tuple, self.wire['points']))

    def test_finish(self):
        for key in ('anchor', 'axes', 'revision'):
            self.assertEqual(self.wire[key], self.plan[key])
        self.assertEqual(self.plan['changes'], [])
        self.assertEqual(len(self.plan['blocks']), 48)
        self.assertEqual(Counter(self.cells.values()), dict(B=26, L=8, S=2, M=12))
        for x in (-7, 7):
            self.assertEqual([self.cells[x, y, -2] for y in range(-1, 2)], list('SLB'))
        self.assertFalse(self.points.intersection(self.cells))
        self.assertEqual(self.wire['lift'], [9, -2, -1])
        for y in (-1, 0):
            self.assertNotIn((9, y, -1), self.points | self.cells.keys())
        self.assertGreaterEqual(self.wire['light']['minimum'], 8)
        data = gzip.decompress((ROOT / 'structure.nbt').read_bytes())
        for word in (b'enderio:', b'thermaldynamics:', b'minecraft:air', b'facade', b'cover'):
            self.assertNotIn(word, data)
        for row in self.plan['palette'].values():
            self.assertIn(row['id'].encode(), data)
        for image in ROOT.glob('*.svg'):
            ElementTree.parse(image)

    def test_shared_run(self):
        expect = {(x, 1, 1) for x in range(-8, 9)}
        for s in (-1, 1):
            expect.update((s*8, 1, z) for z in range(-10, 1))
            expect.update((s*9, 1, z) for z in range(-13, -9))
            expect.add((s*9, 0, -13))
        expect.update((x, -1, 1) for x in range(-1, 2))
        expect.update({(-1, 0, 1), (0, 1, 2), (0, 2, 2), (-1, 2, 2), (-1, 2, 3)})
        self.assertEqual(self.points, expect)
        self.assertEqual(len(self.wire['points']), 57)
        self.assertEqual(self.wire['covers'] + self.wire['facades'], [])

    def test_ports(self):
        ports = {(tuple(p['at']), p['face']): p for p in self.wire['ports']}
        self.assertEqual(len(ports), 12)
        self.assertTrue(all(q in self.points for q, face in ports))
        for sign, color, face in ((-1, 'brown', 'east'), (1, 'purple', 'west')):
            draw = ports[(sign, -1, 1), 'north']
            end = ports[(9*sign, 0, -13), face]
            self.assertEqual((draw['mode'], draw['color'], draw['signal']), ('INPUT', color, 'IGNORE'))
            self.assertEqual((end['mode'], end['color'], end['signal']), ('OUTPUT', color, 'NEVER'))
        self.assertEqual(ports[(0, 1, 2), 'south']['color'], 'cyan')
        isolated = {((x, 1, 1), 'north') for x in range(-3, 1)}
        isolated.update({((-1, 0, 1), 'north'), ((0, -1, 1), 'north'), ((0, -1, 1), 'south')})
        self.assertEqual({k for k, p in ports.items() if p['mode'] == 'DISABLED'}, isolated)
