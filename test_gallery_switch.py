import json
import unittest
from pathlib import Path


class GallerySwitch(unittest.TestCase):
    def test_feeds(self):
        base = Path(__file__).parent / 'east-machine-gallery'
        lines = json.loads((base / 'ninefold-circuit.json').read_text())
        plan = json.loads((base / 'gallery-switch.json').read_text())
        self.assertEqual(lines['anchor'], plan['anchor'])
        self.assertEqual(lines['axes'], plan['axes'])
        old = {(x,y,z):c for x,y,z,c,_ in lines['blocks']}
        new = {(x,y,z):c for x,y,z,c,_ in plan['blocks']}
        self.assertFalse(new.keys() & old.keys())
        self.assertEqual(len(new), len(plan['blocks']))
        self.assertEqual(len(new), 9)
        self.assertNotIn(tuple(plan['keep_cable']), new)
        self.assertEqual(old[tuple(plan['existing_override'])], 'S')
        props = plan['properties']
        self.assertEqual(props['S'], dict(facing='down_x', powered='true'))
        self.assertEqual(new[81,-119,20], 'S')
        self.assertEqual(props['P'], dict(delay='1', facing='north', locked='false'))
        dust = [(81,-117,s) for s in range(20,24)] + [(80,-117,23),(79,-117,23)]
        self.assertEqual([int(props[new[q]]['power']) for q in dust], list(range(15,9,-1)))
        supports = {tuple(row[:3]) for row in plan['supports']}
        for x,y,z in new:
            if new[x,y,z] != 'S':
                self.assertIn((x,y-1,z), supports)
        for x in (79,81):
            self.assertEqual(new[x,-117,24], 'P')
            self.assertIn((x,-117,23), dust)
            self.assertIn([x,-117,25], plan['feed_blocks'])
            self.assertEqual(old[x,-118,25], 'W')
        self.assertEqual({q for q in new if q[-1]>=24}, {(79,-117,24),(81,-117,24)})
        self.assertEqual(sum(v=='L' for v in old.values()), 9)
