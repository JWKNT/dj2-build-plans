import json
from pathlib import Path
import unittest

FARM = Path(__file__).parent / 'hub-service-walk' / 'farming'


class CourtSupply(unittest.TestCase):
    def setUp(self):
        self.run = json.loads((FARM / 'court-feed.json').read_text())
        self.field = json.loads((FARM / 'irrigation.json').read_text())

    def test_spans(self):
        d = self.run
        self.assertEqual(self.field['origin'], d['origin'])
        self.assertEqual(d['installed'], [[x, 3, 26] for x in range(10, 3, -1)])
        self.assertEqual(len(d['recovered']) - len(d['installed']), 6)
        self.assertEqual(set(map(tuple, d['fieldSprinklers'])),
                         set(map(tuple, self.field['parts'][1]['at'])))
        for key in ('installed', 'recovered'):
            blocks = d['retained'] + d[key] + self.field['parts'][0]['at']
            pipes = set(map(tuple, blocks))
            self.assertEqual(len(pipes), len(blocks))
            linked = {(4, 2, 33)}
            while True:
                more = {p for p in pipes - linked if any(
                    sum(abs(a-b) for a, b in zip(p, q)) == 1 for q in linked)}
                if not more:
                    break
                linked |= more
            self.assertEqual(linked, pipes)
            for x, y, z in d['stationSprinklers'] + d['fieldSprinklers']:
                self.assertIn((x, y+1, z), linked)
            if key == 'installed':
                for x in range(5, 12):
                    self.assertNotIn((x, 2, 33), linked)

    def test_water(self):
        for phase in ('before', 'after', 'recheck'):
            levels = self.run['inspection'][phase]
            self.assertEqual(len(levels), 6)
            self.assertTrue(all(0 < v <= 50 for v in levels))
