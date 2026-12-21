import json
import unittest
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree


class Viaduct(unittest.TestCase):
    def test_overlay(self):
        root = Path(__file__).parent
        gallery = root / 'east-machine-gallery'
        walk = root / 'foundry-service-walk'
        folder = walk / 'lantern-viaduct'
        plan = json.loads((folder / 'plan.json').read_text())
        cells = {(x, h, z): code for x, h, z, code, _ in plan['blocks']}
        self.assertEqual(len(cells), len(plan['blocks']))
        self.assertEqual(Counter(cells.values()), dict(E=132, S=94, A=8, G=62, W=4))
        self.assertEqual({k: v['count'] for k, v in plan['palette'].items()}, Counter(cells.values()))
        before = {}
        for path in (walk / 'lantern-balcony/plan.json', gallery / 'spiral.json', gallery / 'tower-windows.json',
                     gallery / 'upper-guards.json', gallery / 'upper-supports.json'):
            part = json.loads(path.read_text())
            self.assertEqual(plan['anchor'], part['anchor'])
            before.update({tuple(row[:3]): row[3] for row in part['blocks']})
        self.assertFalse(before.keys() & cells.keys())
        self.assertEqual(len(plan['changes']), 8)
        for x, h, z, code, _ in plan['changes']:
            self.assertEqual(before.pop((x, h, z)), code)
        route = json.loads((gallery / 'reliquary-feed.json').read_text())['route']
        cable = set(map(tuple, route))
        services = {tuple(r[:3]) for r in json.loads((root / 'me-hub/services.json').read_text())['cells']}
        self.assertFalse((cable | services) & cells.keys())
        taken = before.keys() | cells.keys() | cable | services
        for x in range(43, 74):
            for z in (8, 12):
                self.assertEqual(cells[x, -5, z], 'E')
                self.assertIn(cells[x, -4, z], ('G', 'E'))
            for z in (9, 10, 11):
                self.assertIn((x, -5, z), cells)
                if x < 73 or z in (9, 10):
                    for y in (-4, -3, -2):
                        self.assertNotIn((x, y, z), taken)
        for x in [*range(42, 46), *range(60, 76)]:
            self.assertIn((x, -1, 10), cable)
            self.assertIn(cells[x, 0, 10], ('E', 'A'))
        for z, keys in ((9, 'WWSSS'), (10, 'WWABL')):
            for x, (h, key) in enumerate(zip((-5, -6, -7, -7, -7), keys), 74):
                self.assertEqual((cells | before)[x, h, z], key)
                for y in range(h+1, h+4):
                    self.assertNotIn((x, y, z), taken)
                if x <= 76:
                    for edge in (8, 11):
                        self.assertIn((x, h+1, edge), taken)
        self.assertIn((76, -6, 11), cable)
        self.assertEqual(plan['palette']['W']['properties']['facing'], 'west')
        for h in range(-7, 1):
            ElementTree.parse(folder / f'layer-{h}.svg')

    def test_installed_end(self):
        folder = Path(__file__).parent / 'foundry-service-walk/lantern-viaduct'
        plan = json.loads((folder / 'plan.json').read_text())
        built = json.loads((folder / 'progress.json').read_text())
        self.assertEqual(built['pending_replacements'], [])
        self.assertEqual(plan['status'], 'Built')
        self.assertEqual(built['blocks'], plan['blocks'])
        self.assertEqual(built['installed'], 300)
        lamps = {tuple(r[:3]) for r in plan['blocks'] if r[3] == 'A'}
        self.assertEqual(lamps, {(x, -5, 10) for x in (44, 52, 60, 68)}
                         | {(x, 0, 10) for x in (43, 64, 72)} | {(76, -7, 10)})
        live_lamps = {tuple(r[:3]) for r in built['blocks'] if r[3] == 'A'}
        self.assertEqual(live_lamps, lamps)
        self.assertEqual(plan['palette']['A']['id'], 'divinerpg:aqua_lamp')
        for origin, name in ((42, 'west'), (58, 'east')):
            span = ElementTree.parse(folder / (name + '-span.svg'))
            labels = [e.text for e in span.iter() if e.tag.endswith('}text')]
            self.assertIn(name.title() + ' span', labels)
            if name == 'west':
                self.assertTrue(any('Through east 57' in t for t in labels))
            for x, y, z, value in built['light']:
                if not origin <= x < origin + 16:
                    continue
                pos = str(130 + 58 * (x - origin)), str(217 + 47 * (z - 8))
                cells = [e.text for e in span.iter() if e.tag.endswith('}text')
                         and (e.get('x'), e.get('y')) == pos]
                self.assertEqual(cells, [str(value)])
        ElementTree.parse(folder / 'lighting.svg')
        self.assertEqual(built['installed'], len(built['blocks']))
        self.assertEqual(built['total'], len(plan['blocks']))
        self.assertEqual(built['removed'], [r[:4] for r in plan['changes']])
        self.assertEqual(built['temporary'], [])
        walk = {(42, -4, z) for z in (10, 11)}
        walk.update((x, -4, z) for x in range(43, 73) for z in (9, 10, 11))
        walk.update((x, h, z) for x, h in enumerate((-4, -4, -5, -6, -6, -6), 73) for z in (9, 10))
        self.assertEqual(len(walk), 104)
        self.assertEqual(len(built['light']), len(walk))
        self.assertEqual({tuple(row[:3]) for row in built['light']}, walk)
        clear = {(x, h, z) for x, y, z in walk for h in range(y, y + 3)}
        self.assertTrue(clear.isdisjoint(tuple(row[:3]) for row in built['blocks']))
        for x, h, z, light in built['light']:
            self.assertGreaterEqual(light, 9)
            self.assertLessEqual(light, 15)
            self.assertNotIn([x, h, z, 'G'], built['temporary'])


class HighRails(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root = Path(__file__).parent
        cls.folder = root / 'foundry-service-walk/lantern-viaduct'
        cls.rail = json.loads((cls.folder / 'upper-rails.json').read_text())
        cls.cells = {tuple(r[:3]): r[3] for r in cls.rail['blocks']}
        cls.stair = json.loads((root / 'aster-foundry/lantern-stair.json').read_text())

    def test_parts(self):
        cells = self.cells
        self.assertEqual(len(cells), 148)
        self.assertEqual(len(self.rail['blocks']), len(cells))
        self.assertEqual(self.rail['counts'], dict(G=35, F=34, L=27, S=26, E=19, B=4, C=3))
        self.assertEqual(Counter(cells.values()), self.rail['counts'])
        self.assertEqual(self.rail['remaining'], [])
        self.assertEqual(self.rail['status'], 'Built')
        self.assertTrue((self.folder / 'upper-rails.nbt').is_file())
        ElementTree.parse(self.folder / 'upper-rails.svg')

    def test_access(self):
        stair = {tuple(q[:3]) for q in self.stair['blocks'] + self.stair['keep_clear']}
        self.assertTrue(stair.isdisjoint(self.cells))
        self.assertEqual(self.rail['beam'], [[x, -1, 10] for x in range(28, 76)])
        self.assertTrue(set(map(tuple, self.rail['beam'])).isdisjoint(self.cells))
        path = {(x, -4, z) for x in range(27, 73) for z in (10, 11)}
        path.update((x, -4, 9) for x in [33, 34, 35, *range(43, 73)])
        self.assertEqual({tuple(r[:3]) for r in self.rail['light']}, path)
        self.assertGreaterEqual(min(q[3] for q in self.rail['light']), 8)
        clear = {(x, h+j, z) for x, h, z in path for j in range(3)}
        self.assertEqual(clear, set(map(tuple, self.rail['keep_clear'])))
        self.assertTrue(clear.isdisjoint(self.cells))

    def test_bays(self):
        c = self.cells
        for s in [8, 12]:
            for start, pane in [(47, 'G'), (53, 'F'), (59, 'G'), (65, 'F')]:
                self.assertEqual([c[x, -3, s] for x in range(start, start+5)], [pane]*5)
            for start, band in [(60, 'LSSL'), (65, 'LSSSL'), (71, 'LSSSL')]:
                self.assertEqual(''.join(c[start+j, 0, s] for j in range(len(band))), band)
        for x in range(26, 43, 4):
            self.assertEqual(''.join(c[x+j, 0, 12] for j in range(4)), 'ELSL')
            self.assertEqual([c[x, -1, 11], c[x, -1, 12], c[x, -2, 12]], ['S', 'E', 'L'])
        self.assertEqual([c[75, h, 8] for h in (-4, -3)], ['C', 'C'])
