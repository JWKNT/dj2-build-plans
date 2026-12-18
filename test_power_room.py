"""Check the pendant spacing and clear equipment volume beside the crossing."""
from collections import Counter
from pathlib import Path
import json
import unittest
from xml.etree import ElementTree

root = Path(__file__).parent
room = root / 'power-room'


class PowerRoom(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((room / 'plan.json').read_text())
        self.grid = {(x,y,z): c for x,y,z,c,_ in self.plan['blocks']}

    def test_mounts(self):
        self.assertEqual(len(self.grid), len(self.plan['blocks']))
        self.assertEqual(Counter(self.grid.values()), dict(A=4, B=4, G=7, E=8))
        for x in (-7, -1):
            for z in (-13, -11):
                self.assertEqual(self.grid[x,3,z], 'A')
                self.assertEqual(self.grid[x,4,z], 'B')
        for h in (3,4,5):
            ElementTree.parse(room / f'layer-{h}.svg')
        self.assertTrue((room / 'structure.nbt').is_file())

    def test_space(self):
        crossing = json.loads((root / 'arc-crossing' / 'plan.json').read_text())
        protected = json.loads((room / 'reserve.json').read_text())
        for key in ('anchor', 'axes'):
            self.assertEqual(self.plan[key], crossing[key])
            self.assertEqual(self.plan[key], protected[key])
        pad = {(x,y,z) for x in range(-6,-1) for y in range(5) for z in range(-14,-9)}
        self.assertCountEqual(pad, [tuple(q[:3]) for q in protected['cells']])
        self.assertFalse(pad & self.grid.keys())
        self.assertFalse((pad | self.grid.keys()) & {tuple(q[:3]) for q in crossing['blocks']})
