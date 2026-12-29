"""The reaction chamber must leave the isotope bench and service aisle usable."""
import json
import unittest
from collections import Counter
from test_solar_court import cells, parts, plant, site
from test_solar_boiler import body, service

layout = json.loads((site / 'reaction.json').read_text())
routes = layout['routes']
chamber, interface = map(tuple, (layout['chamber'], layout['interface']))
links = Counter(tuple(pos) for r in routes.values() for pos in r['via'])
built = set(links) | {chamber, interface}


class TestReaction(unittest.TestCase):
    def test_fit(self):
        self.assertEqual(layout['hubOffset'], plant['hubOffset'])
        self.assertEqual(built & cells.keys(), set(map(tuple, layout['displacedFloor'])))
        bench = plant['isotopes']
        old = {tuple(p['at']) for p in bench['parts'] + bench['automatic']}
        self.assertFalse(built & (old | parts.keys() | body.keys() | service.keys()))
        self.assertFalse(built & set(map(tuple, layout['keepClear'] + bench['walkways'])))
        for x, y, z in built:
            self.assertIn((x,0,z), cells)
            self.assertNotEqual(z, 7)
            self.assertNotIn([x,z], [[a,c] for a,b,c in bench['openSkyFrom']])
        self.assertEqual({q:n for q,n in links.items() if n>1}, {(6,1,6):2})
        self.assertEqual([k for k,r in routes.items() if [6,1,6] in r['via']], ['steam','energy'])

    def test_run(self):
        def connects(*path):
            for p,q in zip(path,path[1:]):
                self.assertEqual(sum(abs(a-b) for a,b in zip(p,q)), 1, (p,q))
        steam = routes['steam']
        self.assertEqual(service[tuple(steam['tank'])], 'T')
        connects(steam['tank'], *steam['via'], chamber)
        connects(chamber, *routes['gas']['via'], chamber)
        connects(chamber, *routes['item']['via'], interface, chamber)
        connects(*routes['energy']['via'], chamber)
        self.assertEqual((len(routes['gas']['via']),len(routes['item']['via'])), (3,2))
        self.assertNotRegex(str(layout), 'facade|cover|thermaldynamics')

    def test_fuel(self):
        r = layout['recipe']
        reserve = 840
        for _ in range(11):
            self.assertGreaterEqual(reserve, r['draw'])
            reserve -= r['draw'] - r['return']
        self.assertEqual(reserve, 180)
        self.assertLess(reserve, r['draw'])
        self.assertEqual(r['steamMb'] * 11, 11000)
