from collections import Counter
import unittest
from test_southeast_arches import source, base
from test_tower_windows import structure


class RepairWalk(unittest.TestCase):
    def setUp(self):
        self.p = source('repair-walk')
        self.blocks = {tuple(row[:3]): row[3] for row in self.p['blocks']}
        self.clear = set(map(tuple, self.p['keep_clear']))

    def test_openings(self):
        p = self.p
        self.assertEqual(p['anchor'], source('plan')['anchor'])
        self.assertTrue(self.clear.isdisjoint(self.blocks))
        self.assertEqual(len(self.clear), 96)
        self.assertEqual(len(p['remove']), 11)
        a, b, c = p['stair_origin']
        window = source('../north-stair/window')
        cells = {(x+a, h+b, z+c): window['palette'][code]
                 for x, h, z, code, _ in window['blocks']}
        stair = {tuple(row[:3]): row[3] for row in p['remove'] if row[4] == 'stairs'}
        self.assertEqual({q: cells[q] for q in cells if q in self.clear}, stair)
        self.assertEqual(Counter(stair.values()), {'chisel:glass@4': 4, 'chisel:tyrian@11': 2})
        self.assertEqual(len([q for q, k in cells.items()
                              if q not in stair and k == 'chisel:glass@4']), 4)
        self.assertTrue(all(tuple(r[:3]) in self.clear for r in p['remove']))

    def test_guarded_walk(self):
        self.assertEqual(len(self.blocks), 73)
        self.assertEqual(Counter(self.blocks.values()), {'S': 18, 'B': 7, 'L': 6, 'E': 42})
        for (x, y, z), code in self.blocks.items():
            if y == 1:
                self.assertEqual(self.blocks[x, 0, z], 'E')
        for x in (-18, -17):
            for z in range(9, 21):
                for h in range(1, 4):
                    self.assertIn((x, h, z), self.clear)
                if z < 20:
                    self.assertIn(self.blocks[x, 0, z], ('B', 'S'))
        for x in range(-18, -12):
            for z in (9, 10):
                self.assertIn((x, 1, z), self.clear)
        for x in (-19, -16):
            for z in range(11, 19):
                self.assertIn(self.blocks[x, 1, z], ('E', 'L'))
        if self.p['status'] == 'Built':
            self.assertEqual(len(self.p['walk']), 32)
            self.assertTrue(all(level >= 8 for _, _, _, level in self.p['walk']))

    def test_structure(self):
        plan = self.p
        doc = structure(base / 'repair-walk.nbt')
        self.assertEqual(doc['size'], [6, 2, 12])
        self.assertEqual(doc['entities'], [])
        self.assertEqual(len(doc['blocks']), len(self.blocks))
        for r, (x, y, z, code, _) in zip(doc['blocks'], plan['blocks']):
            self.assertEqual(r['pos'], [x + 19, y, z - 8])
            name, value = plan['palette'][code].split('@')
            self.assertEqual(doc['palette'][r['state']], {'Name': name, 'Properties': {'variation': value}})
