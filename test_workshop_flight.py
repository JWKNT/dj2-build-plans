import json
import unittest
from collections import Counter
from pathlib import Path
import xml.etree.ElementTree as ET


class Workshop(unittest.TestCase):
    def read(self, folder, name):
        project = Path(__file__).parent / folder
        root = ET.parse(project / f'{name}.svg').getroot()
        self.assertTrue(root.tag.endswith('svg'))
        data = json.loads((project / f'{name}.json').read_text())
        self.assertEqual(data['axes'], ['east', 'up', 'south'])
        palette = data['palette']
        blocks = {(x, y, z): c for x, y, z, c, _ in data['blocks']}
        self.assertEqual(len(data['blocks']), len(blocks))
        self.assertEqual(set(blocks.values()), set(palette))
        if data['status'] == 'Built':
            self.assertTrue(all(8 <= row[3] <= 15 for row in data['walking']))
            self.assertEqual(len(data['walking']), {'guard':8, 'flight':12, 'canopy':18}[name])
        return data, blocks

    def test_flight(self):
        data, blocks = self.read('library-loggia', 'flight')
        self.assertEqual(data['revision'], 2)
        self.assertEqual(Counter(blocks.values()), dict(S=6, L=5, B=10, E=10))
        cut = set(map(tuple, data['openWestRail']))
        self.assertEqual(cut, {(-10, -4, z) for z in (-7, -6, -5)} |
                         {(-10, -3, z) for z in (-7, -6, -5)} |
                         {(-10, -2, z) for z in (-6, -5, -4)})
        self.assertTrue(cut.isdisjoint(blocks))
        for x, y, z in blocks:
            mirror = (-17-x, y, z)
            if mirror not in cut:
                self.assertEqual(blocks[x, y, z], blocks[mirror])
        removed = {tuple(row[:3]) for row in data['clear']}
        self.assertEqual(len(removed), 15)
        self.assertTrue(removed.isdisjoint(blocks))
        self.assertEqual(data['protect'], [[-8, -1, -2, 'minecraft:wall_sign@3']])
        self.assertNotIn((-8, -1, -2), removed | blocks.keys())
        self.assertTrue(all(r[3] == 'minecraft:stone_brick_stairs@2' for r in data['treads']))
        kiln = json.loads((Path(__file__).parent / 'kiln-bench' / 'flight.json').read_text())
        self.assertEqual({(x-13,y-2,z+6) for x,y,z,_,_ in kiln['blocks']},
                         {tuple(r[:3]) for r in data['treads']})
        treads = {tuple(row[:3]) for row in data['treads']}
        self.assertEqual(treads, {(x, i-4, i-7) for i in range(6) for x in (-9, -8)})
        self.assertTrue(treads.isdisjoint(removed | blocks.keys()))
        for x in range(-10, -6):
            for z in range(-4, -1):
                for y in [-4, -3]:
                    self.assertNotIn((x, y, z), blocks)

    def test_workshop_canopy(self):
        from test_tower_windows import structure
        d, cells = self.read('library-loggia', 'canopy')
        self.assertEqual(d['bounds'], [[-11,6,-4], [-5,6,2]])
        self.assertEqual(d['counts'], dict(G=10,C=20,B=8,S=5,L=3))
        self.assertEqual(Counter(cells.values()), d['counts'])
        expected = [' GCCCCG',' GCCCCG',' GCCCCG','BBSLLSB','SGCCCCG','BGCCCCG','LBSBBSB']
        self.assertEqual([''.join(cells.get((x,6,z),' ') for x in range(-11,-4))
                          for z in range(-4,3)], expected)
        self.assertGreaterEqual(min(d['landingLight']+d['topLight']), 8)
        nbt = structure(Path(__file__).parent / 'library-loggia' / 'canopy.nbt')
        self.assertEqual(nbt['size'], [7,1,7])
        self.assertFalse(nbt['entities'])
        for block in nbt['blocks']:
            x,y,z = block['pos']
            tile = d['palette'][cells.pop((x-11,y+6,z-4))]
            state = nbt['palette'][block['state']]
            self.assertEqual((state['Name'],state['Properties']), (tile['id'],tile['properties']))
        self.assertFalse(cells)

    def test_guard(self):
        data, blocks = self.read('hub-service-walk', 'guard')
        self.assertEqual(Counter(blocks.values()), dict(S=10, L=4, B=11, E=6))
        self.assertTrue(all(k == 'minecraft:air@0' for x, y, z, c, k in data['blocks']))
        for z in [16, 21]:
            for x in range(0, 3):
                self.assertIn((x, -3, z), blocks)
                self.assertEqual((x, -4, z) in blocks, x != 1)
                self.assertIn((x, -2, z), blocks)
        for z in range(16, 22):
            self.assertIn((3, -2, z), blocks)
            self.assertIn((3, -3, z), blocks)
            self.assertEqual((3, -4, z) in blocks, z not in (18, 19, 21))
            self.assertTrue(all((4, y, z) not in blocks for y in range(-5, 0)))
        self.assertNotIn(tuple(data['torch'][:3]), blocks)
