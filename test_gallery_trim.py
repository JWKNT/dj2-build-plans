from collections import Counter
import gzip
import json
from pathlib import Path
import unittest

FARM = Path(__file__).parent / 'hub-service-walk' / 'farming'


class GalleryTrim(unittest.TestCase):
    def test_pattern(self):
        plan = json.loads((FARM / 'gallery-trim.json').read_text())
        self.assertEqual(Counter(r[3] for r in plan['blocks']), plan['counts'])
        out = {(x, y, z): c for x, y, z, c, _ in plan['blocks']}
        self.assertEqual(len(out), 14)
        expected = {(26, -5, s): 'Y' for s in (-9, 1, 11, 21)}
        expected.update({(x, -5, s): 'Y' for x, s in
                         [(27, 23), (33, 25), (41, 25), (47, 23)]})
        for i in range(4):
            self.assertNotIn((27, -6+i, -4-i), out)
            for j in range(i):
                expected[27, -6+j, -4-i] = 'B' if j == i-1 else 'D'
        self.assertEqual(out, expected)
        stair = json.loads((FARM.parents[1] / 'harvest-west-stair' / 'plan.json').read_text())
        backing = {(x+27, y-2, z-8): k for x, y, z, k, phase in stair['blocks'] if phase == 'backing'}
        self.assertEqual(backing, {p: k for p, k in out.items() if k in ('B', 'D')})
        raw = gzip.decompress((FARM / plan['template']).read_bytes())
        for entry in plan['palette'].values():
            block, meta = entry['id'].split('@')
            self.assertEqual(entry['properties']['variation'], meta)
            self.assertIn(block.encode(), raw)
