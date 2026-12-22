import json
import unittest
from pathlib import Path

class TerraceWater(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        folder = Path(__file__).resolve().parent / 'hub-service-walk' / 'farming'
        cls.north = json.loads((folder / 'west-terraces.json').read_text())['service']['north']
        cls.water = cls.north['irrigation']

    def test_all_planting_spaces(self):
        plants = set(map(tuple, self.north['installed_caelic']))
        exclude = {(0,0), (-7,-7), (-1,0), (1,0), (0,-1), (0,1)}
        expect = {(x,-1,z) for x in range(-7,8) for z in range(-7,8)
                  if (x,z) not in exclude and (abs(x),abs(z)) != (4,4)}
        self.assertEqual(plants, expect)
        self.assertEqual(len(self.north['installed_caelic']), 215)
        self.assertEqual(sorted(self.north['current_aqueous']), [[-7,-1,-7],[-7,1,-7]])
        self.assertGreaterEqual(self.north['min_planted_light'], 9)

    def test_sprinkler_coverage(self):
        heads = {tuple(h['at']) for h in self.water['heads'] if h['water_mB'] > 0}
        self.assertEqual(heads, {(x,1,z) for x in (-4,4) for z in (-4,4)})
        for x,_,z in self.north['installed_caelic']:
            self.assertTrue(any(max(abs(x-a), abs(z-b)) <= 4 for a,_,b in heads))

    def test_each_head_has_a_continuous_water_path(self):
        ducts = set(map(tuple, self.water['ducts']))
        self.assertEqual(len(ducts),len(self.water['ducts']))
        reached = {(4,3,8)}
        self.assertLessEqual(reached,ducts)
        while True:
            nxt = {b for b in ducts-reached if any(sum(abs(x-y) for x,y in zip(a,b)) == 1 for a in reached)}
            if not nxt:
                break
            reached.update(nxt)
        self.assertEqual(ducts,reached)
        for x,_,z in (h['at'] for h in self.water['heads']):
            self.assertIn((x,2,z),reached)

    def test_sill(self):
        rows = self.north['north_frame']['rows_bottom_to_top']
        self.assertEqual([len(r) for r in rows], [17]*4)
        self.assertEqual(rows,[r[::-1] for r in rows])
        self.assertEqual(rows[0].count('G'),5)

    def test_tank_feed(self):
        ducts = set(map(tuple,self.water['ducts']))
        self.assertEqual(len(ducts),39)
        self.assertTrue({(0,h,-1) for h in range(4)} <= ducts)
        self.assertTrue({(0,3,z) for z in range(-4,0)} <= ducts)
        self.assertNotIn((0,0,1),ducts)
        self.assertEqual(self.water['station']['face'],'north')

    def test_window_schedule(self):
        wall = self.north['north_frame']
        self.assertEqual(wall['first'],[-8,-1,-9])
        sill,low,high,lintel = wall['rows_bottom_to_top']
        self.assertEqual(low,high)
        self.assertEqual(low.count('V'),12)
        for i in range(17):
            self.assertEqual(sill[i],'G' if i%4 == 0 else 'F')
            self.assertEqual(low[i],'G' if i%4 == 0 else 'V')
            self.assertEqual(lintel[i],'L' if i%4 == 2 else 'F')
