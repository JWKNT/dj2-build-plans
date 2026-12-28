import gzip
import json
import unittest
from pathlib import Path

folder = Path(__file__).parent / 'foundry-service-walk' / 'lantern-viaduct'
pad = json.loads((folder/'chargepad.json').read_text())
power = json.loads((folder/'bay-power.json').read_text())
bay_a = json.loads((folder/'induction.json').read_text())
grid = {(x,y,z):pad['palette'][k] for x,y,z,k,phase in pad['blocks']}


class ViaductCharge(unittest.TestCase):
    def test_service(self):
        self.assertEqual(pad['anchor'],power['anchor'])
        self.assertEqual(len(grid),13)
        self.assertEqual(len(set(grid) & {tuple(p[:3]) for p in bay_a['blocks']}),0)
        self.assertEqual(grid[68,1,6],'mekanism:machineblock@14')
        station=pad['station']
        self.assertEqual(station['power_below'],power['east_buffer']['at'])
        self.assertEqual(station['at'],[68,1,6])
        self.assertEqual(station['approach'],[68,1,7])
        self.assertEqual(station['channels'],0)
        self.assertEqual(pad['trial']['after_fe']-pad['trial']['before_fe'],25537)

    def test_clearance(self):
        self.assertTrue(all(66<=x<=70 and 6<=z<=7 and 1<=y<=4 for x,y,z in grid))
        self.assertTrue(all((68,h,6) not in grid for h in (2,3)))
        self.assertTrue(all((68,h,7) not in grid for h in range(1,4)))
        self.assertEqual(grid[68,4,7],'minecraft:wall_sign@3')
        self.assertEqual(grid[68,4,6],'chisel:tyrian@15')
        for x in (66,70):
            self.assertEqual(grid[x,2,6],'chisel:glowstone1@15')
        self.assertEqual(len({tuple(p[:3])for p in pad['light']}),39)
        self.assertGreaterEqual(min(p[3] for p in pad['light']),8)
        self.assertTrue(all((136-x,y,z) in grid and grid[136-x,y,z]==k for (x,y,z),k in grid.items()))

    def test_structure(self):
        data=gzip.decompress((folder/'chargepad.nbt').read_bytes())
        for k in pad['palette'].values():
            self.assertIn(k.split('@')[0].encode(),data)
        self.assertIn(b'chargepad', data)
        for line in pad['labels'][0][3]:
            self.assertIn(line.encode(), data)
