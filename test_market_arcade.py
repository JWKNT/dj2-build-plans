import json
import unittest
from collections import Counter
from test_herb_beam import FARM
from test_tower_windows import structure


class MarketArcade(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((FARM / 'market-arcade.json').read_text())
        self.tiles = {tuple(r[:3]): r[3] for r in self.plan['blocks']}
        self.labels = {tuple(r[:3]): r[3] for r in self.plan['labels']}

    def test_clearances(self):
        self.assertEqual(len(self.tiles), 27)
        self.assertEqual(Counter(self.tiles.values()), self.plan['counts'])
        for x, y, z in self.plan['keep'].values():
            self.assertFalse(any((x, y + dy, z) in self.tiles for dy in range(3)))
        for z in [-1, 0]:
            self.assertEqual(''.join(self.tiles[x, 4, z] for x in range(-9, -1)), 'UWGTWGPW')
            for x in range(-9, -1):
                self.assertFalse(any((x, y, z) in self.tiles for y in (1, 2)))
        self.assertGreaterEqual(min(self.plan['lightUnderAwning']), 8)
        self.assertEqual(len(self.labels), 5)
        for (x, y, z), lines in self.labels.items():
            self.assertIn(self.tiles[x, y, -2], ('S', 'B'))
            self.assertEqual(self.tiles[x, y, z], 'N' if z == -3 else 'L')
            self.assertEqual(len(lines), 4)

    def test_signed_structure(self):
        tpl = structure(FARM / 'market-arcade.nbt')
        self.assertFalse(tpl['entities'])
        self.assertEqual(tpl['size'], [12, 3, 4])
        for block in tpl['blocks']:
            x, y, z = block['pos']
            q = (x - 10, y + 2, z - 3)
            tile = self.plan['palette'][self.tiles.pop(q)]
            self.assertEqual(tpl['palette'][block['state']],
                             dict(Name=tile['id'], Properties=tile['properties']))
            if q in self.labels:
                line = block['nbt']
                self.assertEqual([json.loads(line['Text' + str(i)])['text'] for i in range(1, 5)],
                                 self.labels.pop(q))
            else:
                self.assertNotIn('nbt', block)
        self.assertFalse(self.tiles)
        self.assertFalse(self.labels)
