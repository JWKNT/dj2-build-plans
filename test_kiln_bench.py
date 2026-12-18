import json
import unittest
from pathlib import Path

root = Path(__file__).parent


class KilnBench(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((root/'kiln-bench'/'plan.json').read_text())
        self.access = json.loads((root/'kiln-bench'/'access.json').read_text())
        self.grid = {tuple(r[:3]):r[3] for r in self.plan['blocks']}

    def test_aisles(self):
        road = json.loads((root/'kiln-road'/'path.json').read_text())
        self.assertEqual(road['anchor'],self.plan['anchor'])
        self.assertEqual(road['anchor'],self.access['anchor'])
        self.assertEqual(len(self.grid),9)
        self.assertEqual(self.plan['palette']['D']['properties'],dict(block='full2',facing='east',variant='birch'))
        self.assertEqual({q for q,c in self.grid.items() if c=='D'}, {(0,-2,-11),(0,0,-10)})
        self.assertEqual({q for q,c in self.grid.items() if c=='A'}, {(-1,y,-11) for y in range(-2,3)})
        self.assertEqual({q for q,c in self.grid.items() if c=='B'}, {(0,2,-11),(0,2,-10)})
        for x,y,z,level in road['route']:
            self.assertTrue(all((x,y+i,z) not in self.grid for i in range(3)))
        self.assertTrue(all(r[-1]>=8 for r in self.access['walk_light']))

    def test_hand_access(self):
        tools={tuple(r[:3]):r[3] for r in self.access['tools']}
        self.assertEqual(set(tools),{(0,-1,-11),(0,-2,-10)})
        self.assertEqual(tools[0,-1,-11],'atum:quern[facing=west]')
        self.assertIn('facing=east',tools[0,-2,-10])
        self.assertTrue(all((x,y+1,z) not in self.grid for x,y,z in tools))
        expected = {(0,-1,-11,'top','up'), (0,-2,-10,'top','up'), (0,-2,-10,'front','east')}
        expected |= {(*q,slot,'east') for q,c in self.grid.items() if c=='D' for slot in ('lower','upper')}
        views=self.access['observations']
        self.assertEqual({tuple(v['stance']) for v in views}, {(2,-2,-11),(2,-2,-10)})
        for view in views:
            self.assertEqual({tuple(hit[:5]) for hit in view['hits']},expected)
            self.assertTrue(all(0<hit[-1]<4.4 for hit in view['hits']))
