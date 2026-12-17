"""Check the east bench overlay against the hub and its service reservations."""
from pathlib import Path
import unittest
import json
import gzip
from math import dist

home = Path(__file__).parent / 'me-hub'


def load(name):
    return json.loads((home / (name + '.json')).read_text())


class EastCounter(unittest.TestCase):
    def test_topology(self):
        plan = load('east-counter')
        feed = plan['feed']
        line = feed['transport']
        rise = feed['downstream']
        self.assertEqual(line, [[x, -1, 4] for x in range(6, 16)])
        self.assertEqual(line, plan['verified']['transport'])
        self.assertEqual(rise, [[15, h, 4] for h in range(3)])
        self.assertEqual(feed['output']['at'], line[-1])
        self.assertEqual(feed['output']['face'], 'up')
        self.assertEqual(feed['terminal']['at'], rise[-1])
        self.assertEqual(feed['terminal']['face'], 'west')
        self.assertEqual([(a,b) for a in line for b in rise if dist(a,b)==1], [(line[-1],rise[0])])
        net = load('first-link')
        hubs = net['transport_cable'] + net['tunnel_cable_cores']
        self.assertIn(feed['branch_from'], hubs)
        adjacent = {(tuple(a),tuple(b)) for a in line for b in hubs if dist(a,b) == 1}
        self.assertEqual(adjacent, {(tuple(line[0]),tuple(feed['branch_from']))})

    def test_counter(self):
        plan = load('east-counter')
        hull = load('plan')
        self.assertEqual(plan['anchor'], hull['anchor'])
        self.assertEqual(plan['axes'], hull['axes'])
        blocks = {(x,y,z): k for x,y,z,k in plan['blocks']}
        self.assertEqual(len(blocks), 12)
        self.assertEqual(blocks[15,1,3], 'W')
        self.assertEqual(blocks[15,1,5], 'B')
        self.assertEqual(blocks[15,3,4], 'L')
        self.assertEqual(plan['verified']['opened_from_access_tile'], [[15,1,3],[15,1,5]])
        self.assertTrue(all(dist(plan['access'], point) < 4 for point in plan['verified']['opened_from_access_tile']))
        feed = plan['feed']
        positions = set(blocks) | set(map(tuple,feed['transport'] + feed['downstream']))
        self.assertEqual(len(positions), 25)
        self.assertTrue(positions.isdisjoint(map(tuple,plan['keep_clear'])))
        self.assertTrue(all(z>2 for x,y,z in positions))
        self.assertTrue(positions.isdisjoint(tuple(v[:3]) for v in load('services')['cells']))
        existing = {(x,y,z): k for x,y,z,k,phase in hull['blocks']}
        self.assertEqual([[*q,existing[q]] for q in positions if q in existing],feed['remove'])
        raw = gzip.decompress((home/'east-counter.nbt').read_bytes())
        for v in plan['palette'].values():
            self.assertIn(v.split('@')[0].encode(),raw)
