import json
from pathlib import Path
from unittest import TestCase


def adjacent(p, q):
    return sum(abs(a - b) for a, b in zip(p, q)) == 1


class FarmCutoffs(TestCase):
    def setUp(self):
        path = Path(__file__).parent / 'hub-service-walk' / 'farming' / 'cutoffs.json'
        self.plan = json.loads(path.read_text())
        self.nets = self.plan['networks']

    def test_isolation_and_targets(self):
        self.assertTrue(self.plan['independent'])
        self.assertEqual(self.plan['channelsPerNetwork'], 2)
        self.assertEqual(self.plan['bus'], 'extract only')
        self.assertEqual(self.plan['filter'], [])
        self.assertEqual(self.plan['stationMode'], 'Active without signal')
        self.assertEqual(self.plan['emit'], 'at or above')
        cables = []
        for net in self.nets:
            emitter, bus = net['cables']
            self.assertEqual(emitter['part'], 'ME Level Emitter')
            self.assertEqual(bus['part'], 'ME Storage Bus')
            self.assertTrue(adjacent(emitter['at'], bus['at']))
            self.assertTrue(any(adjacent(c['at'], net['acceptor']) for c in (emitter, bus)))
            for part, target in [(bus, 'drawer'), (emitter, 'station')]:
                dx, dy, dz = {'east': (1, 0, 0), 'north': (0, 0, -1)}[part['face']]
                x, y, z = part['at']
                self.assertEqual([x + dx, y + dy, z + dz], net[target])
                self.assertTrue(all(not adjacent(prev, part['at']) for prev in cables))
            cables.extend([bus['at'], emitter['at']])
            feed = net['powerRoute'] + [net['acceptor']]
            self.assertTrue(all(adjacent(a, b) for a, b in zip(feed, feed[1:])))

    def test_energy_and_restarts(self):
        self.assertEqual({n['sample']: n['threshold'] for n in self.nets},
                         {'minecraft:log@2': 8192, 'minecraft:chorus_fruit@0': 1536})
        self.assertTrue(all(n['restart']['stoppedAgain'] for n in self.nets))
        self.assertEqual(sum(n['runningFEt'] - n['disabledFEt'] for n in self.nets) * 72000,
                         10080000)


class AubergineCutoff(TestCase):
    def setUp(self):
        path = Path(__file__).parent / 'hub-service-walk' / 'farming' / 'aubergine-cutoff.json'
        self.plan = json.loads(path.read_text())

    def test_facing(self):
        p = self.plan
        self.assertEqual(p['localChannels'], 1 + len(p['inputs']))
        w = p['wireless']
        self.assertEqual(w['channel'], 2)
        self.assertEqual(w['receiver'], [0, 0, 1])
        self.assertEqual(p['output']['relay'], 'east')
        x,y,z = p['output']['duct']
        self.assertEqual(w['transmitter'], [x+1,y,z])
        self.assertEqual(w['checks']['runningRipe'], [101,16])
        self.assertTrue(w['checks']['pausedAgain'])
        a, b = p['inputs']
        self.assertTrue(adjacent(a['emitter'], b['emitter']))
        self.assertTrue(adjacent(a['duct'], p['output']['duct']))
        self.assertTrue(adjacent(a['emitter'], p['bus']['at']))
        for sensor in p['inputs']:
            x, y, z = sensor['emitter']
            self.assertEqual(sensor['duct'], [x, y, z+1])
            self.assertEqual((sensor['face'], sensor['relay']), ('south', 'north'))

    def test_diesel_restart(self):
        p = self.plan
        self.assertEqual(p['stationMode'], 'Active without signal')
        self.assertEqual(p['networkPowerLoss'], 'Run')
        for fruit, seeds, power, expected in [(20000,16000,True,False), (19942,16000,True,True),
                (20000,15878,True,True), (20000,16000,False,True), (0,0,True,True)]:
            levels = {'fruit': fruit, 'seeds': seeds}
            duct = any((power and levels[t['stock']] >= t['highAt']) ^ t['inverted'] for t in p['inputs'])
            running = not (duct ^ p['output']['inverted'])
            self.assertEqual(running, expected)

    def test_drawer_filters(self):
        p = self.plan
        self.assertEqual(p['wiring'], {'covers': [], 'facades': []})
        bank = p['itemConnections']
        seed, fruit, out = bank['row']
        self.assertEqual([r['at'] for r in bank['row']],
                         [p['inputs'][1]['duct'], p['inputs'][0]['duct'], p['output']['duct']])
        self.assertEqual(bank['west'], [37, -4, -8])
        self.assertTrue(adjacent(bank['west'], seed['at']))
        self.assertEqual(seed['connections']['west'], 'TILE_CONNECTION')
        for r in (seed, fruit):
            self.assertEqual(r['below'], 'storagedrawers:controllerslave@0')
            self.assertEqual(r['connections']['north'], 'DUCT')
            self.assertEqual(r['connections']['down'], 'DUCT')
            self.assertEqual(r['down']['allow'], ['mysticalworld:aubergine@0', 'mysticalworld:aubergine_seed@0'])
            self.assertEqual((r['down']['tier'], r['down']['retain']), (0, 0))
        self.assertIsNone(out['down'])
        self.assertEqual(out['connections']['down'], 'TILE_CONNECTION')
        self.assertEqual(out['below'], 'storagedrawers:basicdrawers@0')

    def test_two_color_proposal(self):
        from itertools import product
        p = self.plan
        a, b = p['inputs']
        self.assertEqual((a['highAt'], b['highAt']), (20000, 16000))
        for fruit, seed, power in product((0,19999,20000,20001), (0,15999,16000,16001), (False,True)):
            values = (fruit, seed)
            outputs = [(power and n >= t['highAt']) ^ t['inverted']
                       for n, t in zip(values, p['inputs'])]
            pause = any(outputs) ^ p['output']['inverted']
            self.assertEqual(pause, power and fruit >= 20000 and seed >= 16000, (fruit, seed, power))

    def test_lamp_bench(self):
        b = self.plan['benchTrial']
        self.assertEqual(b['cellsRestored'], 8 * 6 * 5)
        blocks = {(x,y,z): k for x,y,z,k in b['blocks']}
        self.assertEqual(len(blocks), 6)
        for index, link in enumerate(b['inputs']):
            self.assertEqual(link, dict(at=[index,0,0], face='north', colorIndex=index))
            self.assertEqual(blocks[index,0,-1], 'minecraft:lever')
        self.assertEqual([blocks[x,0,0] for x in range(3)], ['enderio:item_redstone_conduit']*3)
        self.assertEqual(blocks[3,0,0], 'minecraft:redstone_lamp')
        self.assertEqual(b['output'], dict(at=[2,0,0], face='east', strong=False,
                         colors=[0,1], filter='enderio:item_redstone_and_filter@0'))
        self.assertEqual([(a,b) for a,b,c in b['readings']],
                         [(0,0),(1,0),(1,1),(0,1),(0,0),(0,1),(1,1),(1,0),(0,0)])
        for first, second, lit in b['readings']:
            self.assertIs(lit, first and second)
