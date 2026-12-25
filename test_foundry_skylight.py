import json
from pathlib import Path
import unittest
from xml.etree import ElementTree
from test_tower_windows import structure


class FoundrySkylight(unittest.TestCase):
    def test_glazing(self):
        site = Path(__file__).parent / 'aster-foundry'
        plan = json.loads((site / 'skylight.json').read_text())
        road = json.loads((site / 'road-inlay.json').read_text())
        self.assertEqual(plan['origin'], road['origin'])
        self.assertEqual(plan['counts'], {'C': 12, 'G': 10})
        self.assertGreaterEqual(min(plan['aisleLight']), 8)
        slots = {(x, y, z): c for x, y, z, c, phase in plan['blocks']}
        self.assertEqual(len(plan['blocks']), 22)
        self.assertEqual(slots, {
            **{(x, 8, z): 'G' for x in (31, 38) for z in range(-2, 3)},
            **{(x, 8, z): 'C' for x in range(33, 37) for z in range(-1, 2)}})
        frame = structure(site / 'skylight.nbt')
        self.assertEqual(frame['size'], [8, 1, 5])
        self.assertEqual(frame['entities'], [])
        for tile in frame['blocks']:
            x, y, z = tile['pos']
            code = slots.pop((x + 31, y + 8, z - 2))
            self.assertEqual(frame['palette'][tile['state']], {
                'Name': 'chisel:glass', 'Properties': {'variation': '4' if code == 'C' else '9'}})
        self.assertFalse(slots)
        doc = ElementTree.parse(site / 'skylight.svg')
        self.assertEqual(len(doc.findall('.//{*}path')), 22)
