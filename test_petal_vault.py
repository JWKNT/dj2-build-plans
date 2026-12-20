from collections import Counter
import json
from pathlib import Path
import unittest
from xml.etree import ElementTree
from test_tower_windows import structure


class PetalVault(unittest.TestCase):
    path = Path(__file__).parent / 'me-hub' / 'petal-vault'

    def setUp(self):
        self.plan = json.loads((self.path / 'plan.json').read_text())
        self.survey = json.loads((self.path / 'inspection.json').read_text())
        self.outer = json.loads((self.path / self.survey['outer_plan']).read_text())
        self.inside = {tuple(b[:3]): b[3] for b in self.plan['blocks']}
        self.outside = {tuple(b[:3]): b[3] for b in self.outer['blocks']}

    def test_two_shells(self):
        self.assertEqual(self.plan['anchor'], self.outer['anchor'])
        self.assertEqual(self.plan['status'], 'Built')
        self.assertEqual(self.survey['planned'], 552)
        self.assertEqual(self.survey['verified_outer'], 1173)
        self.assertEqual(len(self.outside), 1173)
        self.assertEqual(len(self.inside), 552)
        self.assertEqual(len(self.survey['placed']), 552)
        self.assertEqual({tuple(p[:3]): p[3] for p in self.survey['placed']}, self.inside)
        self.assertTrue(self.inside.keys().isdisjoint(self.outside))
        self.assertTrue(all((x, h+1, z) in self.outside for x, h, z in self.inside))
        self.assertEqual(Counter(self.inside.values()), dict(E=300, S=120, L=20, C=80, M=32))
        lamps = {tuple(q) for q in self.survey['final_lamps']}
        self.assertEqual(len(lamps), 6)
        for x, y, z in lamps:
            self.assertEqual(y, 10)
            self.assertEqual(self.inside[x, y, z], 'L')
            self.assertEqual(self.outside[x, y+1, z], 'C')

    def test_top_surface(self):
        tops = {}
        for x, y, z in self.outside:
            tops[x, z] = max(y+1, tops.get((x, z), 0))
        self.assertEqual(len(tops), 945)
        reading = self.survey['roof_light']
        self.assertEqual(len(reading), 945)
        self.assertEqual(tops, {(x, z): y for x, y, z, _ in reading})
        self.assertTrue(all(8 <= n <= 15 for x, y, z, n in reading))
        underside = self.survey['underside_light']
        self.assertEqual(len(underside), 552)
        self.assertEqual({(x, y+1, z) for x, y, z, _ in underside}, set(self.inside))
        self.assertTrue(all(8 <= n <= 15 for x, y, z, n in underside))
        doc = ElementTree.parse(self.path / 'progress.svg')
        labels = [int(n.text) for n in doc.findall(".//*[@font-size='11']")]
        self.assertEqual(labels, [r[-1] for r in reading])

    def test_structure(self):
        template = structure(self.path / 'structure.nbt')
        self.assertEqual(template['entities'], [])
        self.assertEqual(len(template['blocks']), 552)
        for block in template['blocks']:
            x, y, z = block['pos']
            code = self.inside.pop((x-15, y+8, z-15))
            tile = self.plan['palette'][code]
            self.assertEqual(template['palette'][block['state']],
                             {'Name': tile['id'], 'Properties': tile['properties']})
        self.assertFalse(self.inside)
