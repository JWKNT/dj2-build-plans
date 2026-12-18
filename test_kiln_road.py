import json
import unittest
from pathlib import Path

root = Path(__file__).parent


class KilnRoad(unittest.TestCase):
    def setUp(self):
        self.p = json.loads((root/'kiln-road'/'plan.json').read_text())
        self.grid = {tuple(v[:3]):v[3] for v in self.p['blocks']}

    def test_join(self):
        self.assertEqual(len(self.grid),56)
        self.assertEqual({self.p['palette'][c]['meta'] for c in self.grid.values()}, {5,6,8})
        crossing = json.loads((root/'forge-crossing'/'plan.json').read_text())
        self.assertEqual(crossing['anchor'], self.p['anchor'])
        self.assertTrue(set(self.grid).isdisjoint(tuple(q[:3]) for q in crossing['blocks']))
        self.assertEqual([''.join(self.grid[x,-3,z] for x in range(-11,-8)) for z in range(-17,-10)],
                         ['RSR','ASS','ASA','ASA','ASR','ASR','ASR'])
        self.assertEqual([''.join(self.grid[x,-3,z] for x in range(-2,1)) for z in range(-16,-13)],
                         ['ARA','SSS','ARA'])

    def test_dispatch(self):
        past = {tuple(q[:3]):q[3] for q in self.p['changes']}
        self.assertEqual({q for q,c in past.items() if c=='P'}, {(-3,-2,-16),(-3,-1,-16)})
        self.assertEqual({q for q,c in past.items() if c=='T'}, set(self.grid)-
                         {(x,-3,z) for x in range(-11,-8) for z in range(-14,-10)})
        self.assertEqual(self.p['palette']['P']['id'], 'chisel:tyrian')
        self.assertEqual(self.p['palette']['P']['meta'],0)
        path = json.loads((root/'kiln-road'/'path.json').read_text())
        self.assertEqual(self.p['anchor'], path['anchor'])
        light = {tuple(q[:3]):q[3] for q in path['route']}
        self.assertEqual(len(light),63)
        self.assertTrue({(x,-2,z) for x in range(-11,3) for z in (-16,-15)} <= set(light))
        self.assertTrue({(x,-2,z) for x in (1,2) for z in range(-14,-7)} <= set(light))
        self.assertTrue(all(8<=v<=15 for v in light.values()))
        self.assertTrue(all((x,y+1,z) in light for x,y,z in self.grid))
