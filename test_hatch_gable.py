"""Check the installed gable and directory against the entrance structures."""
import json
import unittest
from collections import Counter
from xml.etree import ElementTree as ET

from test_service_hatch import SITE, read
from test_tower_windows import structure


class HatchGable(unittest.TestCase):
    def test_roof(self):
        plan = read('hatch-gable.json')
        roof = {(x,y,z): c for x,y,z,c,_ in plan['blocks']}
        self.assertEqual(Counter(roof.values()), dict(B=9, S=8, G=5, L=3))
        self.assertEqual(Counter(plan['palette'][c] for c in roof.values()), plan['inventory'])
        base = read('hatch-arcade.json')
        self.assertEqual(plan['anchor'], base['anchor'])
        support = {tuple(row[:3]) for row in base['blocks']}
        for x,y,z,c,_ in plan['blocks']:
            self.assertEqual(z, 5)
            self.assertIn((x,y-1,z), support)
            self.assertNotIn((x,y,z), support)
            self.assertEqual(roof[160-x,y,z], c)
            support.add((x,y,z))
        self.assertEqual({(x,y,z) for x,y,z,n in plan['roof_light'] if n >= 8},
                         {(x,10-abs(80-x),5) for x in range(76,85)})
        ET.parse(SITE / 'hatch-gable.svg')

    def test_components(self):
        for name in ('hatch-gable', 'farm-directory'):
            plan = read(name + '.json')
            nbt = structure(SITE / (name + '.nbt'))
            self.assertEqual(nbt['entities'], [])
            lo, hi = plan['bounds']
            self.assertEqual(nbt['size'], [b-a+1 for a,b in zip(lo,hi)])
            cells = {tuple(row[:3]): row[3] for row in plan['blocks']}
            self.assertEqual(len(cells), len(plan['blocks']))
            for item in ('plan','hatch-arcade','hatch-labels','fork-signs','four-points','spiral','deck-screen'):
                old = read(item + '.json')
                self.assertEqual(old['anchor'], plan['anchor'])
                self.assertTrue(cells.keys().isdisjoint(tuple(row[:3]) for row in old['blocks']), item)
            labels = {tuple(row[:3]): row[3] for row in plan.get('labels', [])}
            if name == 'farm-directory':
                self.assertEqual(set(labels), {(83,2,4),(83,3,4)})
                self.assertEqual(labels[83,3,4], ["NINEFOLD","FARM VIA B","LIGHT SWITCH","BY AIRLOCK"])
                self.assertEqual(labels[83,2,4], ["LOOK ABOVE","LEFT GOLD LAMP","LEAVE LIGHTS ON","OWNER STARTS"])
                posts = {tuple(row[:3]): row[3] for row in read("east-frame.json")["blocks"]}
                self.assertEqual([posts[x+1,y,z] for x,y,z in sorted(labels)], ["S","E"])
                self.assertEqual(plan['properties']['P']['facing'], 'west')
            for block in nbt['blocks']:
                pos = tuple(a+b for a,b in zip(lo,block['pos']))
                code = cells.pop(pos)
                self.assertEqual(nbt['palette'][block['state']], {
                    'Name': plan['palette'][code].split('@')[0],
                    'Properties': plan['properties'][code]})
                if pos in labels:
                    text = [json.loads(block['nbt']['Text'+str(i)])['text'] for i in range(1,5)]
                    self.assertEqual(text, labels.pop(pos))
            self.assertFalse(cells or labels)
