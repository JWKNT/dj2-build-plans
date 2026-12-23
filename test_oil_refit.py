"""Keep the shale mill and the coal drive usable during the Oilgravel refit."""
from collections import Counter
import json
from pathlib import Path
import unittest


class OilRefit(unittest.TestCase):
    def setUp(self):
        root = Path(__file__).parent / 'hub-service-walk' / 'excavator'
        self.plan = json.loads((root / 'oilgravel.json').read_text())
        self.processor = json.loads((root / 'shale.json').read_text())
        self.coal = json.loads((root / 'north.json').read_text())
        self.oil = {tuple(row[:3]) for row in self.plan['blocks']}

    def test_materials(self):
        self.assertEqual(Counter(row[3] for row in self.plan['blocks']),
                         dict(s=26, T=15, S=9, L=9, H=5, A=3, R=1))
        self.assertEqual(len(self.oil), 68)
        self.assertEqual(len(self.plan['supports']), 12)

    def test_both_machines_fit(self):
        offset = self.plan['centerFromCoalWheel']
        coal = {tuple(a - b for a, b in zip(row, offset)) for row in self.coal['blocks']}
        installed = {tuple(row[:3]) for row in self.processor['installed']}
        installed.update(tuple(row) for row in self.plan['outputPost'] + self.plan['signalPost'])
        installed.update(tuple(row) for row in self.plan['ports'].values())
        installed.update(tuple(row[:3]) for row in self.plan['console']['blocks'])
        works = self.oil | set(map(tuple, self.plan['supports']))
        self.assertFalse(works & installed)
        self.assertFalse((works | installed) & coal)
        self.assertEqual(len(works | coal), 148)
        self.assertEqual(self.plan['ports']['output'], [-5, 0, 0])
        self.assertEqual(self.processor['connections']['servo']['at'], [-6, 0, 0])
        self.assertEqual(self.processor['connections']['servo']['face'], 'east')

    def test_support_sequence(self):
        by_height = Counter(y for x, y, z in self.plan['supports'])
        self.assertEqual(by_height, {-3: 7, -2: 3, -1: 2})
        spine = self.oil | set(map(tuple, self.plan['supports']))
        for x, y, z in spine:
            if z == 0 and y > -3:
                self.assertIn((x, y - 1, z), spine)
            elif z and y == 1:
                self.assertIn((x, y - 1, z), spine)
            elif z:
                self.assertIn((x, y, 0), spine)
