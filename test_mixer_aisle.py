"""The mixer and workshop share a rim. Keep the press aisle and intake clear."""
import json
from pathlib import Path
import unittest

from test_tower_windows import structure


ROOT = Path(__file__).parent
MIXER = ROOT / 'fluix-mixer'
SHOP = ROOT / 'me-hub/southwest-workshop'


def read(path):
    return json.loads(path.read_text())


class MixerAisle(unittest.TestCase):
    def cells(self, folder, offset):
        plan = read(folder / 'plan.json')
        nbt = structure(folder / 'structure.nbt')
        low, high = plan['bounds']
        self.assertEqual(nbt['size'], [b-a+1 for a, b in zip(low, high)])
        self.assertEqual(len(nbt['blocks']), len(plan['blocks']))
        cells = {}
        for line, block in zip(plan['blocks'], nbt['blocks']):
            self.assertEqual([v+t for v, t in zip(block['pos'], low)], line[:3])
            spec = plan['palette'][line[3]]
            self.assertEqual(nbt['palette'][block['state']],
                             {'Name': spec['id'], 'Properties': spec['properties']})
            q = tuple(a+b for a, b in zip(line, offset))
            self.assertNotIn(q, cells)
            cells[q] = spec['id'], spec['meta']
        return cells

    def test_feed_and_clearance(self):
        mixer = self.cells(MIXER, (-6, 1, 11))
        shop = self.cells(SHOP, (0, 0, 0))
        self.assertEqual((len(mixer), len(shop)), (22, 24))
        shared = mixer.keys() & shop.keys()
        self.assertEqual(len(shared), 8)
        for q in shared:
            self.assertEqual(mixer[q], shop[q])
        machines = read(SHOP / 'machines.json')
        self.assertEqual(machines['water']['cells'], [[x, 1, 11] for x in (-7, -6, -5)])
        for q, level in zip(machines['water']['cells'], (1, 0, 1)):
            self.assertEqual(mixer[tuple(q)], ('minecraft:water', level))
        self.assertEqual(mixer[-6, 0, 11], ('chisel:glowstone1', 15))
        self.assertEqual(mixer[-6, 4, 11], ('quark:chute', 0))
        self.assertEqual(mixer[-6, 5, 11], ('minecraft:hopper', 0))
        for h in (1, 2):
            self.assertNotIn((-6, 1+h, 11), mixer)
            for x in range(-13, -2):
                for south in (8, 9):
                    q = x, h, south
                    self.assertIn(list(q), machines['clear_walks'])
                    self.assertNotIn(q, shop)
                    self.assertNotIn(q, mixer)
        for panel in read(MIXER / 'crystal.json')['relief']['panels']:
            x, h, z = panel['backing']
            self.assertEqual(panel['tile'], [x, h, z-1])
            self.assertEqual((h, z), (2, -2))
            self.assertEqual(mixer[x-6, 1+h, 11+z], ('minecraft:concrete', 9))
