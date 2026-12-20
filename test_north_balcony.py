"""The roof walk turns at the stair and preserves both canopy columns."""
import json
import unittest
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

landing = Path(__file__).parent / 'north-stair'


class NorthBalcony(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((landing / 'balcony.json').read_text())
        self.stair = json.loads((landing / 'plan.json').read_text())
        self.blocks = {(x, y, z): c for x, y, z, c, _ in self.plan['blocks']}

    def test_rail(self):
        self.assertEqual(len(self.blocks), 40)
        self.assertEqual(Counter(self.blocks.values()), dict(G=24, S=10, L=6))
        ring = {(x, 6, -9) for x in range(-2, 7)}
        ring.update((-2, 6, z) for z in range(-8, 1))
        ring.update((6, 6, z) for z in range(-8, -1))
        ring.update((2, 6, z) for z in range(-5, 1))
        ring.update((x, 6, 0) for x in (-1, 0, 1))
        self.assertEqual(ring, {q for q in self.blocks if q[1] == 6})
        self.assertEqual(''.join(self.blocks[x, 6, -9] for x in range(-2, 7)), 'SGGGSGGGS')
        ElementTree.parse(landing / 'balcony.svg')

    def test_lamps(self):
        self.assertEqual(self.stair['anchor'], self.plan['anchor'])
        original = {tuple(row[:3]) for row in self.stair['blocks']}
        self.assertFalse(original & self.blocks.keys())
        keep = set(map(tuple, self.plan['existing']))
        self.assertEqual(keep, {(-2, 7, -5), (2, 7, -5), (2, 7, -3), (6, 7, -3)})
        self.assertFalse(keep & self.blocks.keys())
        tops = {q for q, c in self.blocks.items() if c == 'L'} | keep
        self.assertEqual(tops, {(x, y + 1, z) for (x, y, z), c in self.blocks.items() if c == 'S'})

    def test_walk(self):
        path = {(x, y, z): light for x, y, z, light in self.plan['walk']}
        self.assertEqual(len(path), 44)
        self.assertGreaterEqual(min(path.values()), 8)
        for z in (-8, -7, -6):
            for x in range(-1, 6):
                self.assertIn((x, 6, z), path)
        for z in range(-5, 1):
            for x in (3, 4, 5):
                self.assertIn((x, 6, z), path)
        for x, y, z in path:
            for h in (y, y + 1):
                self.assertNotIn((x, h, z), self.blocks)

    def test_edge(self):
        edge = json.loads((landing / 'edge.json').read_text())
        deck = json.loads((landing / 'landing.json').read_text())
        self.assertEqual(self.plan['anchor'], edge['anchor'])
        cells = {(x,y,z): c for x,y,z,c,_ in edge['blocks']}
        self.assertEqual(Counter(cells.values()), dict(S=8, E=3, L=4))
        self.assertEqual(len(cells), len(edge['blocks']))
        self.assertEqual(''.join(cells[x,5,-9] for x in range(-2,7)), 'ESLSESLSE')
        for x in (-2,6):
            self.assertEqual(''.join(cells[x,5,z] for z in range(-8,-5)), 'SLS')
        for (x,y,z), c in cells.items():
            self.assertEqual(self.blocks[x,y+1,z], 'S' if c == 'E' else 'G')
        for part in (self.stair, deck, self.plan):
            self.assertTrue(set(cells).isdisjoint(tuple(q[:3]) for q in part['blocks']))
        ElementTree.parse(landing / "edge.svg")

    def test_lining(self):
        plan = json.loads((landing / 'lining.json').read_text())
        self.assertEqual(plan['anchor'], self.plan['anchor'])
        self.assertEqual(plan['bounds'], [[-2,-1,-6], [2,4,0]])
        cells = {(x,y,z): c for x,y,z,c,_ in plan['blocks']}
        self.assertEqual(len(cells), len(plan['blocks']))
        self.assertEqual(Counter(cells.values()), dict(S=12, E=8, B=7, L=2))
        self.assertEqual(cells[-2,-1,0], 'B')
        center = [''.join(cells[x,-2-z,z] for x in range(-1,2)) for z in range(-6,0)]
        self.assertEqual(center, ['SES','SBS','SLS','SBS','SES','SLS'])
        for x in (-2,2):
            self.assertEqual(''.join(cells[x,-1-z,z] for z in range(-5,0)), 'BEEEB')
        treads = {(x,y,z) for x,y,z,c,section in self.stair['blocks'] if section=='stair'}
        self.assertEqual(len(treads), 18)
        self.assertTrue(all((x,y-1,z-1) in cells for x,y,z in treads))
        self.assertTrue(cells.keys().isdisjoint((x,y-1,z) for x,y,z in treads))
        self.assertEqual(treads, {(x,y-1,z) for x,y,z,light in plan['walk'] if light >= 8})
        for file in ('landing', 'balcony', 'edge', 'plan'):
            part = json.loads((landing / (file+'.json')).read_text())
            self.assertTrue(cells.keys().isdisjoint(tuple(q[:3]) for q in part['blocks']))
        ElementTree.parse(landing / 'lining.svg')

    def test_approach(self):
        p = json.loads((landing / 'approach.json').read_text())
        self.assertEqual(p['anchor'], self.stair['anchor'])
        cells = {(x, y, z): c for x, y, z, c, _ in p['blocks']}
        self.assertEqual(len(cells), 34)
        self.assertEqual(Counter(cells.values()), dict(B=13, S=14, E=4, L=3))
        self.assertEqual({q for q, c in cells.items() if c == 'L'},
                         {(x, -1, 2) for x in (0, 4, 8)})
        self.assertEqual({tuple(b[:3]) for b in p['previous']}, cells.keys())
        self.assertTrue(all(b[3].startswith('chisel:cobblestone@') for b in p['previous']))
        self.assertEqual({(x, y-1, z) for x, y, z, light in p['walk'] if light >= 8}, cells.keys())
        for x, y, z in cells:
            self.assertEqual(y, -1)
            self.assertTrue(z != 1 or x < 5)
            self.assertTrue(z != 4 or x <= 1)
        ElementTree.parse(landing / 'approach.svg')
        installed = {tuple(q) for q in p['installed']}
        self.assertTrue(installed <= cells.keys())
        self.assertEqual(len(installed), {'Built': 34, 'In progress': 20}[p['status']])
        self.assertTrue({q for q, c in cells.items() if c == 'L'} <= installed)

    def test_side_window(self):
        p = json.loads((landing / 'window.json').read_text())
        self.assertEqual((p['status'], p['revision']), ('Built', 2))
        path = json.loads((landing / 'approach.json').read_text())
        self.assertEqual({(x, z) for x, z, light in p['walk']},
                         {(x, z) for x, y, z, *_ in path['blocks'] if x <= 8 and z <= 4})
        self.assertTrue(all(8 <= light <= 15 for x, z, light in p['walk']))
        self.assertEqual(p['anchor'], self.stair['anchor'])
        cells = {(x, y, z): c for x, y, z, c, _ in p['blocks']}
        self.assertEqual(set(cells), {(x, y, 0) for x in (-2, 2, 3, 4, 5) for y in range(5)})
        self.assertEqual(Counter(cells.values()), dict(B=5, L=2, S=10, G=8))
        self.assertEqual({q for q, c in cells.items() if c == 'G'},
                         {(x, y, 0) for x in (3, 4) for y in range(1, 5)})
        self.assertEqual({q for q, c in cells.items() if c == 'L'}, {(-2, 2, 0), (2, 2, 0)})
        self.assertTrue(cells.keys().isdisjoint(tuple(q[:3]) for q in self.stair['blocks']))

    def test_workshop_fascia(self):
        p = json.loads((landing / 'fascia.json').read_text())
        self.assertEqual(p['anchor'], self.stair['anchor'])
        self.assertEqual(p['bounds'], [[-4, -3, 0], [6, -2, 0]])
        cells = {(x, y, z): c for x, y, z, c, _ in p['blocks']}
        self.assertEqual(len(cells), 22)
        self.assertEqual(Counter(cells.values()), dict(S=11, E=9, L=2))
        self.assertEqual({q for q, c in cells.items() if c == 'S'}, {(x, -2, 0) for x in range(-4, 7)})
        self.assertEqual({q for q, c in cells.items() if c == 'L'}, {(0, -3, 0), (4, -3, 0)})
        for wing in ('edge', 'approach'):
            body = json.loads((landing / (wing+'.json')).read_text())
            lamps = {x for x, y, z, c, _ in body['blocks'] if c == 'L'}
            self.assertTrue({0, 4} <= lamps)
        for name in ('plan', 'window', 'lining', 'approach'):
            part = json.loads((landing / (name+'.json')).read_text())
            self.assertTrue(cells.keys().isdisjoint(tuple(q[:3]) for q in part['blocks']))
        ElementTree.parse(landing / 'fascia.svg')
