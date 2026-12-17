from collections import Counter
import json
from pathlib import Path
import unittest
from xml.etree import ElementTree

bay = Path(__file__).parent / 'me-hub' / 'northwest-casting'


def get(path):
    return json.loads((bay / path).read_text())


class CastingCounter(unittest.TestCase):
    def test_inlay(self):
        plan = get('counter.json')
        self.assertEqual(plan['face'], 'west')
        self.assertEqual(plan['depth'], 0)
        self.assertEqual(len(plan['blocks']), 4)
        removed = Counter()
        fitted = Counter()
        svg = ElementTree.parse(bay/'counter.svg')
        pixels = [r.get('fill') for r in svg.iter('{http://www.w3.org/2000/svg}rect')][1:]
        art = []
        for block, panel in zip(plan['blocks'],plan['panels'],strict=True):
            self.assertEqual(block[:3],panel['at'])
            self.assertEqual(len(panel['rows']),16)
            material = block[3]
            for row in panel['rows']:
                self.assertEqual(len(row),16)
                for bit in row:
                    art.append({'E':'#172737','L':'#ffbe53'}[bit])
                    if bit != material:
                        removed[material]+=1
                        fitted[bit]+=1
            self.assertEqual(panel['cuts'],256-''.join(panel['rows']).count(material))
        self.assertEqual(removed,{'E':160,'L':160})
        self.assertEqual(removed,fitted)
        self.assertEqual(art,pixels)

    def test_return(self):
        plan = get('counter.json')
        bay_map = get('equipment.json')
        zone = get('../fit-out.json')['zones']['Smeltery']
        self.assertEqual(plan['anchor'],bay_map['anchor'])
        self.assertEqual(plan['bounds'],zone['counter'])
        built = {(x,h,z):k for x,h,z,k in bay_map['blocks']}
        run = [(-9,1,-5)] + [(-10,1,z) for z in range(-5,-9,-1)]
        trace = plan['verified']['hopper_test']
        self.assertEqual(trace['feed'],list(run[0]))
        self.assertEqual(trace['hoppers'],len(run))
        self.assertEqual(trace['output'],zone['ports']['west output'])
        self.assertTrue(trace['test_block_returned'])
        self.assertEqual([built[q] for q in run],['minecraft:hopper@4']+4*['minecraft:hopper@2'])
        self.assertTrue(built[tuple(trace['output'])].startswith('minecraft:chest@'))
        cover = {tuple(r[:3]) for r in plan['blocks']}
        self.assertEqual(cover,{(x-1,h,z) for x,h,z in run[1:]})
        free = set(map(tuple,plan['keep_clear']))
        self.assertTrue(free.isdisjoint(cover|set(built)))
        self.assertIn((-10,2,-9),free)
        for x,y,z,light in plan['verified']['walk']:
            self.assertTrue({(x,y,z),(x,y+1,z)}<=free)
            self.assertGreaterEqual(light,8)
