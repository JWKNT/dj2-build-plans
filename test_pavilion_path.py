from collections import Counter
import json
from pathlib import Path
import unittest

from test_tower_windows import structure


class PavilionPath(unittest.TestCase):
    root = Path(__file__).parent / 'east-machine-gallery'

    def read(self, name):
        return json.loads((self.root / (name + '.json')).read_text())

    def test_turn_and_service_clearance(self):
        path = self.read('pavilion-path')
        foot = self.read('tower-foot')
        self.assertEqual(path['anchor'], foot['anchor'])
        walk = path['blocks']
        self.assertEqual(Counter(b[3] for b in walk), dict(B=23, N=1, S=2, A=5))
        self.assertEqual(walk[0][:3], [80, -35, 11])
        self.assertEqual(walk[-1][:3], [73, -34, 34])
        for a, b in zip(walk, walk[1:]):
            self.assertEqual(abs(a[0]-b[0])+abs(a[2]-b[2]), 1)
            if a[1] > b[1]:
                self.assertEqual((a[1]-b[1], a[3]), (1, 'N'))
            if a[1] < b[1]:
                self.assertEqual((b[1]-a[1], b[3]), (1, 'S'))
        self.assertEqual([i for i, v in enumerate(walk) if v[3]=='A'], [5, 11, 17, 22, 27])
        corridor = {(x, h+n, z) for x, h, z, *_ in walk for n in range(4)}
        solid = {tuple(b[:3]): b[3] for b in foot['blocks']}
        self.assertEqual(Counter(solid.values()), dict(B=5, D=4))
        self.assertEqual(solid[77,-31,11], 'B')
        self.assertTrue(corridor.isdisjoint(solid))
        cable = {tuple(b['position']): b['covers'] for b in foot['cables']}
        self.assertEqual(set(cable), {(76, h, 11) for h in range(-34, -30)})
        self.assertFalse(set(cable) & (corridor | set(solid)))
        self.assertEqual(Counter(k for d in cable.values() for k in d.values()),
                         {'chisel:tyrian@15':3, 'chisel:tyrian@13':6})
        self.assertTrue(set(cable).issubset(map(tuple, self.read('reliquary-feed')['route'])))
        for key in ('pilot', 'hillside', 'tower-windows', 'spiral', 'landing'):
            plan = self.read(key)
            self.assertEqual(plan['anchor'], foot['anchor'])
            self.assertFalse({tuple(b[:3]) for b in plan['blocks']} & (corridor | set(solid) | set(cable)))

    def test_exact_stair_and_lamp_states(self):
        for name in ('pavilion-path', 'tower-foot'):
            plan = self.read(name)
            positions = {tuple(b[:3]):b[3] for b in plan['blocks']}
            self.assertEqual(len(positions), len(plan['blocks']))
            obj = structure(self.root / (name + '.nbt'))
            self.assertFalse(obj['entities'])
            low, high = plan['bounds']
            self.assertEqual(obj['size'], [j-i+1 for i,j in zip(low,high)])
            for row in obj['blocks']:
                key = positions.pop(tuple(i+j for i,j in zip(row['pos'],low)))
                state = obj['palette'][row['state']]
                self.assertEqual(state['Name'], plan['palette'][key].split('@')[0])
                self.assertEqual(state['Properties'], plan['properties'][key])
            self.assertFalse(positions)
