"""The two blue caps sit only on graphite rails in the upper deck plan."""
import unittest
from test_service_hatch import read, SITE
from test_tower_windows import structure


class RailCaps(unittest.TestCase):
    def test_markers(self):
        p = read('rail-caps.json')
        deck = read('plan.json')
        built = {tuple(r[:3]):r[3] for r in deck['blocks']}
        markers = {(77,2,4),(76,2,10)}
        self.assertEqual({tuple(r[:3]) for r in p['blocks']}, markers)
        self.assertTrue(markers.isdisjoint(built))
        self.assertEqual(p['inventory'], {'chisel:tyrian@11':2})
        self.assertEqual({tuple(r[:3]) for r in p['preserve']}, {(x,h-1,z) for x,h,z in markers})
        for x,h,z in markers:
            self.assertEqual(built[x,h-1,z], 'E')
        nbt = structure(SITE/'rail-caps.nbt')
        self.assertEqual(nbt['size'], [2,1,7])
        self.assertEqual(nbt['palette'], [{'Name':'chisel:tyrian', 'Properties':{'variation':'11'}}])
        self.assertEqual({tuple(a+b for a,b in zip(p['bounds'][0],r['pos'])) for r in nbt['blocks']}, markers)
