"""Verify the farm gallery beam template, including all service gaps."""
from collections import Counter
from pathlib import Path
import json
import unittest
from test_tower_windows import structure

farm = Path(__file__).parent / 'hub-service-walk' / 'farming'


class GalleryBeams(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((farm / 'gallery-beams.json').read_text())
        self.tiles = {(x,y,z): c for x,y,z,c,_ in self.plan['blocks']}

    def test_overhead_access(self):
        ribs = {-4,2,8,20}
        envelope = {(x,-3,z) for z in ribs for x in range(29,46)}
        openings = {(x,-3,z) for x in (39,40) for z in (-4,2,8)}
        openings.update((x,-3,8) for x in (31,32,36,37,41,42))
        self.assertEqual(set(map(tuple,self.plan['openings'])), openings)
        brackets = {(x,-4,z) for z in ribs for x in (29,45)}
        self.assertEqual(set(self.tiles), (envelope - openings) | brackets)
        self.assertTrue(all(self.tiles[p] == 'S' for p in brackets))
        self.assertFalse(self.plan['covers'] or self.plan['facades'])
        self.assertEqual(self.plan['counts'], {'B':19,'E':37,'S':8})
        self.assertEqual(Counter(self.tiles.values()), self.plan['counts'])

    def test_template(self):
        n = structure(farm / self.plan['template'])
        self.assertEqual(n['size'], [17,2,25])
        self.assertEqual(n['entities'], [])
        self.assertEqual(len(n['blocks']), 64)
        anchor, high = self.plan['bounds']
        self.assertEqual(anchor, [29,-4,-4])
        self.assertEqual(high, [45,-3,20])
        points = set()
        for item in n['blocks']:
            self.assertNotIn('nbt', item)
            q = tuple(a+b for a,b in zip(anchor, item['pos']))
            points.add(q)
            variant = {'E':'13','S':'15','B':'11'}[self.tiles[q]]
            self.assertEqual(n['palette'][item['state']],
                             dict(Name='chisel:tyrian', Properties={'variation': variant}))
        self.assertEqual(points, set(self.tiles))
