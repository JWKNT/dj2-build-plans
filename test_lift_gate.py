"""Check the mining arch against the lift and its service riser."""
import json
import unittest
from collections import Counter
from pathlib import Path


class LiftGate(unittest.TestCase):
    def test_access(self):
        folder = Path(__file__).parent / 'hub-service-walk/excavator'
        lift = json.loads((folder/'lift.json').read_text())
        arch = json.loads((folder/'lift-gate.json').read_text())
        for field in ('anchor','axes'):
            self.assertEqual(arch[field],lift[field])
        self.assertTrue(arch['palette'].items() <= lift['palette'].items())
        places = {(x,y,z): key for x,y,z,key in arch['blocks']}
        self.assertEqual(len(places),len(arch['blocks']))
        self.assertEqual(Counter(places.values()),dict(B=6,S=4,G=2,L=3))
        for (x,y,z),key in places.items():
            self.assertEqual(z,3)
            self.assertEqual(places[-x,y,z],key)
        self.assertEqual({p for p in places if p[1]==1},{(-3,1,3),(3,1,3)})
        self.assertEqual(set(map(tuple,arch['clear'])),{(x,y,3) for x in range(-2,3) for y in (1,2,3)})
        self.assertEqual(set(map(tuple,arch['preserve'])),{(1,y,1) for y in range(1,6)})
        self.assertTrue(set(places).isdisjoint(map(tuple,arch['clear'] + arch['preserve'])))
        self.assertTrue(set(places).isdisjoint(tuple(p[:3]) for p in lift['blocks']))
        self.assertGreaterEqual(arch['minimumLight'],8)
        self.assertGreater(arch['surveyed'],100)
        self.assertEqual(arch['covers'] + arch['facades'],[])
