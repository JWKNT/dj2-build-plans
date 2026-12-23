import json
import unittest
from collections import Counter
from pathlib import Path


class DieselCapacity(unittest.TestCase):
    def setUp(self):
        root = Path(__file__).parent / 'hub-service-walk' / 'excavator'
        self.plan = json.loads((root / 'peak-diesel.json').read_text())
        self.lift = json.loads((root / 'lift-display.json').read_text())

    def test_materials(self):
        layers = self.plan['layers']
        self.assertEqual(len(layers),3)
        self.assertTrue(all(len(y)==5 for y in layers))
        rows = sum(layers, [])
        self.assertTrue(all(len(r)==3 for r in rows))
        self.assertEqual(Counter(''.join(rows)), dict(P=5,S=6,G=4,R=1,H=13,T=9, **{'.':7}))

    def test_balance(self):
        g = self.plan['generator']
        self.assertEqual(g['bufferMB'], self.lift['targets']['diesel']['capacityMB'])
        consumption = 1000 / g['bucketTicks']
        def output(machine):
            t = self.plan[machine]
            return t['yieldMB'] * t.get('maximumParallel',1) / t['processTicks']
        r = self.plan['refinery']
        self.assertEqual(output('fermenter'), r['ethanolMB'])
        self.assertGreaterEqual(output('squeezer'), r['oilMB'])
        self.assertEqual(output('refinery'), 2 * consumption)
        self.assertEqual(g['bufferMB'] / (2 * consumption), 11250)
        self.assertEqual(2 * consumption * self.plan['wheelTicks'], 13440)
        self.assertEqual(g['bufferMB'] / consumption * g['fePerTick'], 92160000)
