"""Check the elevator against the independent spiral stair plan."""
import json
import unittest
from collections import Counter
from pathlib import Path
import xml.etree.ElementTree as ET

GALLERY = Path(__file__).parent / 'east-machine-gallery'


class TowerLift(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((GALLERY / 'lift-b.json').read_text())
        self.stair = json.loads((GALLERY / 'spiral.json').read_text())
        self.column = {h: block for x, h, z, block in self.plan['blocks']}
        self.floors = [h for h, block in self.column.items() if block == 'E']

    def test_column(self):
        self.assertEqual(self.plan['anchor'], self.stair['anchor'])
        self.assertEqual(self.plan['axes'], self.stair['axes'])
        self.assertEqual([row[:3] for row in self.plan['blocks']],
                         [[80, h, 9] for h in range(-123, 2)])
        self.assertEqual(Counter(self.column.values()), {'E': 8, 'L': 7, 'G': 17, '-': 93})
        self.assertEqual([row['at'] for row in self.plan['landings']],
                         [[80, h, 9] for h in self.floors])
        self.assertEqual((self.floors[0], self.floors[-1]), (-123, 0))
        self.assertEqual(self.column[1], '-')

    def test_trips(self):
        for start, end in zip(self.floors, self.floors[1:]):
            with self.subTest(start=start):
                self.assertIn(end - start, (17, 18))
                shaft = [self.column[h] for h in range(start + 1, end)]
                self.assertEqual(shaft[:2], ['-', '-'])
                self.assertEqual(shaft.count('L'), 1)
                self.assertLessEqual(len(shaft) - shaft.count('-'), 4)

    def test_stair_edges(self):
        edges = {h for x, h, z, *_ in self.stair['blocks'] if (x, z) == (80, 10)}
        self.assertTrue(edges)
        for h in edges.difference(self.floors):
            self.assertEqual([self.column[h + offset] for offset in (1, 2)], ['G', 'G'], h)

    def test_directory(self):
        labels = set(ET.parse(GALLERY / 'lift-b.svg').getroot().itertext())
        for landing in self.plan['landings']:
            self.assertIn(landing['name'], labels)
            self.assertIn(str(landing['at'][1]), labels)

    def test_overlay(self):
        from test_tower_windows import structure
        template = structure(GALLERY / 'lift-b.nbt')
        self.assertEqual(template['size'], [1, 125, 1])
        self.assertEqual(template['entities'], [])
        self.assertEqual(len(template['blocks']), len(self.column))
        self.assertEqual(self.plan['bounds'], [[80, -123, 9], [80, 1, 9]])
        for index, row in enumerate(template['blocks']):
            self.assertEqual(row['pos'], [0, index, 0])
            code = self.column[index - 123]
            target = {'Name': self.plan['palette'][code].split('@')[0],
                      'Properties': self.plan['properties'][code]}
            self.assertEqual(template['palette'][row['state']], target)
        original = json.loads((GALLERY / 'hatch.json').read_text())
        replaced = {h for x, h, z, *_ in original['blocks'] if (x, z) == (80, 9)}
        self.assertTrue(set(range(-34, 2)).issubset(replaced))
        self.assertIn('both directions', self.plan['status'])

    def test_return_directions(self):
        from test_tower_windows import structure
        plan = json.loads((GALLERY / 'lift-return.json').read_text())
        self.assertEqual(plan['anchor'], self.plan['anchor'])
        self.assertEqual(plan['bounds'], [[79, -121, 10], [79, -121, 10]])
        self.assertEqual(plan['inventory'], {'minecraft:sign@0': 1})
        data = structure(GALLERY / 'lift-return.nbt')
        block, = data['blocks']
        self.assertEqual(block['pos'], [0, 0, 0])
        self.assertEqual(data['palette'][block['state']],
                         dict(Name='minecraft:wall_sign', Properties=dict(facing='south')))
        text = [json.loads(block['nbt']['Text' + str(line)])['text'] for line in range(1, 5)]
        self.assertEqual(plan['labels'], [[79, -121, 10, text]])
        self.assertEqual(text, ['LIFT B  UP', 'STAND ON WHITE', 'JUMP 7 TIMES', 'DECK +1'])

    def test_interiors(self):
        plan = json.loads((GALLERY / 'lift-interior.json').read_text())
        self.assertEqual(self.plan['anchor'], plan['anchor'])
        self.assertEqual(self.plan['axes'], plan['axes'])
        from test_tower_windows import structure
        tpl = structure(GALLERY / 'lift-interior.nbt')
        self.assertEqual(tpl['size'], [3, 88, 3])
        self.assertEqual(tpl['entities'], [])
        self.assertEqual(len(tpl['blocks']), 22)
        self.assertEqual(len(plan['blocks']), 22)
        cells = {(x, y, z): k for x, y, z, k, _ in plan['blocks']}
        self.assertEqual(len(cells), 22)
        self.assertEqual(Counter(cells.values()), {'B': 11, 'S': 6, 'G': 5})
        self.assertTrue(all(abs(x - 80) + abs(z - 9) == 1 for x, _, z in cells))
        self.assertEqual(cells[81, -35, 9], 'B')
        for y in (-105, -69):
            self.assertNotIn((81, y + 1, 9), cells)
            self.assertEqual(cells[80, y + 1, 8], 'G')
            self.assertEqual(cells[80, y + 2, 8], 'B')
            for x, z in ((81, 9), (79, 9), (80, 10)):
                self.assertEqual(cells[x, y + 2, z], 'S')
        for x, y, z, *_ in self.stair['blocks']:
            self.assertFalse(any((x, y + n, z) in cells for n in (0, 1, 2)))
        for entry in tpl['blocks']:
            pos = tuple(a + b for a, b in zip(plan['bounds'][0], entry['pos']))
            code = cells.pop(pos)
            self.assertEqual(tpl['palette'][entry['state']],
                             dict(Name='chisel:tyrian', Properties=plan['properties'][code]))
        self.assertFalse(cells)
