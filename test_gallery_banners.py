import json
from pathlib import Path
import unittest

from test_tower_windows import structure


class GalleryBanners(unittest.TestCase):
    def test_matching_pairs(self):
        site = Path(__file__).parent / 'hub-drawer-gallery'
        doc = json.loads((site / 'banners.json').read_text())
        raw = structure(site / 'banners.nbt')
        self.assertEqual(raw['size'], [5, 1, 11])
        self.assertEqual(raw['palette'], [dict(Name='minecraft:wall_banner', Properties={'facing': 'south'})])
        self.assertEqual(len(raw['blocks']), 6)
        self.assertEqual(doc['corner'], [-2, 6, -28])
        placed = {tuple(a+b for a,b in zip(doc['corner'], block['pos'])): block
                  for block in raw['blocks']}
        self.assertEqual(set(placed), {(x, 6, z) for x in (-2, 2) for z in (-18, -23, -28)})
        self.assertEqual(len(doc['flags']), 6)
        pairs = {}
        for flag in doc['flags']:
            x, y, z = flag['position']
            self.assertEqual(flag['support'], [x, y, z-1])
            block = placed.pop((x, y, z))
            self.assertEqual(block['state'], 0)
            self.assertEqual(block['nbt'], dict(id='minecraft:banner', Base=15, Patterns=flag['patterns']))
            self.assertEqual(pairs.setdefault(z, flag['patterns']), flag['patterns'])
        self.assertEqual(len({json.dumps(p) for p in pairs.values()}), 3)
