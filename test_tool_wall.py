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
