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
