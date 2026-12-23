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

    def test_covers(self):
        covers = {(tuple(c['at']),c['face']) for c in counter['covers']}
        self.assertEqual(len(covers),6)
        for drawer in counter['drawers']:
            x,y,z = drawer['at']
            self.assertIn(((x,y+1,z), 'east'), covers)
        self.assertTrue(all(face in ('east','west') for p,face in covers))
        self.assertEqual({p for p,face in covers if face=='west'},
                         {tuple(compost['inlet']), tuple(slime['inlet'])})
