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
        self.assertEqual(Counter(self.grid.values()), dict(A=4, B=4, G=9, E=4, W=3))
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

    def test_circuit(self):
        points = {(x,z) for (x,y,z),c in self.grid.items() if y == 5 and c in 'WG' and x != -8}
        seen = set()
        queue = [(-5,-14)]
        while queue:
            x,z = queue.pop()
            if (x,z) not in points or (x,z) in seen:
                continue
            seen.add((x,z))
            queue.extend([(x-1,z),(x+1,z),(x,z-1),(x,z+1)])
        self.assertEqual(seen, points)
        self.assertEqual(len(points), 11)
        for q in [(-5,5,-14), (-3,5,-10), (-8,5,-15)]:
            self.assertEqual(self.grid[q], 'W')

    def test_lighting(self):
        survey = json.loads((room / 'light.json').read_text())
        self.assertEqual(survey['anchor'], self.plan['anchor'])
        self.assertEqual(survey['revision'], self.plan['revision'])
        levels = {(x,y,z): light for x,y,z,light in survey['cells']}
        self.assertEqual(len(levels),len(survey['cells']))
        self.assertTrue(all(8 <= level <= 15 for level in levels.values()))
        for q in [(-10,0,-15), (-9,0,-13), (-4,0,-9)]:
            self.assertIn(q, levels)
