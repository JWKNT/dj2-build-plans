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
        self.assertEqual(p['targets']['bank']['access'], 'up')
        self.assertEqual(s['rows'][1]['target'],'bank')
        self.assertTrue(s['rows'][1]['percent'])
        self.assertEqual(s['rows'][2]['target'],'diesel')
        self.assertFalse(s['rows'][2]['percent'])
        self.assertEqual(p['targets']['bank']['capacityFE']*p['advisoryPercent'],100*p['advisoryFE'])
        self.assertIn(str(p['advisoryPercent'])+'%',s['rows'][3]['text'])

    def test_installed_screen(self):
        self.assertTrue(self.screen['bright'])
        self.assertTrue(self.screen['rows'][0]['large'])
        self.assertEqual(self.screen['controller']['screensFound'], 1)
        observed = self.plan['observations']
        self.assertGreaterEqual(min(observed['walkLight']), 8)
        self.assertLessEqual(observed['fuelMB'], self.plan['targets']['diesel']['capacityMB'])
        self.assertGreater(len(set(observed['bankPercent'])), 1)
        self.assertEqual(observed['clients'], 2)

    def test_controller_reach(self):
        controller = self.screen['controller']
        x,y,z = controller['at']
        self.assertEqual([x,y,z+1],controller['powerSouth'])
        self.assertEqual(controller['feed'],'enderio:item_power_conduit@0')
        self.assertAlmostEqual(math.dist(self.screen['at'],controller['at']),30.61,places=2)
        self.assertLess(math.dist(self.screen['at'],controller['at']),self.screen['controllerRadius'])

    def test_guard(self):
        p = self.plan
        g = p['guard']
        tank = tuple(p['targets']['diesel']['at'])
        x,y,z = tank
        self.assertEqual(g['westApproach'], [x-1,y,z])
        fence = set(map(tuple,g['positions']))
        self.assertEqual(fence, {(x+i,y,z+j) for i in (-1,0,1) for j in (1,2)
                                 if i or j == 2})
        self.assertEqual(g['wire'][0], p['excludeFooting'][0])
        self.assertEqual(g['wire'], [[x,y-1,z+1],[x,y+4,z+1]])
        self.assertNotIn((x,y,z+1),fence)
        self.assertNotIn(tuple(g['westApproach']),fence)
