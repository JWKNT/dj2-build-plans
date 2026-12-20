import json
import unittest
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

wall = Path(__file__).parent / 'tool-wall'


class ToolWall(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((wall / 'plan.json').read_text())
        self.tools = json.loads((wall / 'tools.json').read_text())
        self.assertEqual(self.plan['revision'], self.tools['revision'])
        self.assertEqual(self.plan['anchor'], self.tools['anchor'])

    def test_bench_order(self):
        rows = self.tools['benches']
        self.assertEqual([e['at'] for e in rows], [[x, 0, 0] for x in range(-2, 4)])
        self.assertEqual([e['name'] for e in rows], [
            'Anvil', 'Crafting Station', 'Stencil Table', 'Part Builder', 'Pattern Chest', 'Part Chest'])
        self.assertEqual(self.tools['tabs'], 5)
        self.assertEqual(len(self.tools['walk']), 16)
        self.assertGreaterEqual(min(row[2] for row in self.tools['walk']), 8)

    def test_inlays(self):
        blocks = {(x, y, z): c for x, y, z, c, phase in self.plan['blocks']}
        self.assertEqual(len(blocks), 12)
        self.assertEqual(len(self.tools['panels']), 4)
        for x, panel in enumerate(self.tools['panels'], -1):
            self.assertEqual(panel['at'], [x, 1, -1])
            self.assertEqual(blocks[x, 1, -1], panel['base'])
            self.assertEqual(len(panel['rows']), 16)
            self.assertTrue(all(len(row) == 16 for row in panel['rows']))
            counts = Counter(''.join(panel['rows']))
            self.assertEqual(counts[panel['base']], 192)
            self.assertEqual(set(counts), {'E', 'L'})
        for x in [-1, 1]:
            self.assertEqual({blocks[i, 1, -1] for i in [x, x+1]}, {'E', 'L'})
        ElementTree.parse(wall / 'tools.svg')

    def test_recessed_timber(self):
        storage = self.tools['timber']
        cabinets = storage['drawers']
        self.assertEqual(self.plan['revision'], 3)
        self.assertEqual([c['at'] for c in cabinets], [[0, 0, -1], [1, 0, -1]])
        self.assertEqual([c['storage_upgrades'] for c in cabinets], [2, 0])
        self.assertEqual(storage['locks'], ['empty', 'populated'])
        self.assertEqual([c['at'] for c in cabinets], [r[:3] for r in self.plan['blocks'] if r[3] == 'D'])
        self.assertTrue(all(c['facing'] == 'north' and len(c['items']) == 4 for c in cabinets))
        self.assertEqual(len({k for c in cabinets for k in c['items']}), 8)
        self.assertEqual(self.plan['palette']['D']['id'], 'storagedrawers:customdrawers')
        self.assertEqual(self.plan['palette']['D']['properties'], {'facing': 'north', 'block': 'full4'})
        clear = {(x, z) for x, z, light in self.tools['crossing'] if light >= 8}
        self.assertEqual(clear, {(x, z) for x in range(5, 9) for z in range(-8, 2)})

    def test_terminal_walk(self):
        plan = json.loads((wall.parent / 'hub-approach/workshop.json').read_text())
        path = plan['terminal_walk']['positions']
        self.assertEqual(len(path), 28)
        self.assertEqual(path[0][:2], [4, 21])
        self.assertEqual(path[-1][:2], [5, 3])
        self.assertTrue(all(level >= 8 for x, z, level in path))
        self.assertFalse({(4, 3), (5, 4), (6, 11), (7, 11)} & {(x, z) for x, z, _ in path})
        for (x, z, _), (e, s, _) in zip(path, path[1:]):
            self.assertEqual(abs(x - e) + abs(z - s), 1)
