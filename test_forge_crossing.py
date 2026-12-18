import json
import unittest
from pathlib import Path


def read(name):
    return json.loads((Path(__file__).parent / name / 'plan.json').read_text())


class ForgeCrossing(unittest.TestCase):
    def setUp(self):
        self.plan = read('forge-crossing')
        self.grid = {tuple(b[:3]): b[3] for b in self.plan['blocks']}

    def test_join(self):
        self.assertEqual(len(self.grid), 34)
        for key in ('forge-runner', 'forge-ceiling'):
            near = read(key)
            self.assertEqual(near['anchor'], self.plan['anchor'])
            self.assertTrue(set(self.grid).isdisjoint(tuple(b[:3]) for b in near['blocks']))
        before = {tuple(r[:3]):r[3] for r in self.plan['changes']}
        floor = {p for p in self.grid if p[1] == -3}
        self.assertEqual(before, dict.fromkeys(floor,'T'))
        self.assertEqual(len(before),21)
        self.assertEqual(self.plan['palette']['T']['meta'], 7)
        self.assertEqual(''.join(self.grid[0,-3,z]for z in (-7,-6,-5)), 'ASA')
        self.assertNotIn((7,-3,-6), self.grid)
        star = [''.join(self.grid.get((x,-3,z),'.')for x in range(4,9))for z in range(-7,-2)]
        self.assertEqual(star, ['SAS..','.RA..','AASAA','.RAR.','SASAS'])

    def test_ribs(self):
        band = [''.join(self.grid.get((x,2,z),'.')for x in range(4,7))for z in range(-7,-1)]
        self.assertEqual(band,['VV.','WW.','VV.','BB.','FF.','BBB'])
        self.assertEqual(self.plan['palette']['W']['id'], 'divinerpg:workshop_lamp')
        for k,v in {'B':11,'F':14,'V':15}.items():
            self.assertEqual(self.plan['palette'][k]['meta'],v)

    def test_crossing_clearance(self):
        path = Path(__file__).parent / 'forge-crossing' / 'walk.json'
        points = json.loads(path.read_text())
        self.assertEqual(points['anchor'],self.plan['anchor'])
        expected = {(x,-2,z) for x in range(10) for z in range(-7,-2)} - {(0,-2,-4),(0,-2,-3)}
        self.assertEqual(len(points['survey']),48)
        self.assertEqual({tuple(v[:3]) for v in points['survey']}, expected)
        self.assertTrue(all(8 <= v[3] <= 15 for v in points['survey']))
        self.assertTrue(all((x,y-1,z) not in self.grid or self.grid[x,y-1,z] in 'ARS'
                            for x,y,z in expected))
