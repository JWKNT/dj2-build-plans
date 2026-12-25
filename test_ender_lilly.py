import json
from pathlib import Path
import unittest
from test_tower_windows import structure

farm = Path(__file__).resolve().parent / 'hub-service-walk' / 'farming'


class LillyBed(unittest.TestCase):
    def test_plan(self):
        doc = json.loads((farm / 'ender-lilly.json').read_text())
        self.assertEqual(doc['origin'], json.loads((farm / 'west-garden.json').read_text())['origin'])
        self.assertEqual(doc['bounds'], [[-1, -4, 9], [1, -4, 13]])
        self.assertEqual(doc['counts'], dict(T=5, E=8, L=2))
        self.assertGreaterEqual(min(doc['plantLight'] + doc['westAisleLight']), 8)
        plan = {(x, y, z): k for x, y, z, k, _ in doc['blocks']}
        self.assertEqual(len(doc['blocks']), 15)
        self.assertEqual([''.join(plan[x, -4, z] for x in range(-1, 2))
                          for z in range(9, 14)], ['LTT', 'EEE', 'ETE', 'EEE', 'LTT'])
        nbt = structure(farm / 'ender-lilly.nbt')
        self.assertEqual(nbt['size'], [3, 1, 5])
        self.assertFalse(nbt['entities'])
        for block in nbt['blocks']:
            x, y, z = block['pos']
            item = doc['palette'][plan.pop((x - 1, y - 4, z + 9))]
            self.assertEqual(nbt['palette'][block['state']],
                             {'Name': item['id'], 'Properties': item['properties']})
        self.assertFalse(plan)
