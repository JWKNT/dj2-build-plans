import json
from pathlib import Path
import unittest
from test_tower_windows import structure

D = Path(__file__).resolve().parent / 'east-machine-gallery'


class LiftBSlope(unittest.TestCase):
    def test_stair_and_signs(self):
        p = json.loads((D / 'lift-b-slope.json').read_text())
        grid = {tuple(r[:3]): r[3] for r in p['blocks']}
        self.assertEqual(len(grid), 9)
        self.assertEqual(grid[78, -34, 9], 'T')
        self.assertEqual(p['properties']['T']['facing'], 'west')
        self.assertEqual(p['properties']['T']['half'], 'bottom')
        self.assertEqual([grid[x, -34, z] for x, z in [(74, 9), (79, 8)]], ['L', 'L'])
        for x in (79, 80):
            for y in (-34, -33):
                self.assertNotIn((x, y, 9), grid)
        labels = {tuple(r[:3]): r[3] for r in p['labels']}
        self.assertIn('JUMP 2: ROAD', labels[78, -33, 11])
        self.assertIn('SNEAK 5: FARM', labels[78, -33, 11])
        self.assertIn('PAVILION -->', labels[80, -33, 11])
        nbt = structure(D / 'lift-b-slope.nbt')
        self.assertEqual(nbt['size'], [7, 3, 4])
        self.assertFalse(nbt['entities'])
        for block in nbt['blocks']:
            q = tuple(a + b for a, b in zip(block['pos'], p['bounds'][0]))
            c = grid.pop(q)
            self.assertEqual(nbt['palette'][block['state']], dict(
                Name=p['palette'][c].split('@')[0], Properties=p['properties'][c]))
            if c in 'NP':
                self.assertEqual([json.loads(block['nbt']['Text' + str(i)])['text']
                                  for i in range(1, 5)], labels.pop(q))
        self.assertFalse(grid or labels)
