import json
from collections import Counter
from pathlib import Path
import unittest
from test_tower_windows import structure


class CrusherBypass(unittest.TestCase):
    def setUp(self):
        self.root = Path(__file__).parent / 'press-canopy'
        self.b = json.loads((self.root / 'bypass.json').read_text())
        self.power = json.loads((self.root / 'power.json').read_text())

    def test_access(self):
        b = self.b
        self.assertEqual(b['anchor'], self.power['anchor'])
        self.assertEqual(b['mounts'], self.power['mounts'][2:])
        self.assertEqual(b['spans'], self.power['spans'][5:])
        walk = {(x, 0, z) for x in range(-6, 3) for z in (8, 9)}
        self.assertEqual({tuple(r[:3]) for r in b['walk']}, walk)
        self.assertTrue(all(r[3] >= 8 for r in b['walk']))
        clear = {(x, h, z) for x, _, z in walk for h in range(3)}
        self.assertEqual(clear, set(map(tuple, b['keep_clear'])))
        for field in [b['blocks'], self.power['cells']]:
            self.assertTrue(clear.isdisjoint(tuple(r[:3]) for r in field))

    def test_reuse(self):
        b = self.b
        self.assertEqual(len(b['remove']), 8)
        saved = Counter(r[3] for r in b['remove'] if r[3].startswith('chisel:'))
        rebuilt = Counter(b['palette'][r[3]] for r in b['blocks'] if r[4] == 'cheeks')
        self.assertEqual(rebuilt, saved)
        tiles = {tuple(r[:3]): r[3] for r in b['blocks']}
        self.assertEqual(len(tiles), 12)
        self.assertEqual(tiles[-4, -1, 8], 'O')
        self.assertEqual(''.join(tiles[-4, y, 12] for y in range(1, 6)), 'LLLLS')
        for x in (-5, -3):
            self.assertEqual(''.join(tiles[x, y, 11] for y in range(1, 4)), 'DHD')

    def test_models(self):
        for path, size in ((self.root / 'bypass', [3, 7, 5]),
                           (self.root.parent / 'mill-stair' / 'turn', [3, 1, 4])):
            plan = json.loads(path.with_suffix('.json').read_text())
            data = structure(path.with_suffix('.nbt'))
            self.assertEqual(data['size'], size)
            self.assertEqual(data['entities'], [])
            self.assertEqual(len(plan['blocks']), len(data['blocks']))
            self.assertEqual(plan['anchor'], self.power['anchor'])
            self.assertTrue(all(tile[-1] >= 8 for tile in plan['walk']))
            for r, cell in zip(plan['blocks'], data['blocks']):
                self.assertEqual([v + w for v, w in zip(cell['pos'], plan['bounds'][0])], r[:3])
                name, meta = plan['palette'][r[3]].split('@')
                self.assertEqual(data['palette'][cell['state']],
                                 {'Name': name, 'Properties': {'variation': meta}})
