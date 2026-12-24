"""Check every gallery inlay against the released template and adjacent beam plan."""
import json
import unittest
from collections import Counter
from pathlib import Path
from test_tower_windows import structure

farm = Path(__file__).parent / 'hub-service-walk' / 'farming'


class GalleryInlays(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((farm / 'gallery-inlays.json').read_text())
        self.blocks = {(x,y,z):v for x,y,z,v,_ in self.plan['blocks']}

    def test_access(self):
        beams = json.loads((farm / 'gallery-beams.json').read_text())
        avoid = {tuple(p[:3]) for p in beams['blocks'] + beams['openings']}
        self.assertFalse(avoid & self.blocks.keys())
        self.assertEqual(self.plan['origin'], beams['origin'])
        self.assertEqual(self.plan['axes'], beams['axes'])
        self.assertEqual(Counter(self.blocks.values()), {'M':64,'K':13})
        self.assertEqual(len(self.plan['blocks']), 77)
        self.assertEqual({y for x,y,z in self.blocks}, {-3})
        self.assertEqual(Counter(q[-1] for q in self.plan['blocks']),
                         {'west':23, 'center':27, 'south':27})
        self.assertFalse(self.plan['covers'] or self.plan['facades'])
        center = {(x,z) for x,y,z,_,area in self.plan['blocks'] if area=='center'}
        expected = {(x,z) for x in range(29,45) for z in (5,6) if x not in (39,40)}
        self.assertEqual(center, expected - {(34,6)})

    def test_structure(self):
        template = structure(farm / self.plan['template'])
        self.assertEqual(template['size'], [16,1,27])
        self.assertEqual(template['entities'], [])
        self.assertEqual(len(template['blocks']), 77)
        anchor, end = self.plan['bounds']
        self.assertEqual((anchor,end), ([29,-3,-9],[44,-3,17]))
        seen = set()
        for b in template['blocks']:
            q = tuple(k+i for k,i in zip(anchor,b['pos']))
            self.assertNotIn('nbt', b)
            self.assertNotIn(q, seen)
            seen.add(q)
            variant = {'M':'0','K':'7'}[self.blocks[q]]
            self.assertEqual(template['palette'][b['state']],
                             dict(Name='chisel:hardenedclay1', Properties={'variation':variant}))
        self.assertEqual(seen, set(self.blocks))
