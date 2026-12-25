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

class WorkshopTreads(unittest.TestCase):
    def test_stair_edges(self):
        import xml.etree.ElementTree as xml
        guide = root / 'press-parquet'
        plan, paving = read('press-parquet')
        stairs = json.loads((guide / 'treads.json').read_text())
        self.assertEqual(stairs['anchor'], plan['anchor'])
        self.assertEqual(stairs['axes'], plan['axes'])
        positions = {tuple(b[:3]): b[3] for b in stairs['blocks']}
        self.assertEqual(len(positions), 42)
        self.assertEqual(len(stairs['blocks']), 42)
        self.assertTrue(positions.keys().isdisjoint(paving))
        self.assertEqual({p for p in positions if p[1] != 0}, {(9,-1,15), (10,-1,15)})
        self.assertNotIn((8,0,6), positions)
        self.assertNotIn((-4,0,11), positions)
        self.assertEqual(positions[-5,0,11], 'S')
        for code, facing, meta, count in [('S','south',2,19), ('N','north',3,20), ('E','east',0,3)]:
            part = stairs['palette'][code]
            self.assertEqual(part['id'], 'minecraft:stone_brick_stairs')
            self.assertEqual(part['properties'], dict(facing=facing, half='bottom', shape='straight'))
            self.assertEqual(part['meta'], meta)
            self.assertEqual(part['count'], count)
            self.assertEqual(list(positions.values()).count(code), count)
        art = xml.parse(guide / 'treads.svg')
        self.assertEqual(len(art.findall('.//{http://www.w3.org/2000/svg}path')), len(positions))
