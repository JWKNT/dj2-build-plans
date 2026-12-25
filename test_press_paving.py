import json
from pathlib import Path
import unittest

root = Path(__file__).parent

def read(project):
    data = json.loads((root / project / 'plan.json').read_text())
    blocks = {}
    for x, y, z, code, phase in data['blocks']:
        info = data['palette'][code]
        blocks[x, y, z] = info['id'], info['meta']
    return data, blocks

class Paving(unittest.TestCase):
    def setUp(self):
        self.plan, self.g = read('press-parquet')

    def test_stripe(self):
        self.assertEqual(len(self.g), 163)
        self.assertEqual(len(self.plan['blocks']), len(self.g))
        for z in range(1, 11):
            self.assertEqual(self.g[-9,-1,z], ('chisel:tyrian',11))
            self.assertEqual(self.g[-13,-1,z], ('chisel:tyrian',13))

    def test_relay_bowl_and_cable(self):
        walk, other = read('crusher-walk')
        self.assertEqual(len(other), 54)
        for pos in [(-4,-1,10), (-4,4,10), (-1,-1,7), (3,-1,10), (1,-1,10)]:
            self.assertNotIn(pos, self.g)
            self.assertNotIn(pos, other)
        for name, count in [('crusher-walk',40), ('press-canopy',12),
                            ('press-floor-lights',4), ('mill-stair',1)]:
            plan, cells = read(name)
            self.assertEqual(self.plan['anchor'], plan['anchor'])
            common = cells.keys() & self.g.keys()
            self.assertEqual(len(common), count)
            for pos in common:
                self.assertEqual(cells[pos], self.g[pos], (name, pos))

    def test_manifest(self):
        index = json.loads((root / 'index.json').read_text())
        for name, rev in [('press-parquet',2), ('crusher-walk',5)]:
            entry, = [v for v in index['projects'] if v['id']==name]
            plan, cells = read(name)
            progress = json.loads((root / name / 'progress.json').read_text())
            for doc in (entry, plan, progress):
                self.assertEqual(doc['revision'],rev)
            self.assertEqual(entry['blocks'],len(cells))
            self.assertEqual(set(progress['completed_phases']),set(plan['phases']))
