import json
import unittest

from test_service_hatch import SITE, read
from test_tower_windows import structure


class ServiceLabels(unittest.TestCase):
    def test_location(self):
        p = read('ninefold-signs.json')
        labels = {(x, y, z): lines for x, y, z, lines in p['labels']}
        self.assertEqual(set(labels), {(78, -119, 15), (79, -121, 20), (81, -121, 20)})
        self.assertEqual(labels[79, -121, 20][0], 'LIVE MASHER')
        self.assertEqual(labels[81, -121, 20][0], 'LIGHTS ONLY')
        self.assertEqual(labels[78, -119, 15][-1], 'Bottom right')
        templates = read('ninefold-equipment.json')['settings']['drawer_bank']['templates']
        row = next(r[3] for r in templates if r[:3] == [77, -121, 15])
        self.assertEqual(row[3], 'minecraft:glass_bottle@0')
        self.assertEqual(p['inventory'], {'minecraft:sign@0': 3})
        panels = {tuple(r[:3]): r[3] for r in read('panels.json')['blocks']}
        for x in (79, 81):
            self.assertEqual(panels[x, -121, 21], 'L')

    def test_structure(self):
        p = read('ninefold-signs.json')
        labels = {tuple(r[:3]): r[3] for r in p['labels']}
        f = structure(SITE / 'ninefold-signs.nbt')
        self.assertFalse(f['entities'])
        lo, hi = p['bounds']
        self.assertEqual(f['size'], [b-a+1 for a,b in zip(lo, hi)])
        for block in f['blocks']:
            pos = tuple(a+b for a,b in zip(lo, block['pos']))
            expected = 'east' if pos[2] == 15 else 'north'
            self.assertEqual(f['palette'][block['state']], {
                'Name': 'minecraft:wall_sign', 'Properties': {'facing': expected}})
            lines = [json.loads(block['nbt'][f'Text{i}'])['text'] for i in range(1,5)]
            self.assertEqual(lines, labels.pop(pos))
            self.assertTrue(all(len(line) <= 15 for line in lines))
        self.assertFalse(labels)
