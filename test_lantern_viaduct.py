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
        end = max(r[0] for r in built['temporary'])
        self.assertEqual(end, 73)
        extra = {(74, 0, 10), (75, 0, 10), (74, -4, 8), (74, -4, 11)}
        self.assertEqual(built['blocks'], [r for r in plan['blocks'] if r[0] <= end or tuple(r[:3]) in extra])
        self.assertEqual(built['installed'], 278)
        lamps = {tuple(r[:3]) for r in plan['blocks'] if r[3] == 'A'}
        self.assertEqual(lamps, {(x, -5, 10) for x in (44, 52, 60, 68)}
                         | {(x, 0, 10) for x in (43, 64, 72)} | {(76, -7, 10)})
        live_lamps = {tuple(r[:3]) for r in built['blocks'] if r[3] == 'A'}
        self.assertEqual(live_lamps, lamps - {(76, -7, 10)})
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
        self.assertEqual(built['removed'], [r[:4] for r in plan['changes'][:2]])
        self.assertEqual(built['temporary'], [[end, -4, 9, 'E'], [end, -4, 10, 'G']])
        walk = {(42, -4, z) for z in (10, 11)}
        walk.update((x, -4, z) for x in range(43, end) for z in (9, 10, 11))
        self.assertEqual(len(built['light']), len(walk))
        self.assertEqual({tuple(row[:3]) for row in built['light']}, walk)
        clear = {(x, h, z) for x, _, z in walk for h in range(-4, -1)}
        self.assertTrue(clear.isdisjoint(tuple(row[:3]) for row in built['blocks']))
        for x, h, z, light in built['light']:
            self.assertGreaterEqual(light, 8)
            self.assertLessEqual(light, 15)
            self.assertNotIn([x, h, z, 'G'], built['temporary'])
