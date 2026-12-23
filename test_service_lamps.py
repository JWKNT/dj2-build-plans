import json
import unittest
from pathlib import Path
from collections import Counter


class ServiceLamps(unittest.TestCase):
    def setUp(self):
        folder = Path(__file__).parent / 'hub-service-walk' / 'farming'
        self.lamps = json.loads((folder / 'service-lamps.json').read_text())
        self.bank = json.loads((folder / 'farm-counter.json').read_text())

    def test_lower_floor(self):
        p = self.lamps
        self.assertEqual(p['origin'], self.bank['origin'])
        self.assertEqual(p['axes'], self.bank['axes'])
        posts = {tuple(row['at']) for row in p['grid']}
        self.assertEqual(posts, {(x, -7, z) for x in (31, 37, 43)
                                 for z in range(-5, 20, 6)})
        self.assertEqual(Counter(row['pedestal'] for row in p['grid']),
                         {'chisel:cobblestone@7': 10, 'chisel:marble2@7': 5})
        self.assertNotIn(tuple(p['supplement']), posts)
        drawers = {(r['at'][0], r['at'][2]) for r in self.bank['drawers']}
        self.assertFalse(drawers & {(x, z) for x, y, z in posts})

    def test_light(self):
        p = self.lamps
        extra = p['supplement']
        self.assertEqual(extra, [46, -7, 15])
        self.assertEqual(len(p['lowSpotsWithoutSupplement']), 4)
        for spot in p['lowSpotsWithoutSupplement']:
            self.assertGreaterEqual(15 - sum(abs(a-b) for a,b in zip(extra,spot)), 8)
        self.assertGreaterEqual(p['prediction']['minimumBlockLight'], 8)
        if p['status'] == 'installed':
            done = p['measured']
            self.assertEqual(done['clearPosts'], 15)
            self.assertEqual(done['inserts'], 16)
            self.assertEqual(done['walkableChecks'], p['prediction']['walkableChecks'])
            self.assertGreaterEqual(done['minimumBlockLight'], 8)
