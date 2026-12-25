import gzip
import json
import unittest
from collections import Counter
from pathlib import Path

folder = Path(__file__).parent / 'harvest-wings'


class HarvestTreads(unittest.TestCase):
    def test_combined(self):
        plan = json.loads((folder / 'stairs.json').read_text())
        feet = {(x,y,z): k for x,y,z,k,area in plan['blocks']}
        self.assertEqual(len(feet),42)
        self.assertEqual(len(plan['blocks']),42)
        self.assertEqual(Counter(area for x,y,z,k,area in plan['blocks']),
                         dict(entrance=8,wings=12,walk=19,oven=3))
        for k,tile in plan['palette'].items():
            self.assertEqual(tile['id'],'minecraft:stone_brick_stairs')
            self.assertEqual(tile['meta'],dict(E=0,W=1,S=2,N=3)[k])
            self.assertEqual(tile['properties']['facing'][0].upper(),k)
            self.assertEqual(tile['count'],list(feet.values()).count(k))
        wings = json.loads((folder / 'plan.json').read_text())
        self.assertEqual(wings['anchor'],plan['anchor'])
        for x,y,z,k,phase in wings['blocks']:
            if (x,y,z) in feet:
                src = wings['palette'][k]
                self.assertEqual(src['id'],'minecraft:stone_brick_stairs')
                self.assertEqual(src['properties'],plan['palette'][feet[x,y,z]]['properties'])
        self.assertEqual(sum(k=='R' for x,y,z,k,action in wings['changes']),4)
        self.assertEqual(wings['palette']['R']['count'],0)
        self.assertEqual(len(wings['signs']),2)
        self.assertEqual(gzip.decompress((folder/'structure.nbt').read_bytes()).count(b'CROP DRAWERS'),2)
        self.assertEqual(gzip.decompress((folder/'stairs.nbt').read_bytes()).count(b'\x00\x03pos'),42)
