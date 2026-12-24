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

    def test_workshop_order(self):
        counts = Counter(''.join(sum(self.plan['layers'], [])))
        h, g, t, s = (counts[k] for k in 'HGTS')
        radiators = (t - 1 + 1) // 2  # one spare
        scaffolds = (s + 1) // 2
        mechanical = h * 2
        steel = (4*h + 4*scaffolds, 2*mechanical + 10*g + 4*radiators, 4*scaffolds)
        self.assertEqual(steel, (64, 108, 12))
        self.assertEqual(sum(steel), 184)
        self.assertEqual(4*radiators, 16)
        self.assertEqual(h + 2*g, 21)
        coils = g * 8 - 3  # three spare plain coils
        self.assertEqual((coils, 4*coils, 2*coils), (29, 116, 58))
        self.assertEqual(3*((counts['P']+2)//3) - counts['P'], 1)

    def test_standby_walk(self):
        b = self.plan['standby']
        g = self.plan['generator']
        self.assertEqual(b['transferCapacityMB'] * g['bucketTicks'] / 1000 / 20, 200)
        route = [b['tap'], b['transfer'], *b['path']]
        self.assertEqual(len(set(map(tuple, route))), 17)
        for left, right in zip(route, route[1:] + [[1, 0, 0]]):
            self.assertEqual(sum(abs(x-y) for x,y in zip(left,right)), 1)
        self.assertEqual(self.plan['layers'][0][0][2], 'P')
        for x, y, z in route:
            self.assertFalse(-1 <= x <= 1 and 0 <= y <= 2 and 0 <= z <= 4)
            if x <= -2:
                self.assertGreaterEqual(y, 3)
        self.assertLess(b['signalAliveFrom'], b['enableAtOrBelow'])
        self.assertGreater(b['resetAtOrAbove'] - b['enableAtOrBelow'], 1)

    def test_clearances(self):
        p = self.plan['panel']
        power = p['power']
        b = self.plan['standby']
        occupied = {(x-1, y, z)
                    for y, layer in enumerate(self.plan['layers'])
                    for z, row in enumerate(layer)
                    for x, kind in enumerate(row) if kind != '.'}
        self.assertIn(tuple(p['control']), occupied)
        x, y, z = power['generator']
        self.assertIn((x, y-1, z), occupied)
        installed = [
            *p['backing'], p['torch']['at'], *p['dust'], p['lamp'],
            *(p[key][lever] for key in ('levers','signs') for lever in ('enable','manual')),
            *(s['at'] for s in p['signalConnectors'] + p['gates']),
            power['generator'], power['cube'], power['cubeTap'], power['relay'], *power['through'],
            b['tap'], b['transfer'], *b['path']
        ]
        for pos in map(tuple, installed):
            self.assertNotIn(pos, occupied)
            occupied.add(pos)

    def test_panel(self):
        p = self.plan['panel']
        self.assertEqual(len(p['dust']), 6)
        path = [p['levers']['manual'], *p['dust'], p['lamp'], p['control']]
        for a, b in zip(path, path[1:]):
            self.assertEqual(sum(abs(x-y) for x,y in zip(a,b)), 1)
        x,y,z = path[0]
        self.assertEqual(p['levers']['enable'], [x,y+1,z])
        self.assertEqual([g['at'] for g in p['gates']], [[x+1,y+2,z],[x+1,y+1,z]])
        power = p['power']
        x,y,z = power['cube']
        self.assertEqual(power['cubeSide'], 'north')
        self.assertEqual(power['cubeTap'], [x+1,y,z])
        self.assertEqual(power['through'], [[1,h,-1] for h in (3,4,5)])

    def test_signal_bus(self):
        p = self.plan['panel']
        connectors = p['signalConnectors']
        self.assertCountEqual([(s['channel'],s['mode']) for s in connectors],
                              [(c,m) for c in range(3) for m in ('input','output')])
        wires = p['signalWireIndices']
        self.assertEqual(len(wires), 5)
        seen = {0}
        for _ in wires:
            for a,b in wires:
                if a in seen or b in seen:
                    seen.update([a,b])
        self.assertEqual(seen, set(range(len(connectors))))

    def test_manual_delivery(self):
        test = self.plan['manualTest']
        g = self.plan['generator']
        ticks, remainder = divmod((test['isolatedStartMB'] - test['isolatedEndMB']) * g['bucketTicks'], 1000)
        self.assertEqual(remainder, 0)
        self.assertEqual(ticks * g['fePerTick'], test['grossFE'])
        self.assertGreater(test['bankEndFE'], test['bankStartFE'])
        self.assertLess(test['bankEndFE'] - test['bankStartFE'], test['grossFE'])
        self.assertLess(test['bankEndFE'], self.plan['standby']['bankFE'])

    def test_shared_tank_feed(self):
        feed = self.plan['primaryFeed']
        self.assertEqual(feed['conduit'], 'enderio:item_liquid_conduit@0')
        path = feed['path']
        self.assertEqual(len(set(map(tuple, path))), 9)
        for a, b in zip(path, path[1:]):
            self.assertEqual(sum(abs(x-y) for x,y in zip(a,b)), 1)
        self.assertEqual(feed['extract'], dict(index=0, face='down', signal='IGNORE'))
        self.assertEqual(feed['outputs'], [dict(index=i, face='north', mode='OUTPUT') for i in (6,8)])
        self.assertEqual(path[6], self.plan['standby']['tap'])
        self.assertEqual(feed['test']['primaryMB'], self.plan['standby']['internalCapacityMB'])
