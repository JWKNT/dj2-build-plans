"""Verify the twelve roof lights on the three existing gallery bays."""
import json
from pathlib import Path
import unittest

from test_tower_windows import structure


class GalleryRidge(unittest.TestCase):
    def test_glass_strips(self):
        site = Path(__file__).parent / 'hub-drawer-gallery'
        doc = json.loads((site / 'ridge.json').read_text())
        raw = structure(site / 'ridge.nbt')
        self.assertEqual(raw['size'], [7, 1, 14])
        self.assertEqual(doc['counts'], {'C': 12, 'G': 24})
        self.assertGreaterEqual(doc['aisleLight'][0], 8)
        expected = {(x, 7, -n): 'C' if abs(x) == 2 else 'G'
                    for x in (-3,-2,-1,1,2,3) for n in (20,23,25,28,30,33)}
        self.assertEqual(len(doc['blocks']), 36)
        self.assertEqual({(x,y,z): k for x,y,z,k,_ in doc['blocks']}, expected)
        for block in raw['blocks']:
            pos = tuple(a+b for a,b in zip(doc['bounds'][0], block['pos']))
            code = expected.pop(pos)
            state = raw['palette'][block['state']]
            self.assertEqual(state['Name'], 'chisel:glass')
            self.assertEqual(state['Properties']['variation'], '4' if code == 'C' else '9')
        self.assertFalse(expected)
