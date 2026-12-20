"""Check the gallery skylight against the arcade and the installed lighting."""
from collections import Counter
import hashlib
import unittest
from xml.etree import ElementTree

from test_service_hatch import SITE, read
from test_tower_windows import structure


class GallerySkylight(unittest.TestCase):
    def setUp(self):
        self.plan = read('skylight.json')
        self.cells = {tuple(row[:3]): row[3] for row in self.plan['blocks']}

    def test_alignment(self):
        for key in ('anchor', 'axes'):
            self.assertEqual(self.plan[key], read('plan.json')[key])
        for filename in ('plan', 'counter-canopy', 'south-arcade', 'service-cabinets', 'hatch-arcade',
                         'service-canopy', 'service-bridge', 'hatch-gable'):
            other = {tuple(row[:3]) for row in read(filename + '.json')['blocks']}
            self.assertFalse(other & self.cells.keys(), filename)
        south = {tuple(row[:3]): row[3] for row in read('south-arcade.json')['blocks']}
        combined = dict(self.cells)
        for x in range(64, 77):
            if x % 4:
                pos = x, 5, 4
                self.assertEqual(south[pos], 'L' if x % 4 == 2 else 'S')
                combined[pos] = south[pos]
            else:
                self.assertEqual(self.cells[x, 8, 0], 'L')
                for s in range(1, 5):
                    for h in range(5, 9):
                        self.assertEqual(self.cells.get((x, h, -s)), self.cells.get((x, h, s)))
            for s in range(-4, 5):
                top = min(8, 9 - abs(s))
                self.assertIn((x, top, s), combined)
                if x % 4 and s != 4:
                    self.assertEqual(self.cells[x, top, s], 'T' if s % 2 else 'G')

    def test_clearance_and_light(self):
        floor = {(x, 1, s) for x in range(64, 77) for s in range(-3, 4)}
        roof = {(x, min(9, 10 - abs(s)), s) for x in range(64, 77) for s in range(-4, 5)}
        for key, samples in [('floor_light', floor), ('roof_light', roof)]:
            measured = self.plan[key]
            self.assertEqual(len(measured), len(samples))
            self.assertEqual(samples, {(x, h, z) for x, h, z, n in measured if 8 <= n <= 15})
        self.assertFalse(roof & self.cells.keys())
        self.assertTrue(all((x, h, s) not in self.cells for x, _, s in floor for h in range(1, 5)))

    def test_export(self):
        p = self.plan
        self.assertEqual(Counter(self.cells.values()), dict(E=16, S=16, B=16, L=12, T=36, G=36))
        self.assertEqual(Counter(p['palette'][c]['item'] for c in self.cells.values()), p['inventory'])
        f = SITE / 'skylight.nbt'
        self.assertEqual(hashlib.sha256(f.read_bytes()).hexdigest(), p['sha256'])
        doc = structure(f)
        self.assertEqual(doc['size'], [13, 4, 9])
        self.assertEqual(len(doc['blocks']), 132)
        self.assertEqual(len(p['blocks']), 132)
        for row, block in zip(p['blocks'], doc['blocks']):
            self.assertEqual([x+y for x, y in zip(p['bounds'][0], block['pos'])], row[:3])
            spec = p['palette'][row[3]]
            self.assertEqual(doc['palette'][block['state']], {'Name': spec['id'], 'Properties': spec['properties']})
        ElementTree.parse(SITE / 'skylight.svg')
