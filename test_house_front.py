import json
from pathlib import Path
import unittest

class TestHouseFront(unittest.TestCase):
    def setUp(self):
        directory = Path(__file__).parent / 'house-front'
        self.plan = json.loads((directory / 'plan.json').read_text())
        self.back = json.loads((directory / 'backing.json').read_text())
        self.cells = {tuple(r[:3]): r[3] for r in self.plan['blocks']}

    def test_piers_and_original_windows(self):
        self.assertEqual(len(self.cells), 63)
        for x in (1,5,9,19):
            self.assertEqual(''.join(self.cells[x,y,-18] for y in range(4,8)), 'EFFE')
        windows = set(map(tuple,self.back['windows']))
        self.assertEqual(len(windows), 14)
        self.assertFalse(windows & self.cells.keys())

    def test_glass_always_has_a_solid_back(self):
        self.assertEqual(self.back['anchor'], self.plan['anchor'])
        self.assertEqual(len(self.back['backing']), 27)
        for x,y,z,material in self.back['backing']:
            c = self.cells[x,y,z-1]
            if c == 'G':
                self.assertIn(material, ['minecraft:bone_block@0','minecraft:bone_block@8',
                                         'minecraft:stained_hardened_clay@6'])
            else:
                self.assertIn(c, 'BV')
        for y,row in enumerate(['BGGGGGGGB','VGGGGGGGV','BBGGGGGBB'],5):
            self.assertEqual(''.join(self.cells[x,y,-18] for x in range(10,19)), row)

    def test_cornice(self):
        row = ''.join(self.cells[x,8,-19] for x in range(1,20))
        self.assertEqual(row, 'FBVBFBVBFBBBBVBBBBF')
        self.assertFalse(any(z == -19 and 4 <= y < 8 for x,y,z in self.cells))

    def test_ledge_light(self):
        self.assertEqual(self.cells[5,9,-19], 'R')
        self.assertEqual(self.plan['palette']['R']['properties'], {'facing':'up'})
        survey = json.loads((Path(__file__).parent / 'house-front/lighting.json').read_text())
        self.assertEqual(survey['anchor'], self.plan['anchor'])
        lights = {tuple(v[:3]): v[3] for v in survey['samples']}
        self.assertEqual(set(lights), {(x,y,-19) for x in range(1,20) for y in (4,9)})
        self.assertEqual(lights[5,9,-19], 14)
        self.assertGreaterEqual(min(lights.values()), 8)
