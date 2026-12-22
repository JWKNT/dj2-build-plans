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

    def test_core_survey(self):
        from xml.etree import ElementTree
        folder = Path(__file__).parent / 'hub-service-walk/excavator'
        data = json.loads((folder / 'cores.json').read_text())
        by_cell = {tuple(r['position']): r for r in data['records']}
        self.assertEqual(len(by_cell), len(data['records']))
        unknown = set(map(tuple, data['unmapped']))
        self.assertFalse(unknown.intersection(by_cell))
        self.assertEqual(unknown.union(by_cell), {(i, j) for i in range(-2, 3) for j in range(-2, 3)})
        self.assertEqual(by_cell[0, 0]['name'], 'Oilgravel')
        self.assertEqual(by_cell[0, 1]['name'], 'Iron')
        self.assertEqual(by_cell[-1, 2]['name'], 'Magnetite')
        self.assertEqual(by_cell[-1, 2]['mix'], {'oreIron': .85, 'oreGold': .15})
        self.assertGreater(by_cell[-1, 2]['mix']['oreIron'], by_cell[0, 1]['mix']['oreIron'])
        self.assertEqual(by_cell[2, 0]['mix']['dustSulfur'], .5)
        self.assertEqual(by_cell[-2, 1]['mix']['blockClay'], .3)
        self.assertEqual(by_cell[2, 2]['mix']['oreRedstone'], .65)
        self.assertFalse(unknown)
        self.assertEqual([by_cell[-2,z]['name'] for z in range(-2,3)],
                         ['Nickel', 'Osmium', 'Oilsand', 'Silt', 'Divine'])
        self.assertEqual(by_cell[-1,-2]['name'], 'Coralium')
        self.assertEqual(by_cell[-2,-1]['atSampling'], 36070)
        self.assertEqual(by_cell[-2,0]['mix']['oreClathrateOilSand'], .9)
        for (x, z), core in by_cell.items():
            self.assertAlmostEqual(sum(core['mix'].values()), 1, delta=.011)
            self.assertGreater(core['atSampling'], 0)
            if 'chestIndex' in core:
                self.assertEqual(core['chestIndex'], x + 1 + 9 * (z + 1))
        image = ElementTree.parse(folder / 'core-survey.svg')
        labels = [t.text for t in image.iter('{http://www.w3.org/2000/svg}text')]
        self.assertEqual(labels.count('Unsurveyed'), len(unknown))
        for record in by_cell.values():
            self.assertIn(record['name'], labels)
