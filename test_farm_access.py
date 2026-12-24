import json
from pathlib import Path
import unittest

FARM = Path(__file__).parent / 'hub-service-walk' / 'farming'


class FarmAccess(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((FARM / 'farm-access.json').read_text())

    def test_pump_column(self):
        pump = self.plan['pump']
        self.assertEqual(pump['item'], 'openblocks:elevator@0')
        self.assertEqual(pump['pads'], [[25, -7, 12], [25, -1, 12]])
        low, high = [y + 1 for _, y, _ in pump['pads']]
        self.assertCountEqual(pump['rides'], [[low, high], [high, low]])
        self.assertEqual(pump['lightAtFeet'], [12, 13])
        self.assertFalse(self.plan['covers'] or self.plan['facades'])

    def test_log_door(self):
        route = self.plan['resin']
        self.assertCountEqual(route['removePanes'], [[-5, 0, 12], [-5, 0, 14], [-5, 1, 14]])
        tiles = {(x, y, z): k for x, y, z, k in route['add']}
        self.assertEqual(tiles.pop((-5, -1, 13)), 'undergroundbiomes:igneous_stone@1')
        self.assertEqual(tiles, {(x, 0, 13): 'chisel:glasspane@4' for x in (-6, -4)})
        shell = json.loads((FARM / 'resin-shop.json').read_text())
        frame = {}
        for layer in shell['windows'].values():
            x, y, z = layer['first']
            for j, row in enumerate(layer['rows']):
                for i, c in enumerate(row):
                    if c != '.':
                        frame[x+i, y, z+j] = c
        self.assertEqual([frame[-5, h, 14] for h in (0, 1, 2)], ['V', 'V', 'G'])

    def test_oak_lamps(self):
        trim = self.plan['cornice']
        self.assertEqual(trim['item'], 'chisel:glowstone1@15')
        self.assertCountEqual(trim['positions'], [[26, -2, z] for z in (-4, 6, 16)] +
                              [[30, -2, 23], [37, -2, 25], [44, -2, 23]])

    def test_ladder_lift(self):
        import gzip
        lift = self.plan['ladderLift']
        self.assertEqual(lift['item'], 'openblocks:elevator@0')
        self.assertEqual(lift['pads'], [[46, y, -12] for y in (-7, -2, 5)])
        self.assertEqual(lift['replaces'], ['immersiveengineering:stone_decoration@4']
                         + ['chisel:planks-oak@0'] * 2)
        self.assertEqual(lift['lightAtFeet'], [12, 13, 13])
        self.assertCountEqual(lift['rides'], [[-6, -1], [-1, -6], [-1, 6], [6, -1]])
        self.assertEqual(lift['keep'], [[46, -4, -12, 'chisel:marble2@7'],
                                       [45, -4, -12, 'enderio:block_conduit_bundle@0']])
        raw = gzip.decompress((FARM / lift['template']).read_bytes())
        self.assertEqual(raw.count(b'pos'), 3)
        for text in (b'openblocks:elevator', b'white', b'xp_yp'):
            self.assertIn(text, raw)
        for text in (b'air', b'enderio:', b'chisel:'):
            self.assertNotIn(text, raw)

    def test_grove_lights(self):
        import gzip
        grove = self.plan['grove']
        self.assertEqual(grove['item'], 'chisel:glowstone1@15')
        expected = [[54, 10, -15], [55, 10, -15], [54, 8, -3], [60, 8, -3]]
        self.assertCountEqual(grove['positions'], expected)
        self.assertEqual(grove['bounds'], [[54, 8, -15], [60, 10, -3]])
        self.assertEqual(grove['wallAtFeet'], [54, 8, -12])
        self.assertEqual(grove['wallLight'], [7, 10])
        report = grove['penCheck']
        self.assertEqual(report['belowEightBefore'], 9)
        self.assertEqual(sum(report['blockLight'].values()), 164)
        self.assertGreaterEqual(min(map(int, report['blockLight'])), 8)
        raw = gzip.decompress((FARM / grove['template']).read_bytes())
        self.assertEqual(raw.count(b'pos'), 4)
        self.assertIn(b'chisel:glowstone1', raw)
        for text in (b'minecraft:air', b'roots:', b'totemic:'):
            self.assertNotIn(text, raw)
