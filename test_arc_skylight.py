import json
from pathlib import Path
import unittest
from xml.etree import ElementTree
from test_tower_windows import structure


class ArcSkylight(unittest.TestCase):
    def test_glazing(self):
        site = Path(__file__).parent / 'heavy-machinery'
        plan = json.loads((site / 'road-glass.json').read_text())
        road = json.loads((site.parent / 'aster-foundry' / 'road-inlay.json').read_text())
        self.assertEqual(plan['origin'], road['origin'])
        self.assertEqual(plan['counts'], {'C': 21, 'G': 24})
        self.assertGreaterEqual(min(plan['aisleLight']), 8)
        slots = {(x, y, z): c for x, y, z, c, phase in plan['blocks']}
        self.assertEqual(len(plan['blocks']), 45)
        self.assertEqual(slots, {
            (x, 8, z): 'G' if x in (48, 54) or abs(z) == 4 else 'C'
            for x in (48, 50, 51, 52, 54) for z in range(-4, 5)})
        frame = structure(site / 'road-glass.nbt')
        self.assertEqual(frame['size'], [7, 1, 9])
        self.assertEqual(frame['entities'], [])
        for tile in frame['blocks']:
            x, y, z = tile['pos']
            code = slots.pop((x + 48, y + 8, z - 4))
            self.assertEqual(frame['palette'][tile['state']], {
                'Name': 'chisel:glass', 'Properties': {'variation': '4' if code == 'C' else '9'}})
        self.assertFalse(slots)
        doc = ElementTree.parse(site / 'road-glass.svg')
        self.assertEqual(len(doc.findall('.//{*}path')), 45)
