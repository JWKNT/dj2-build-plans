import json
import math
from pathlib import Path
from unittest import TestCase


class LiftDisplay(TestCase):
    def setUp(self):
        root = Path(__file__).parent / 'hub-service-walk' / 'excavator'
        self.lift = json.loads((root / 'lift.json').read_text())
        self.plan = json.loads((root / 'lift-display.json').read_text())
        self.screen = self.plan['screen']

    def test_sightline(self):
        p, s = self.plan, self.screen
        for key in ('axes', 'anchor'):
            self.assertEqual(p[key], self.lift[key])
        top = max(self.lift['landings'])
        self.assertEqual(p['landing'], [0, top, 0])
        self.assertEqual(s['face'], 'west')
        self.assertEqual(s['at'], [3, top+2, 0])
        self.assertEqual(s['support'], [4, top+2, 0])
        clear = {(x, top+h, 0) for h in (1,2) for x in range(3)}
        self.assertEqual(set(map(tuple,p['keepClear'])), clear)
        self.assertTrue(clear.isdisjoint((x,y,z) for x,y,z,_ in self.lift['blocks']))

    def test_modules(self):
        p, s = self.plan, self.screen
        self.assertEqual(sum(p['modulesFEPerTick'][row['module']] for row in s['rows']),
                         p['estimatedModuleLoadFEPerTick'])
        for row in s['rows']:
            if 'target' in row:
                target = p['targets'][row['target']]
                self.assertLess(math.dist(s['at'], target['at']),target['range'])
        self.assertEqual(s['rows'][1]['target'],'bank')
        self.assertTrue(s['rows'][1]['percent'])
        self.assertEqual(s['rows'][2]['target'],'diesel')
        self.assertFalse(s['rows'][2]['percent'])
        self.assertEqual(p['targets']['bank']['capacityFE']*p['advisoryPercent'],100*p['advisoryFE'])
        self.assertIn(str(p['advisoryPercent'])+'%',s['rows'][3]['text'])
