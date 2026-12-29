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
        self.assertEqual({q:n for q,n in links.items() if n>1}, {(5,1,5):2})
        self.assertEqual([k for k,r in routes.items() if [5,1,5] in r['via']], ['item','energy'])

    def test_run(self):
        def connects(*path):
            for p,q in zip(path,path[1:]):
                self.assertEqual(sum(abs(a-b) for a,b in zip(p,q)), 1, (p,q))
        steam = routes['steam']
        self.assertEqual(service[tuple(steam['tank'])], 'T')
        connects(steam['tank'], *steam['via'], chamber)
        connects(chamber, *routes['gas']['via'], chamber)
        connects(chamber, *routes['item']['via'], interface, chamber)
        energy = routes['energy']
        panel = next(p for p in plant['isotopes']['parts'] if p['item'] == 'solarflux:solar_panel_5@0')
        self.assertEqual(energy['source'], panel['at'])
        connects(energy['source'], *energy['via'], chamber)
        self.assertEqual(steam['tank'], [8,2,6])
        self.assertNotIn((6,0,6), built)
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

    def test_first_delivery(self):
        trial, r = layout['trial'], layout['recipe']
        self.assertEqual(trial['pending'][r['output']], 1)
        self.assertEqual(trial['pending'][r['input']], 1)
        self.assertNotIn(r['input'], trial['storage'])
        self.assertEqual(trial['chamberSteamBefore'], trial['chamberSteamAfter'])
        self.assertEqual(trial['lowerSteamBefore'] - trial['lowerSteamAfter'], r['steamMb'])
        self.assertGreaterEqual(trial['initialFuel'], r['draw'])
        self.assertEqual(trial['outputGasAfter'], 0)

    def test_core_delivery(self):
        job = layout['coreTrial']
        self.assertEqual(job['pending']['enderutilities:enderpart@11'], 1)
        self.assertEqual(job['pending']['contenttweaker:industrial_leather@0'], 5)
        self.assertEqual(job['pending'][layout['recipe']['output']], 3)
        self.assertEqual(job['storage'][layout['recipe']['output']], 1)
        self.assertEqual(job['storage']['thermalfoundation:material@134'], 4)
        self.assertEqual(job['pending']['thermalfoundation:material@134'], 3)
