import json
import math
from pathlib import Path
from unittest import TestCase


class CertusBay(TestCase):
    def setUp(self):
        root = Path(__file__).parent / 'hub-service-walk' / 'excavator'
        self.plan = json.loads((root / 'certus.json').read_text())
        self.oil = json.loads((root / 'oilgravel.json').read_text())
        self.blocks = {(x, y, z): k for x, y, z, k in self.plan['blocks']}

    def test_rotation(self):
        self.assertEqual(len(self.blocks), 68)
        self.assertEqual(self.blocks, {(-x, y, -z): k for x, y, z, k in self.oil['blocks']})
        self.assertEqual(self.plan['palette'], self.oil['palette'])
        self.assertEqual(set(map(tuple, self.plan['supports'])),
                         {(-x, y, -z) for x, y, z in self.oil['supports']})
        self.assertEqual(self.plan['hammer'], {'block': [4, 0, 0], 'face': 'east'})
        self.assertEqual(self.blocks[4, 0, 0], 'H')

    def test_access(self):
        p = self.plan
        deck = p['deck']
        self.assertEqual(len(deck['rows']), 13)
        self.assertTrue(all(len(row) == 17 and set(row) <= set(deck['palette']) for row in deck['rows']))
        west, y0, north = deck['first']
        occupied = {(x, y, z) for x, y, z, _ in p['console']['survey']}
        lamp = tuple(p['console']['testLamp'])
        self.assertEqual(occupied.intersection(self.blocks), {lamp})
        self.assertEqual(self.blocks[lamp], 'R')
        out = p['output']
        service = {tuple(out[k]) for k in ('drawer', 'bus')} | set(map(tuple, out['reservedPost']))
        service.add(tuple(p['power']['connector']))
        works = set(self.blocks) | set(map(tuple, p['supports']))
        self.assertEqual(len(works), 80)
        self.assertFalse(service & (works | occupied))
        self.assertTrue(all(west <= x < west + 17 and north <= z < north + 13 and y > y0
                            for x, y, z in works | occupied | service))
        for x, y, z in p['staging'].values():
            self.assertEqual(y, y0 + 1)
            self.assertFalse(any((x, v, z) in works | occupied | service for v in range(y, 5)))

    def test_power(self):
        p = self.plan['power']
        self.assertLess(math.dist(p['source'], p['relay']), 16)
        self.assertLess(math.dist(p['relay'], p['connector']), 16)
        self.assertEqual(p['connector'], [3, -1, -2])
        self.assertIn((3, -1, -1), self.blocks)

    def test_controls(self):
        panel = self.plan['console']
        parts = {(x, y, z): k for x, y, z, k in panel['survey']}
        self.assertEqual(panel['periodTicks'], 840)
        self.assertEqual(parts[tuple(panel['start'])], 'minecraft:stone_button@5')
        normal = panel['behavior']['normal']
        for control in ('lock', 'off'):
            key = parts[tuple(panel[control])]
            self.assertTrue(key.startswith('minecraft:lever@'))
            self.assertEqual(bool(int(key.split('@')[1]) & 8), normal[control])
        self.assertTrue(normal['lock'])
        self.assertFalse(normal['off'])
        self.assertFalse(panel['behavior']['lockCancelsPulse'])
        self.assertTrue(panel['behavior']['offCancelsPulse'])
        self.assertFalse(panel['behavior']['autoRestart'])

    def test_landing(self):
        plan = self.plan
        stair = plan['stair']
        colors = plan['deck']['palette']
        self.assertEqual([colors[k] for k in plan['output']['post']],
                         ['chisel:tyrian@13', 'chisel:glowstone1@15', 'chisel:tyrian@13'])
        self.assertEqual(stair['railLights'], [[8, 3, -1], [11, 3, -1]])
        self.assertEqual(len(stair['blockLight']), 11)
        self.assertTrue(all(len(row) == 2 and min(row) >= 8 for row in stair['blockLight']))
        self.assertEqual(stair['blockLight'][4], [14, 14])
        console = plan['console']
        blocks = {tuple(s[:3]): s[3] for s in console['survey']}
        for control in ('latch', 'timer'):
            self.assertEqual(blocks[tuple(console[control])], 'forgemultipartcbe:multipart_block@0')
        self.assertNotIn(tuple(console['operator']), blocks)

    def test_powered_cycle(self):
        p = self.plan
        result = p['formed']['poweredTest']
        self.assertEqual(sum(p['formed'][k]['count'] for k in ('wheel','excavator')), 68)
        self.assertEqual(result['timerTicks'], p['console']['periodTicks'])
        self.assertTrue(result['manualLockRestored'] and result['allPartsIdle'])
        self.assertEqual((result['signalAfter'], result['latchAfter']), (15, 96))
        self.assertTrue(p['output']['lockedEmpty'] and p['output']['lockedPopulated'])
        self.assertFalse(p['output']['void'])
        self.assertEqual(p['output']['filters'][3], None)
        self.assertEqual(len(set(p['output']['filters'])), 4)
        mined = [b-a for a,b in zip(result['drawerBefore'],result['drawerAfter'])]
        self.assertEqual(mined, result['yieldBySlot'])
        self.assertEqual(mined, [9,1,4,0])
        e = result['energy']
        self.assertEqual(e['estimatedMachineFE'],
                         e['initialFE']-e['finalFE']-e['seconds']*e['estimatedIdlePerSecond'])

    def test_storage_link(self):
        out = self.plan['output']
        link = out['storageLink']
        self.assertTrue(link['online'])
        self.assertEqual(link['mode'], 'extract only')
        self.assertEqual(link['controllersOnline'], 5)
        self.assertEqual(out['busFace'], 'down')
        x, y, z = out['drawer']
        self.assertEqual(out['bus'], [x, y+1, z])
        counts = self.plan['formed']['poweredTest']['drawerAfter']
        delta = [b-a for a, b in zip(link['meBefore'], link['meAfter'])]
        self.assertEqual(delta + [0], counts)
