import json
import unittest
from pathlib import Path


class VaultJunction(unittest.TestCase):
    def test_steel_feed(self):
        site = Path(__file__).parent / 'east-machine-gallery'
        old = json.loads((site / 'reliquary-feed.json').read_text())
        link = json.loads((site / old['currentRoute']).read_text())
        path = link['fullPath']
        self.assertEqual(path[:4], [[13, -2, 4], [13, -3, 4], [14, -3, 4], [15, -3, 4]])
        self.assertEqual(path[-1], old['end'])
        self.assertEqual(len(path), len(set(map(tuple, path))))
        for a, b in zip(path, path[1:]):
            self.assertEqual(sum(abs(u-v) for u, v in zip(a, b)), 1)
        split, riser = link['replace']
        self.assertNotIn(split['position'], path)
        self.assertEqual(split['before'], riser['after'])
        i = path.index(riser['position'])
        self.assertEqual(path[i-1:i+2], [[28, y, 7] for y in [-3, -2, -1]])
        self.assertEqual(path[i+1:-1], old['route'][old['route'].index([28, -1, 7]):])
        for branch in link['endpoints'].values():
            self.assertEqual(sum(branch.values()), link['maxChannels'])

    def test_independent_input(self):
        site = Path(__file__).parent / 'east-machine-gallery'
        link = json.loads((site / 'vault-junction.json').read_text())
        feed = link['separateInput']
        x, y, z = feed['at']
        self.assertEqual(feed['controller'], [x, y, z + 1])
        self.assertEqual(feed['face'], 'south')
        self.assertEqual(feed['connectTo'], [x, y, z - 1])
        x, y, z = feed['output']
        self.assertEqual(feed['outputFace'], 'down')
        self.assertEqual(link['fullPath'][0], [x, y - 1, z])
        self.assertEqual(feed['unchangedFaces'], ['north', 'south'])
        self.assertEqual(feed['terminalChannels'], 1)
        self.assertEqual(feed['terminalOutput'], [14, -1, 4])
        self.assertEqual(feed['terminalFace'], 'east')
        for terminal in feed['terminalPath']:
            for block in link['fullPath']:
                self.assertGreater(sum(abs(a-b) for a, b in zip(terminal, block)), 1)
        self.assertEqual(feed['gap'], [15, -2, 4])
        self.assertNotIn(feed['gap'], link['fullPath'] + feed['terminalPath'])

    def test_obsidian_channel(self):
        foundry = Path(__file__).parent / 'aster-foundry'
        plan = json.loads((foundry / 'obsidian.json').read_text())
        link = json.loads((foundry / plan['channelRoute']).read_text())
        self.assertEqual(link['endpoints']['steel']['obsidianInterface'], 1)
        bus = link['backbone']
        self.assertEqual(bus['bridge'], [[7, -1, z] for z in range(1, 5)])
        self.assertEqual(bus['omit'], [6, -1, 4])
        self.assertEqual(bus['existingLoad'] + len(bus['outputs']), bus['channelLimit'])
        self.assertEqual(len(set(map(tuple, bus['outputs']))), 4)

    def test_service_clearance(self):
        site = Path(__file__).parent / 'east-machine-gallery'
        link = json.loads((site / 'vault-junction.json').read_text())
        rule = link['wiring']
        self.assertEqual(rule['covers'] + rule['facades'], [])
        self.assertFalse(link['separateInput']['trim'])
        for row in link['replace'] + link['keep']:
            self.assertFalse(row['covers'])
        tower = rule['tower']
        column = [[tower['east'], y, tower['south']]
                  for y in range(tower['toHeight'], tower['fromHeight'] - 1, -1)]
        start = link['fullPath'].index(column[0])
        self.assertEqual(link['fullPath'][start:start+len(column)], column)
        steel = link['endpoints']['steel']
        self.assertEqual(tower['channels'], steel['vaultFluidTunnel'] + steel['vaultStorage'])
        switch = rule['steelSwitch']
        x, y, z = switch['bracket']
        self.assertEqual(switch['lever'], [x + 1, y, z])
        self.assertEqual(switch['busAndEmitter'], [x + 1, y, z + 1])
        self.assertEqual(switch['keepClear'], [[x, y - 1, z], [x + 1, y - 1, z]])
        self.assertEqual((switch['facing'], switch['half'], switch['leverFacing']), ('east', 'top', 'east'))
        self.assertFalse(switch['powered'])

    def test_glass_guard(self):
        site = Path(__file__).parent / 'east-machine-gallery'
        link = json.loads((site / 'vault-junction.json').read_text())
        guard = link['wiring']['landingGuard']
        self.assertEqual(guard['block'], 'chisel:glass@4')
        blocks = set(map(tuple, guard['positions']))
        self.assertEqual(blocks, {(x, h, 12) for x in (76, 77) for h in (-7, -6, -5)})
        self.assertTrue(blocks.isdisjoint(map(tuple, link['fullPath'])))
        windows = json.loads((site / 'tower-windows.json').read_text())
        pier = {tuple(row[:3]) for row in windows['blocks']}
        self.assertTrue(all((77, h, 11) in pier for h in (-7, -6, -5)))
        self.assertTrue(pier.isdisjoint(blocks))
        walk = json.loads((site / 'spiral.json').read_text())
        stairs = {(x, y + dy, z) for x, y, z, *_ in walk['blocks'] for dy in range(4)}
        self.assertTrue(stairs.isdisjoint(blocks))
        self.assertNotIn(tuple(guard['keepOpen']), blocks)
