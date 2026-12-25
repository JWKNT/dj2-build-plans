"""Verify the two shared green returns and isolated ME crossing."""
import json
from pathlib import Path
import unittest


class PressReturns(unittest.TestCase):
    def test_west_pickup(self):
        bank = Path(__file__).parent / 'heavy-machinery'
        equipment = json.loads((bank / 'equipment.json').read_text())
        rows = equipment['lines']
        self.assertEqual([r['south'] for r in rows], [6, 7, 10, 11])
        for number, row in enumerate(rows, 1):
            z = row['south']
            ports = {tuple(p['position']): p['item'] for p in row['ports']}
            if number == 2:
                self.assertEqual(ports[50, 2, z], 'enderio:block_conduit_bundle@0')
                self.assertEqual(ports[50, 3, z], 'ironchest:iron_chest@0')
                connector = next(p for p in row['ports'] if p['position'] == [50, 2, z])
                self.assertEqual(connector['connections'], {'up':'extract', 'east':'insert',
                                                            'north':'disabled', 'down':'disabled'})
                self.assertEqual(connector['extract_mode'], 'Always Active')
                self.assertEqual(row['tested_batches'][0],
                                 {'input':[4,'iron ingot'], 'output':[1,'iron gear']})
            else:
                self.assertEqual(ports[50, 2, z], 'minecraft:hopper@0')
            self.assertEqual(ports[50, 1, z], ports[54, 2, z])
            self.assertEqual(row['output'], 'ME')
            route = row['return_route']
            self.assertEqual(route['item'], 'enderio:block_conduit_bundle@0')
            self.assertEqual(route['channel'], 'green')
            self.assertEqual(route['pickup_mode'], 'insert only')
            self.assertEqual(route['extraction'], 'Always Active')
            if number in (1, 3):
                self.assertEqual(route['via'][1:], rows[number]['return_route']['via'])
                self.assertEqual(route['floor']['item'], 'chisel:tyrian@13')
                self.assertEqual(route['floor']['positions'], [[x, 0, z] for x in range(50, 55)])
            path = [route['start'], *route['via'], route['pickup']]
            self.assertEqual((path[0], path[-1]), ([54, 2, z], [50, 1, z + number % 2]))
            self.assertEqual(len(path), 8 + number % 2)
            for start, end in zip(path, path[1:]):
                self.assertEqual(sum(abs(a - b) for a, b in zip(start, end)), 1)
                self.assertIn(start[2], (z, z + number % 2))
            west, east = row['signs']
            self.assertEqual(west['position'], [49, 1, z])
            self.assertEqual(east['position'], [55, 2, z])
            self.assertEqual(west['lines'][2], ['Ingots / Hopper', '4 / Upper chest', 'Plates / Hopper', 'Ingots / Hopper'][number-1])
            self.assertEqual(east['lines'][-1], ['To ME via 02', 'To ME via 02', 'To ME via 04', 'To ME via 04'][number-1])
            self.assertEqual(west['lines'][-1], 'Collect in ME')

    def test_press_storage(self):
        bank = Path(__file__).parent / 'heavy-machinery'
        drawing = json.loads((bank / 'equipment.json').read_text())
        net = json.loads((bank / drawing['network']).read_text())
        spine = [net['source']['position']] + net['feeder']
        for extension in (net['terminalPost'], net['rodBranch']):
            path = spine + extension
            for a, b in zip(path, path[1:]):
                self.assertEqual(sum(abs(i-j) for i, j in zip(a, b)), 1)
        path = spine + net['terminalPost'] + net['rodBranch']
        self.assertEqual(len(set(map(tuple, path))), 30)
        self.assertEqual(net['covers'] + net['facades'], [])
        anchor = net['isolation']
        self.assertEqual(anchor['position'], [50, -1, 10])
        self.assertEqual(anchor['face'], 'down')
        self.assertNotIn(anchor['position'], path)
        self.assertEqual(anchor['underpass'], [50, -2, 10])
        self.assertIn(anchor['underpass'], net['rodBranch'])
        returns = {}
        for bus in net['devices']:
            self.assertIn(bus['position'], path)
            if bus['device'] == 'ME Import Bus':
                x, y, z = bus['position']
                self.assertEqual(bus['face'], 'north')
                self.assertEqual(bus['chest'], [x, y, z - 1])
                returns.update({i: bus['chest'] for i in bus['lines']})
        self.assertEqual(set(returns), {1, 2, 3, 4})
        for i, row in enumerate(drawing['lines'], 1):
            self.assertEqual(row['return_route']['pickup'], returns[i])

    def test_full_press_supports(self):
        bank = Path(__file__).parent / 'heavy-machinery'
        equipment = json.loads((bank / 'equipment.json').read_text())
        supports = json.loads((bank / equipment['supports']).read_text())
        storage = json.loads((bank / equipment['network']).read_text())
        tiles = {(x, y, z) for x, y, z, k, phase in supports['blocks']}
        self.assertEqual(tiles, {(50, 0, 6)} | {(x, -1, 7) for x in range(50, 55)}
                         | {(x, -1, 11) for x in range(51, 55)} | {(x, 0, 10) for x in range(50, 55)})
        retired = {tuple(block[:3]) for block in supports['retireAfterTest']}
        self.assertEqual(retired, {(x, 0, 10) for x in range(50, 55)})
        self.assertTrue(retired.issubset(tiles))
        self.assertEqual(len(tiles), len(supports['blocks']))
        self.assertEqual(supports['palette'], {'E': 'chisel:tyrian@13'})
        self.assertEqual(supports['keepOpen'], [[50, -1, 11]])
        for path in ('feeder', 'terminalPost', 'rodBranch'):
            self.assertTrue(tiles.isdisjoint(map(tuple, storage[path])))
        for line in equipment['lines']:
            self.assertTrue(tiles.isdisjoint(map(tuple, line['return_route']['via'])))
        self.assertNotIn('unused', equipment['lines'][0]['return_route'])
