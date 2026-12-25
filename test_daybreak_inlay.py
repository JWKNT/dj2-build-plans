"""Match the finished floor against the two original service structures."""
import json
import unittest
from pathlib import Path
from test_tower_windows import structure

ROOT = Path(__file__).parent / 'hub-service-walk' / 'thermal'


def plan(name):
    return json.loads((ROOT / (name + '.json')).read_text())


class DaybreakInlay(unittest.TestCase):
    def test_floor(self):
        old = {}
        for part in ('service', 'south-service'):
            base = plan(part)
            for x, y, z, code, *_ in base['blocks']:
                if y == -13:
                    old[x, y, z] = base['palette'][code][:2]
        data = plan('daybreak-floor')
        self.assertEqual(data['bounds'], [[8, -13, 6], [18, -13, 18]])
        self.assertEqual(data['counts'], {'N': 28, 'G': 92, 'S': 23})
        palette = data['palette']
        grid = {(x,y,z): k for x,y,z,k,_ in data['blocks']}
        self.assertEqual(len(grid), 143)
        self.assertEqual(len(data['blocks']), 143)
        self.assertEqual(old.keys(), grid.keys())
        changes = {tuple(p) for p in data['inlay']}
        self.assertEqual(len(changes), 22)
        for pos, code in grid.items():
            item = palette[code]
            if pos in changes:
                self.assertEqual(old[pos], ['chisel:tyrian', 13])
                self.assertEqual([item['id'], item['meta']], ['chisel:tyrian', 15])
            else:
                self.assertEqual(old[pos], [item['id'], item['meta']])
            x, _, z = pos
            self.assertEqual(data['rows'][z-6][x-8], code)
        for x,z in [(16,11),(16,12),(16,13),(17,13)]:
            self.assertEqual(grid[x,-13,z], 'S')
        self.assertGreaterEqual(data['light'][0], 8)
        template = structure(ROOT / 'daybreak-floor.nbt')
        self.assertEqual(template['entities'], [])
        self.assertEqual(template['size'], [11,1,13])
        for row in template['blocks']:
            x,y,z = row['pos']
            item = palette[grid.pop((x+8,y-13,z+6))]
            self.assertEqual(template['palette'][row['state']],
                             {'Name': item['id'], 'Properties': item['properties']})
        self.assertFalse(grid)
