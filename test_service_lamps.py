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

    def test_rails_and_aisles(self):
        rail = self.lamps['rail']
        self.assertEqual(rail['insert'], self.lamps['insert'])
        self.assertFalse(rail['covers'] or rail['facades'])
        posts = set(map(tuple, rail['positions']))
        self.assertEqual(len(posts), 22)
        self.assertIn((48,-6,10), posts)
        self.assertTrue(all(y == -6 and (x in (26,48) or z in (-27,23,26))
                            for x,y,z in posts))
        self.assertNotIn((26,-6,-1), posts)
        self.assertIn((26,-6,14), posts)
        survey = self.lamps['aisleCheck']
        self.assertEqual(len(survey['columnCleared']), 4)
        self.assertEqual(len(survey['removedTorches']), 2)
        self.assertEqual(sum(survey['blockLight'].values()), survey['count'])
        self.assertGreaterEqual(min(map(int, survey['blockLight'])), 8)

    def test_north_corner(self):
        import gzip
        rail = self.lamps['rail']
        corner = rail['northReturn']
        expected = {(48, -6, z) for z in (-11, -15, -19, -23)}
        expected.update({(42, -6, -27), (47, -6, -27)})
        self.assertEqual(set(map(tuple, corner['positions'])), expected)
        self.assertTrue(expected <= set(map(tuple, rail['positions'])))
        self.assertEqual(set(map(tuple, corner['removeTorches'])),
                         {(x, y+1, z) for x, y, z in expected})
        self.assertEqual(corner['checked'], 1000)
        self.assertEqual(sum(corner['blockLight'].values()), 141)
        self.assertGreaterEqual(min(map(int, corner['blockLight'])), 8)
        folder = Path(__file__).parent / 'hub-service-walk' / 'farming'
        raw = gzip.decompress((folder / corner['template']).read_bytes())
        self.assertEqual(raw.count(b'pos'), len(expected))
        self.assertIn(b'chisel:glowstone1', raw)
        self.assertNotIn(b'minecraft:air', raw)

    def test_loading_spur(self):
        survey = self.lamps['aisleCheck']
        spur = {tuple(p) for p in survey['oldCartSpur']}
        self.assertEqual(spur, {(45,-5,z) for z in range(8,13)} | {(45,-6,8)})
        self.assertEqual(survey['ladderSteps'], [[45,-5,13],[45,-5,14],[45,-6,15]])
        self.assertEqual(survey['count'], 621)
        self.assertEqual(survey['count'], sum(survey['blockLight'].values()))
