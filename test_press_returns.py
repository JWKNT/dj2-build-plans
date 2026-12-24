"""The four presses must deliver to the chest below the corresponding input."""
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
            self.assertEqual(row['output'], 'west')
            route = row['return_route']
            self.assertEqual(route['item'], 'enderio:block_conduit_bundle@0')
            if number in (1, 2):
                self.assertEqual(route['channel'], ('light_blue', 'magenta')[number - 1])
                self.assertEqual(route['pickup_mode'], 'insert only')
                self.assertEqual(route['extraction'], 'Always Active')
            if number == 1:
                self.assertEqual(route['via'][1:-1], rows[1]['return_route']['via'])
                self.assertEqual(route['floor']['item'], 'chisel:tyrian@13')
                self.assertEqual(route['floor']['positions'], [[x, 0, z] for x in range(51, 55)])
            path = [route['start'], *route['via'], route['pickup']]
            self.assertEqual((path[0], path[-1]), ([54, 2, z], [50, 1, z]))
            self.assertEqual(len(path), 10 if number == 1 else 8)
            for start, end in zip(path, path[1:]):
                self.assertEqual(sum(abs(a - b) for a, b in zip(start, end)), 1)
                self.assertIn(start[2], (6, 7) if number == 1 else (z,))
            west, east = row['signs']
            self.assertEqual(west['position'], [49, 1, z])
            self.assertEqual(east['position'], [55, 2, z])
            self.assertEqual(west['lines'][2], 'Plates in top' if number == 3 else 'Ingots in top')
            self.assertEqual(east['lines'][-1], 'Collect west')
