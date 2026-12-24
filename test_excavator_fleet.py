import json
import math
import unittest
import xml.etree.ElementTree as xml
from pathlib import Path

ROOT = Path(__file__).parent / "hub-service-walk/excavator"


def read(name):
    return json.loads((ROOT / name).read_text())


def plus(a, b):
    return [x + y for x, y in zip(a, b)]


class Fleet(unittest.TestCase):
    def test_motor_routes(self):
        doc = read('fleet.json')
        self.assertEqual(doc['maxConcurrentRuns'], 1)
        self.assertEqual(doc['timerTicks'], 840)
        self.assertEqual(doc['minimumSignal'], 12)
        self.assertEqual({s['name'] for s in doc['sites']}, {'Coal', 'Magnetite', 'Cinnabar'})
        root = xml.parse(ROOT / 'fleet.svg')
        labels = [t.text for t in root.iter('{http://www.w3.org/2000/svg}text')]
        for site in doc['sites']:
            self.assertIn(site['name'], labels)
            base = site['center']
            plan = read(site['source'])
            if site['name'] == 'Coal':
                path = plan['supplyFromEastUpSouth']
                stand = read('charge-relay.json')['console']['operatorFeet']
            else:
                spans = [r for r in plan['power']['spans'] if r['item'].endswith('@7')]
                path = [spans[0]['start']] + [r['end'] for r in spans]
                stand = plan['landing']['operatorFeet']
            self.assertEqual([plus(base, p) for p in path], site['mv'])
            self.assertEqual(plus(base, stand), site['stand'])
            self.assertEqual(plus(base, [0, 0, -5]), site['drawer'])
            self.assertEqual(plan['console']['ticks'], doc['timerTicks'])
            self.assertEqual(site['mv'][0], [-17, 1, 1])
            for a, b in zip(site['mv'],site['mv'][1:]):
                self.assertLessEqual(math.dist(a,b),16)

    def test_layers(self):
        doc = read('fleet.json')
        layout = read(doc['placement'])
        coal = read('north.json')
        self.assertEqual({tuple(r) for r in layout['cells'] if r[-1] != 'd'},
                         {tuple(r) for r in coal['blocks']})
        occupied = set()
        for site in doc['sites']:
            for cell in layout['cells']:
                q = tuple(plus(site['center'], cell[:3]))
                self.assertNotIn(q, occupied)
                occupied.add(q)
        self.assertEqual(len(occupied), 240)

    def test_coal_return(self):
        doc = read('fleet.json')
        route = doc['coalLink']
        tap = read('drawer-link.json')['path'][route['drawerLineIndex']]['at']
        self.assertEqual(tap, plus(route['wheelFromLiftFloor'], route['junction']))
        cable = [route['junction']] + route['new']
        self.assertEqual(len(set(map(tuple, cable))), 7)
        for a, b in zip(cable, cable[1:]):
            self.assertEqual(math.dist(a,b), 1)
        self.assertEqual(plus(cable[1], [0,1,0]), route['lamp']['at'])
        self.assertEqual(plus(cable[-1], [0,1,0]), read('north.json')['drawer']['at'])
        port = route['port']
        self.assertEqual(port['at'], cable[-1])
        self.assertEqual((port['mode'], port['face'], port['active']), ('READ','up',True))
        self.assertEqual(sum(len(v['faces']) for v in route['removed_facades']), 10)
        self.assertEqual(route['removed_facades'][-1]['faces'], ['north','west'])
        self.assertEqual(sum(route['drawerAfterFourRuns']), 70)
        self.assertEqual(doc['coalTest']['after'], [13,0,1,0])
        self.assertTrue(doc['coalTest']['manualStop'])
        self.assertGreaterEqual(doc['coalTest']['light'][0], 8)
