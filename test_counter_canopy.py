"""The canopy targets the installed stations and leaves the lane and signs clear."""
import unittest
from collections import Counter
from xml.etree import ElementTree as ET

from test_service_hatch import SITE, read
from test_tower_windows import structure


class CounterCanopy(unittest.TestCase):
    def test_supports_and_alignment(self):
        plan = read('counter-canopy.json')
        base = read('plan.json')
        self.assertEqual(plan['anchor'], base['anchor'])
        block = {tuple(row[:3]): row[3] for row in base['blocks']}
        built = {}
        for x,y,z,c,_ in plan['blocks']:
            self.assertEqual(y, 4)
            self.assertNotIn((x,y,z), block)
            self.assertNotIn((x,y,z), built)
            if z == -5:
                self.assertEqual(block[x,y,z-1], 'S')
                self.assertIn(c, 'BL')
            else:
                self.assertEqual((z,c), (-4, 'S'))
                self.assertEqual(built[x,y,z-1], 'B')
            built[x,y,z] = c
        self.assertEqual(Counter(built.values()), dict(S=5, B=13, L=4))
        self.assertEqual(Counter(plan['palette'][c] for c in built.values()), plan['inventory'])
        self.assertEqual({x for (x,y,z),c in built.items() if c=='S'}, set(range(64,81,4)))
        machines = read('equipment.json')['stations']
        self.assertEqual(plan['stations'], [
            {key: row[key] for key in ('name','machine','label')} for row in machines])
        for row in machines:
            x,y,z = row['label']
            self.assertEqual(built[x,y+2,z], 'L')
            self.assertEqual(row['machine'], [x,y-1,z-1])
            self.assertTrue({tuple(row[key]) for key in ('label','intake','output','machine')}.isdisjoint(built))
        for name in ('hatch-arcade','south-arcade','road-markers','hatch-gable'):
            self.assertTrue(set(tuple(r[:3]) for r in read(name+'.json')['blocks']).isdisjoint(built))

    def test_light_and_structure(self):
        plan = read('counter-canopy.json')
        cells = {tuple(r[:3]): r[3] for r in plan['blocks']}
        self.assertEqual({(x,h-1,z) for x,h,z,n in plan['roof_light'] if n>=8}, set(cells))
        self.assertEqual({(x,h,z) for x,h,z,n in plan['lane_light'] if n>=8},
                         {(x,1,z) for x in range(64,81) for z in range(-3,1)})
        n = structure(SITE / 'counter-canopy.nbt')
        self.assertEqual(n['size'], [17,1,2])
        self.assertFalse(n['entities'])
        for b in n['blocks']:
            c = cells.pop(tuple(i+j for i,j in zip(plan['bounds'][0],b['pos'])))
            self.assertEqual(n['palette'][b['state']], {
                'Name': plan['palette'][c].split('@')[0], 'Properties': plan['properties'][c]})
        self.assertFalse(cells)
        ET.parse(SITE / 'counter-canopy.svg')
