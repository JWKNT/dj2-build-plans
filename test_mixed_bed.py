import json
import unittest
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

FARM = Path(__file__).parent / 'hub-service-walk' / 'farming'


class MixedBed(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((FARM / 'mixed-bed.json').read_text())
        self.grid = {(x - 3, z - 3): c for z, row in enumerate(self.plan['rows'])
                     for x, c in enumerate(row)}

    def test_quadrants(self):
        self.assertEqual(self.plan['first'], [-3, 0, -3])
        self.assertEqual(self.plan['station']['range'], 3)
        self.assertEqual(len(self.plan['rows']), 7)
        self.assertTrue(all(len(row) == 7 for row in self.plan['rows']))
        self.assertEqual(set(self.grid.values()), set(self.plan['key']))
        hemp = {(x, z) for (x, z), c in self.grid.items() if c == 'H'}
        north = {(x, z) for x in (-2, -1) for z in (-2, -1, 0)}
        south = {(-2, 1), (-2, 2), (-1, 2), (-2, 3), (-1, 3), (0, 3)}
        self.assertEqual(hemp, north | south)
        self.assertEqual(self.plan['station']['seedSlots'],
                         {'5': 'hemp', '6': 'wheat', '7': 'hemp', '8': 'wheat'})
        self.assertEqual(self.plan['crops']['hemp'], len(hemp))
        self.assertEqual(self.plan['crops']['wheat'], 6)
        self.assertEqual(Counter(self.grid.values())['W'], 6)

    def test_ports(self):
        self.assertEqual(self.grid[0, 0], 'F')
        self.assertEqual(self.grid[0, -1], 'N')
        self.assertEqual(self.grid[1, 0], 'E')
        self.assertEqual(self.plan['station']['push'], ['north', 'east'])
        self.assertEqual(self.plan['wheatDrawer']['at'], [1, 0, 0])
        self.assertEqual(self.plan['wheatDrawer']['capacityPerSlot'], 4096)
        self.assertEqual(self.plan['hempDrawer']['at'], [0, 0, -1])
        self.assertEqual(self.plan['hempDrawer']['capacityPerSlot'], 2048)
        self.assertTrue(all(self.plan[name]['void'] for name in ('wheatDrawer', 'hempDrawer')))
        self.assertEqual(self.grid[0, 1], '~')
        self.assertEqual(self.grid[1, 1], 'S')
        self.assertEqual(self.grid[2, 1], 'P')
        self.assertEqual(self.plan['wiring'], {'covers': [], 'facades': []})

    def test_drawing_matches_rows(self):
        root = ElementTree.parse(FARM / 'mixed-bed.svg')
        symbols = {(int(e.get('x')), int(e.get('y'))): e.text
                   for e in root.findall('.//{*}text') if e.get('font-size') == '20'}
        self.assertEqual(symbols, {(91 + 55 * (x + 3), 145 + 55 * (z + 3)): c
                                   for (x, z), c in self.grid.items() if c != '.'})

    def test_cutoff(self):
        plan = self.plan['cutoff']
        self.assertEqual(self.plan['station']['redstone'], 'ACTIVE_WITHOUT_SIGNAL')
        self.assertEqual(plan['channels'], len(plan['inputs']) * 2)
        self.assertEqual(plan['access'], 'extract only')
        self.assertEqual(plan['emitToward'], 'south')
        path = plan['redstonePath']
        self.assertEqual(len(path), 7)
        for i, entry in enumerate(plan['inputs']):
            drawer = self.plan[entry['drawer']]
            self.assertEqual(entry['item'], drawer['slots'][0])
            self.assertLess(entry['limit'], drawer['capacityPerSlot'])
            self.assertIn(entry['bus'], plan['cable'])
            self.assertIn(entry['emitter'], plan['cable'])
            x, y, z = entry['bus']
            self.assertEqual(drawer['at'], {'down': [x,y-1,z], 'west': [x-1,y,z]}[entry['port']])
            x, y, z = entry['emitter']
            self.assertEqual(path[i], [x,y,z+1])
        self.assertEqual(plan['output'], dict(face='west', strong=True, filter='AND', through=[0,-1,0]))
        for chain in (path + [plan['output']['through']], plan['cable'][:2] + [plan['acceptor']] + plan['cable'][2:]):
            for a, b in zip(chain, chain[1:]):
                self.assertEqual(sum(abs(x-y) for x,y in zip(a,b)), 1)
        for trial in plan['trials']:
            self.assertEqual(trial['running'], not (trial['white'] and trial['orange']))
