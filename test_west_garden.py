"""Compare both garden beds and the Java template with the west stair aisle."""
from pathlib import Path
import json
import unittest
from test_tower_windows import structure

FARM = Path(__file__).resolve().parent / 'hub-service-walk' / 'farming'


class WestGarden(unittest.TestCase):
    def test_middle_floor(self):
        p = json.loads((FARM / 'west-garden.json').read_text())
        nursery = json.loads((FARM / 'nursery.json').read_text())
        self.assertEqual(p['origin'], nursery['origin'])
        west = {(x, y, z): k for x, y, z, k, _ in p['blocks']}
        self.assertEqual(len(west), 96)
        self.assertEqual(len(p['blocks']), 96)
        self.assertTrue(west.keys().isdisjoint(tuple(row[:3]) for row in nursery['blocks']))
        self.assertEqual(p['sprinkler'], [-13, 2, 5])
        self.assertGreaterEqual(min(p['westAisleLight']), 8)
        self.assertEqual(p['counts'], dict(S=24, L=2, O=46, A=12, C=12))
        for z in range(3, 12):
            for x in (-18, -17):
                self.assertEqual(west[x, 0, z], 'O')
                self.assertNotIn((x, 1, z), west)
        for z in range(7, 11):
            self.assertEqual(''.join(west.get((x, 1, z), '.') for x in range(-16, -9)), 'AAA.CCC')
        self.assertEqual({(x, z) for (x, y, z), k in west.items() if y == 1},
                         {(x, z) for (x, y, z), k in west.items() if k == 'S'})
        self.assertEqual({pos for pos, k in west.items() if k == 'L'},
                         {(-13, 0, 6), (-13, 0, 9)})
        nbt = structure(FARM / 'west-garden.nbt')
        self.assertEqual(nbt['size'], [10, 2, 9])
        self.assertFalse(nbt['entities'])
        for block in nbt['blocks']:
            x, y, z = block['pos']
            key = west.pop((x - 18, y, z + 3))
            expected = p['palette'][key]
            self.assertEqual(nbt['palette'][block['state']],
                             {'Name': expected['id'], 'Properties': expected['properties']})
        self.assertFalse(west)

    def test_west_garden_drawing(self):
        from xml.etree import ElementTree
        doc = ElementTree.parse(FARM / 'west-garden.svg')
        self.assertEqual(len(doc.findall('.//{*}ellipse')), 12)
        self.assertEqual(len(doc.findall('.//{*}circle')), 2)
        self.assertEqual(len(doc.findall('.//{*}rect[@fill="#bcdf7b"]')), 36)
        self.assertEqual(len(doc.findall('.//{*}rect[@fill="#c09766"]')), 46)
        self.assertEqual(len(doc.findall('.//{*}rect[@fill="#f8c456"]')), 1)
