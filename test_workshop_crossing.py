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
        self.assertEqual(len(self.plan['blocks']), 50)
        self.assertEqual(Counter(self.floor.values()), dict(B=8, S=8, E=12, L=2, A=12, P=6, F=2))
        self.assertEqual({q for q, c in self.floor.items() if c == 'L'}, {(10, 24), (7, 28)})
        self.assertTrue({(5, 24), (4, 25), (5, 28), (9, 28)}.isdisjoint(self.floor))

    def test_open_span(self):
        for x in range(5, 11):
            for z in (26, 27):
                self.assertEqual(self.plan['palette'][self.floor[x, z]]['id'], 'chisel:cobblestone')
        for z, expected in enumerate(['EBBE', 'BSSB', 'SBBS', 'BSSB', 'AFFA'], 22):
            self.assertEqual(''.join(self.floor[x, z] for x in range(6, 10)), expected)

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
                    'A': ('cobblestone', 6), 'P': ('cobblestone', 8)}
        for code, (block, meta) in expected.items():
            entry = self.plan['palette'][code]
            self.assertEqual((entry['id'], entry['meta']), ('chisel:' + block, meta))
            self.assertEqual(entry['properties'], {'variation': str(meta)})
