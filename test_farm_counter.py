import json
import unittest
from pathlib import Path

root = Path(__file__).parent / 'hub-service-walk' / 'farming'
counter = json.loads((root / 'farm-counter.json').read_text())
compost = json.loads((root / 'compost.json').read_text())['return']
slime = json.loads((root / 'slime-collector.json').read_text())['return']


class FarmCounter(unittest.TestCase):
    def test_receivers(self):
        drawers = counter['drawers']
        self.assertEqual(len(set(d['lock'] for d in drawers)), 4)
        for d, product in zip(drawers, (compost, slime)):
            self.assertEqual(d['at'], product['drawer'])
            self.assertEqual(d['lock'], product['whitelist'][0])
            self.assertEqual(d['facing'], product['front'])
            self.assertFalse(d['void'])

    def test_feet(self):
        base = {tuple(p) for p in counter['foot']}
        self.assertEqual(len(base), 5)
        for d in counter['drawers']:
            x,y,z = d['at']
            self.assertIn((x,y-1,z), base)

    def test_exposed_inlets(self):
        self.assertEqual(counter['covers'], [])
        ports = counter['inlets']
        self.assertEqual(len(ports), len(counter['drawers']))
        for inlet, drawer in zip(ports, counter['drawers']):
            x,y,z = drawer['at']
            self.assertEqual(inlet['at'], [x,y+1,z])
            self.assertEqual(inlet['side'], 'down')
            self.assertEqual(inlet['type'], 'thermaldynamics:duct_32@0')
        self.assertEqual(ports[0]['at'], compost['inlet'])
        self.assertEqual(ports[1]['at'], slime['inlet'])
