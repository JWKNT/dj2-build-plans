"""Check that the route to the east fan stays outside the live room."""
from collections import Counter
import unittest
from xml.etree import ElementTree

from test_service_hatch import SITE, read
from test_tower_windows import structure


class EastFanPassage(unittest.TestCase):
    def test_path(self):
        d = read('ninefold-rear.json')
        self.assertEqual(d['anchor'], read('ninefold-turn.json')['anchor'])
        p = d['walk']
        self.assertEqual(len(p), 25)
        self.assertEqual(p[0], [82, -121, 10])
        self.assertEqual(p[-1], [87, -121, 29])
        for (x, y, z), (u, v, w) in zip(p, p[1:]):
            self.assertEqual(abs(x-u) + abs(z-w), 1)
            self.assertLessEqual(abs(y-v), 1)
        changed = {tuple(b[:3]) for b in d['blocks']}
        for x, y, z in p[1:]:
            self.assertIn((x, y, z), changed)
            self.assertIn((x, y+1, z), changed)
            self.assertNotIn((x, y-1, z), changed)
        self.assertTrue(all(x > 84 or z < 25 for x, y, z in changed))
        self.assertTrue(all(x > 83 or z < 13 for x, y, z in changed))
        for k in ('access_cover', 'fan', 'lever_support'):
            self.assertNotIn(tuple(d[k]), changed)
        self.assertEqual(d['fan'], [84, -121, 29])
        self.assertEqual(d['part'], 'mob_grinding_utils:fan_upgrade@0')
        self.assertEqual((d['slot'], d['count']), (0, 3))
        self.assertEqual(Counter(r[-1].split('[')[0] for r in d['previous']),
                         {'undergroundbiomes:igneous_stone': 51, 'minecraft:dirt': 4})
        for key in ('tread_lighting_prediction', 'measured_foot_light'):
            if key == 'measured_foot_light' and d['status'] != 'Built':
                continue
            self.assertEqual(len(d[key]), len(p))
            self.assertGreaterEqual(min(d[key]), 8)
        if d['status'] == 'Built':
            self.assertEqual(d['airflow_cells_inclusive'], [[79, -121, 26], [83, -121, 32]])
            self.assertEqual(d['verified_slot'], [0, d['part'], 3])

    def test_reference(self):
        d = read('ninefold-rear.json')
        nbt = structure(SITE / 'ninefold-rear.nbt')
        self.assertEqual(nbt['entities'], [])
        self.assertEqual(nbt['size'], [5, 4, 20])
        self.assertEqual(len(nbt['blocks']), 55)
        self.assertEqual(d['counts'], {'L': 3, 'A': 49, 'T': 3})
        low = d['bounds'][0]
        for row, src in zip(nbt['blocks'], d['blocks']):
            self.assertEqual([v+x for v, x in zip(row['pos'], low)], src[:3])
            self.assertEqual(nbt['palette'][row['state']]['Name'], d['palette'][src[3]].split('@')[0])
        self.assertTrue(ElementTree.parse(SITE / 'ninefold-rear.svg').getroot().tag.endswith('svg'))
