import json
import unittest
from pathlib import Path

folder = Path(__file__).parent / 'sky-display'


class SkyDisplay(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((folder / 'plan.json').read_text())
        self.ref = json.loads((folder / 'display.json').read_text())
        self.g = {tuple(b[:3]): b[3] for b in self.plan['blocks']}
        self.awards = {tuple(r[:3]): r[3] for r in self.ref['awards']}

    def test_seats(self):
        self.assertEqual(len(self.g), 15)
        self.assertEqual(len(set(self.awards.values())), 7)
        self.assertEqual(set(self.awards), {(x, x-8, z) for x in (2,3) for z in (2,3,4)} | {(4,-4,3)})
        self.assertTrue(set(self.g).isdisjoint(self.awards))
        for (x,y,z) in self.awards:
            if x > 2:
                self.assertEqual(self.g[x,y-1,z], 'S')
        self.assertEqual(self.plan['palette']['S']['properties'], {'type':'soapstone'})
        self.assertTrue(all('trophy' not in p['id'] for p in self.plan['palette'].values()))

    def test_frame(self):
        soffit = json.loads((folder.parent / 'dining-soffit' / 'plan.json').read_text())
        self.assertEqual(soffit['anchor'], self.plan['anchor'])
        self.assertEqual(self.ref['anchor'], self.plan['anchor'])
        self.assertTrue(set(self.g).isdisjoint(tuple(q[:3]) for q in soffit['blocks']))
        self.assertEqual(self.awards[4,-4,3], 'Explorer of the Skies Trophy')
        self.assertEqual({tuple(r[:3]):r[3] for r in self.plan['changes']}, {(4,-4,3):'S',(4,-3,3):'L'})
        self.assertNotIn((4,-3,3),self.g)
        self.assertEqual({q:c for q,c in self.g.items() if c!='S'},
                         {(4,-3,2):'L',(4,-3,4):'L',(5,-3,3):'B',(5,-2,3):'M'})

    def test_aisle(self):
        occupied = set(self.g) | set(self.awards)
        walk = self.ref['walk_with_block_light']
        self.assertEqual(len(set(tuple(r[:3]) for r in walk)), 14)
        self.assertIn(self.ref['previous_orb'], [r[:3] for r in walk])
        for x,y,z,light in walk:
            self.assertTrue(8 <= light <= 15)
            self.assertTrue(all((x,y+i,z) not in occupied for i in range(3)))
