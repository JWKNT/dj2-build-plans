import json
import unittest
from collections import Counter
from pathlib import Path
from test_tower_windows import structure

HALL = Path(__file__).resolve().parent / 'ore-hall'


class AisleArches(unittest.TestCase):
    def setUp(self):
        self.deck = json.loads((HALL / 'deck.json').read_text())
        self.plan = json.loads((HALL / 'aisle-arches.json').read_text())
        self.grid = {tuple(r[:3]): r[3] for r in self.plan['blocks']}

    def test_service_access(self):
        shell = {tuple(r[:3]): r[3] for r in self.deck['blocks']}
        eq = json.loads((HALL / 'layout.json').read_text())
        self.assertEqual(self.plan['anchor'], self.deck['anchor'])
        self.assertTrue(self.grid.keys().isdisjoint(shell))
        self.assertTrue(self.grid.keys().isdisjoint(tuple(q[:3]) for q in eq['conduits']))
        self.assertEqual(len(self.grid), 30)
        self.assertEqual(len(self.plan['blocks']), 30)
        self.assertEqual(Counter(self.grid.values()), {'B': 12, 'S': 10, 'G': 8})
        self.assertEqual(Counter(self.grid.values()), self.plan['counts'])
        for x in (5, 9, 13):
            for z, lamp in [(39, 38), (42, 43)]:
                self.assertEqual(shell[x, -4, lamp], 'L')
                self.assertEqual(self.grid[x, -4, z], 'B')
        for z in (39, 42):
            self.assertEqual(''.join(self.grid[x, -3, z] for x in range(5, 14)), 'BGSGBGSGB')
        for z in (40, 41):
            self.assertEqual({(x, y, k) for (x, y, j), k in self.grid.items() if j == z},
                             {(5, -3, 'S'), (9, -3, 'S'), (13, -3, 'S')})
        self.assertGreaterEqual(min(self.plan['aisleLight']), 8)

    def test_installed_template(self):
        tpl = structure(HALL / 'aisle-arches.nbt')
        self.assertFalse(tpl['entities'])
        self.assertEqual(tpl['size'], [9, 2, 4])
        for entry in tpl['blocks']:
            x, y, z = entry['pos']
            k = self.grid.pop((x + 5, y - 4, z + 39))
            name, meta = self.deck['palette'][k].split('@')
            self.assertEqual(tpl['palette'][entry['state']],
                             dict(Name=name, Properties={'variation': meta}))
        self.assertFalse(self.grid)
