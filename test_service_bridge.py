"""Check the link between the original furnace bay and the gallery."""
from collections import Counter
import json
import unittest
from test_service_hatch import SITE, read
from test_tower_windows import structure


class ServiceBridge(unittest.TestCase):
    def test_link(self):
        link = read('service-bridge.json')
        west = json.loads((SITE.parent / 'heavy-machinery' / 'plan.json').read_text())
        east = read('plan.json')
        for plan in [west, east]:
            for k in ['anchor', 'axes']:
                self.assertEqual(link[k], plan[k])
        base = {tuple(row[:3]): row[3] for plan in [west, east] for row in plan['blocks']}
        new = {tuple(row[:3]): row[3] for row in link['blocks']}
        self.assertEqual(len(new), len(link['blocks']))
        self.assertFalse(base.keys() & new.keys())
        self.assertEqual(Counter(new.values()), dict(S=26, E=21, L=3))
        self.assertEqual(Counter(link['palette'][v] for v in new.values()), link['inventory'])
        self.assertEqual(link['remove'], [[59, 1, z, 'E'] for z in range(-13, -10)] + [[60,1,-4,'E'], [61,1,-4,'E']])
        for x, h, z, k in link['remove']:
            self.assertEqual(base.pop((x, h, z)), k)
        floor = {(x, 0, z) for x in range(60, 64) for z in range(-14, -4)}
        floor |= {(64, 0, z) for z in range(-14, -11)}
        rail = {(x, 1, -14) for x in range(60, 65)} | {(64, 1, -13), (64, 1, -12)}
        self.assertEqual(set(new), floor | rail)
        self.assertEqual({q for q, k in new.items() if k == 'L'},
                         {(61, 0, -12), (62, 0, -8), (62, 1, -14)})
        power = read('equipment.json')['power']
        self.assertEqual(power['connector'], [63, 4, -9])
        self.assertEqual(power['cables'][:2], [[64, 4, -9], [64, 3, -9]])
        self.assertEqual(power['from_relay'], [49, 7, -13])
        self.assertEqual(power['wire'], 'ELECTRUM_INS')
        self.assertEqual(power['observed']['connector_rf'], 8192)
        self.assertEqual(power['observed']['clearance'], 3.5)
        self.assertEqual(min(row[1] for row in power['curve']), 4.5)
        self.assertTrue(all(h < 6 for x, h, s in power['curve'] if 59 <= x < 64))
        self.assertEqual([v['east'] for v in power['idle']], [66, 70, 74, 78])
        self.assertTrue(all(v['energy'] == v['capacity'] > 0 for v in power['idle']))
        self.assertNotIn(tuple(power['connector']), new)
        self.assertFalse(set(map(tuple, power['cables'])) & new.keys())
        walk = {(x, 1, z) for x, h, z in floor} - rail
        walk |= {tuple(r[:3]) for r in link['remove']}
        self.assertEqual(len(walk), 41)
        self.assertCountEqual(walk, [tuple(r[:3]) for r in link['walk_light']])
        self.assertTrue(all(8 <= r[3] <= 15 for r in link['walk_light']))
        for x, h, z in walk:
            self.assertIn((x, 0, z), base.keys() | new.keys())
            for y in [1, 2]:
                self.assertNotIn((x, y, z), base.keys() | new.keys())
        nbt = structure(SITE / 'service-bridge.nbt')
        self.assertEqual(nbt['size'], [5, 2, 10])
        for r in nbt['blocks']:
            pos = tuple(a+b for a, b in zip(r['pos'], link['bounds'][0]))
            key = new.pop(pos)
            self.assertEqual(nbt['palette'][r['state']], {
                'Name': link['palette'][key].split('@')[0],
                'Properties': link['properties'][key]})
        self.assertFalse(new)

    def test_canopy(self):
        roof = read('service-canopy.json')
        floor = read('service-bridge.json')
        self.assertEqual(roof['anchor'], floor['anchor'])
        self.assertEqual(roof['axes'], floor['axes'])
        pier = {(64,h,-13):k for h,k in enumerate('BESB',2)}
        self.assertIn([64,1,-13,'E','rail'],floor['blocks'])
        beams = {(x,6,z) for x in range(59,64) for z in (-13,-6)}
        beams.update((64,6,z) for z in range(-13,-10))
        panes = {(x,6,z) for x in range(59,64) for z in range(-12,-6)}
        desired = {**pier, **dict.fromkeys(beams,'E'), **dict.fromkeys(panes,'G')}
        self.assertEqual(len(desired),47)
        self.assertEqual(len(roof['blocks']),len(desired))
        self.assertEqual({tuple(r[:3]):r[3] for r in roof['blocks']},desired)
        self.assertCountEqual([tuple(r[:3]) for r in roof['beam_light']], [(x,7,z) for x,_,z in beams])
        self.assertTrue(all(8 <= r[3] <= 15 for r in roof['beam_light']))
        self.assertEqual(Counter(roof['palette'][v] for v in desired.values()),roof['inventory'])
        self.assertEqual(roof['palette']['G'],'chisel:glass@4')
        for src in [read('plan.json'),read('riser.json'),floor,
                    json.loads((SITE.parent/'heavy-machinery'/'plan.json').read_text())]:
            self.assertFalse(desired.keys() & {tuple(row[:3]) for row in src['blocks']})
        nbt=structure(SITE/'service-canopy.nbt')
        self.assertEqual(nbt['size'],[6,5,8])
        for block in nbt['blocks']:
            pos = tuple(a+b for a,b in zip(block['pos'],roof['bounds'][0]))
            key = desired.pop(pos)
            self.assertEqual(nbt['palette'][block['state']], {
                'Name':roof['palette'][key].split('@')[0],
                'Properties':roof['properties'][key]})
        self.assertFalse(desired)

    def test_diagram(self):
        from xml.etree import ElementTree
        svg = ElementTree.parse(SITE/'service-bridge.svg')
        texts = [e.text for e in svg.iter('{http://www.w3.org/2000/svg}text') if e.attrib.get('fill')=='#7beada']
        self.assertCountEqual([int(t) for t in texts if t and t.isdigit()],
                              [r[3] for r in read('service-bridge.json')['walk_light']])
