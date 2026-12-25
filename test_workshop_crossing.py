import json
import unittest
from collections import Counter
from pathlib import Path

home = Path(__file__).parent / 'workshop-crossing'


class WorkshopCrossing(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((home / 'plan.json').read_text())
        self.floor = {(x, z): c for x, y, z, c, phase in self.plan['blocks'] if y == 0}

    def test_materials(self):
        self.assertEqual(len(self.plan['blocks']), 130)
        self.assertEqual(Counter(self.floor.values()), dict(B=16, S=22, E=36, L=7, A=16, T=33))
        self.assertEqual({q for q, c in self.floor.items() if c == 'L'}, {(10, 24), (1, 28), (5, 28), (7, 28), (9, 28), (1, 32), (5, 32)})
        self.assertTrue({(5, 24), (4, 25)}.isdisjoint(self.floor))

    def test_open_span(self):
        for x in range(5, 11):
            for z in (26, 27):
                self.assertEqual(self.plan['palette'][self.floor[x, z]]['id'], 'chisel:cobblestone')
        for z, expected in enumerate(['EBBE', 'BSSB', 'SBBS', 'BSSB', 'TTTT'], 22):
            self.assertEqual(''.join(self.floor[x, z] for x in range(6, 10)), expected)

    def test_stone_band(self):
        self.assertEqual(self.plan['revision'], 2)
        self.assertTrue(all(self.floor[x, 29] == 'A' for x in range(-1, 11)))
        self.assertTrue(all(self.floor[x, z] == 'T' for x in range(5, 11) for z in [26, 27]))
        self.assertEqual(self.plan['palette']['F']['count'], 0)
        self.assertEqual(self.plan['palette']['P']['count'], 0)
        self.assertEqual(len(self.plan['changes']), 27)
        steps = 0
        changed = set()
        for x, y, z, key, note in self.plan['changes']:
            old, new = (self.plan['palette'][k] for k in (key, self.floor[x,z]))
            self.assertEqual(old['id'], 'chisel:cobblestone')
            self.assertEqual(new['id'], old['id'])
            self.assertNotEqual(old['meta'], new['meta'])
            steps += abs(new['meta'] - old['meta'])
            changed.add((x, z))
        self.assertEqual((len(changed), steps), (27, 33))

    def test_approach(self):
        south = json.loads((home.parent/'garden-lift-walk'/'plan.json').read_text())
        edge = {x for x,y,z,c,phase in south['blocks'] if z == 35}
        self.assertEqual(edge, set(range(-2, 9)))
        self.assertTrue(all((x,34) in self.floor and (x,35) not in self.floor for x in range(-1,9)))
        for x in range(-2,11):
            self.assertEqual(self.floor.get((x,30)), self.floor.get((x,34)))
            self.assertEqual(self.floor.get((x,31)), self.floor.get((x,33)))

    def test_clearance(self):
        obs = json.loads((home / 'walk.json').read_text())
        self.assertEqual(obs['clear_height'], 2)
        self.assertEqual({(x, z) for x, z, light in obs['rows'] if light >= 8},
                         {(x, z) for x in range(6, 10) for z in range(19, 36)})
        self.assertGreaterEqual(obs['studio'][2], 12)

    def test_shared_studio_edge(self):
        studio = json.loads((home.parent / 'studio-entrance' / 'plan.json').read_text())
        edge = {(13+x, 23+z): c for x, y, z, c, phase in studio['blocks'] if not y and x == -3}
        self.assertEqual(len(edge), 5)
        for cell, c in edge.items():
            a = studio['palette'][c]
            b = self.plan['palette'][self.floor[cell]]
            for key in ['id', 'meta', 'properties']:
                self.assertEqual(a[key], b[key])

    def test_actual_variations(self):
        expected = {'B': ('tyrian', 11), 'S': ('tyrian', 15), 'E': ('tyrian', 13),
                    'L': ('glowstone1', 15), 'F': ('cobblestone', 5),
                    'A': ('cobblestone', 6), 'P': ('cobblestone', 8), 'T': ('cobblestone', 7)}
        for code, (block, meta) in expected.items():
            entry = self.plan['palette'][code]
            self.assertEqual((entry['id'], entry['meta']), ('chisel:' + block, meta))
            self.assertEqual(entry['properties'], {'variation': str(meta)})
