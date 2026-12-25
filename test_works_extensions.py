"""Check the service walks in hub coordinates and their Java templates."""
import json
import unittest
from pathlib import Path
from test_tower_windows import structure

ROOT = Path(__file__).resolve().parent


class Extensions(unittest.TestCase):
    def floor(self, name, count, changes):
        path = ROOT / name
        plan = json.loads((path / 'plan.json').read_text())
        nbt = structure(path / 'structure.nbt')
        self.assertEqual(nbt['entities'], [])
        lo, hi = plan['bounds']
        self.assertEqual(nbt['size'], [b - a + 1 for a, b in zip(lo, hi)])
        grid = {(x, y, z): key for x, y, z, key, phase in plan['blocks']}
        self.assertEqual(len(grid), count)
        self.assertEqual(len(grid), len(plan['blocks']))
        self.assertEqual(len(nbt['blocks']), len(grid))
        todo = grid.copy()
        for block in nbt['blocks']:
            pos = tuple(x + d for x, d in zip(lo, block['pos']))
            tile = plan['palette'][todo.pop(pos)]
            self.assertEqual(nbt['palette'][block['state']],
                             {'Name': tile['id'], 'Properties': tile['properties']})
            self.assertEqual(pos[1], 0)
        self.assertFalse(todo)
        old = {(x, y, z): k for x, y, z, k, note in plan['changes']}
        self.assertEqual(len(old), changes)
        self.assertEqual(changes, len(plan['changes']))
        for p, k in old.items():
            self.assertNotEqual(k, grid[p])
            for code in (k, grid[p]):
                self.assertEqual(plan['palette'][code]['id'], 'chisel:cobblestone')
        return {(x, z): k for (x, y, z), k in grid.items()}

    def test_west_turn(self):
        g = self.floor('west-works-turn', 48, 11)
        self.assertEqual({p for p, k in g.items() if k == 'L'},
                         {(-21, 22), (-17, 22), (-13, 22)})
        for z in (22, 23, 24):
            self.assertEqual(g[-9, z], 'A')
        self.assertEqual(''.join(g[x, 26] for x in range(-22, -19)), 'ASA')
        self.assertEqual(''.join(g[-21, z] for z in range(23, 28)), 'SSSSS')

    def test_harvest_causeway(self):
        g = self.floor('harvest-causeway', 90, 46)
        self.assertEqual({p for p, k in g.items() if k == 'L'},
                         {(x, 44) for x in range(-39, -14, 4)})
        self.assertEqual({(x, z) for x in range(-42, -11)
                          for z in (43, 44, 45)} - g.keys(),
                         {(-27, 43), (-14, 45), (-13, 45)})
        for x in (-40, -38, -33, -29, -12):
            self.assertEqual([g[x, z] for z in (43, 44, 45)], ['A'] * 3)
        self.assertEqual([g[-39, z] for z in (43, 44, 45)], ['P', 'L', 'P'])
        self.assertEqual([g[-15, z] for z in (43, 44, 45)], ['R', 'L', 'R'])
        for x in range(-26, -17):
            self.assertEqual(g[x, 43], g[x, 45])
