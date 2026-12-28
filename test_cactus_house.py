from collections import Counter
from pathlib import Path
import gzip
import json
import unittest

ROOT = Path(__file__).resolve().parent

class CactusHouse(unittest.TestCase):
    def test_fit(self):
        house = json.loads((ROOT / 'cactus-court/house.json').read_text())
        walk = json.loads((ROOT / 'nursery/cactus-walk/plan.json').read_text())
        court = json.loads((ROOT / 'cactus-court/plan.json').read_text())
        for plan in [walk, court]:
            self.assertEqual(house['anchor'], plan['anchor'])
            self.assertEqual(house['axes'], plan['axes'])
        new = {(x,y,z):c for x,y,z,c,_ in house['blocks']}
        self.assertEqual(len(new), len(house['blocks']))
        self.assertEqual(Counter(new.values()), dict(G=60, B=16, S=12, L=11))
        torches = {(x,y,z) for x,y,z,c,_ in walk['blocks'] if c=='T'}
        self.assertEqual({q for q,c in new.items() if c=='L'}, torches)
        self.assertEqual(set(new) & {tuple(r[:3]) for r in walk['blocks']}, torches)
        old = {tuple(r[:3]) for r in court['blocks']}
        self.assertFalse(set(new) & old)
        for y in range(3,7):
            for x in range(8,15):
                for z in range(5,12):
                    p = x,y,z
                    if x in (8,14) or z in (5,11):
                        self.assertIn(p, old | set(new))
                    else:
                        self.assertNotIn(p, new)
        self.assertTrue(all(tuple(p) not in new for p in house['scaffold']))
        obj = gzip.decompress((ROOT / 'cactus-court/house.nbt').read_bytes())
        for key in house['palette'].values():
            self.assertIn(key.split('@')[0].encode(), obj)
