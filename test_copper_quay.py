import unittest
from pathlib import Path
from collections import Counter
import json
import xml.etree.ElementTree as ET
from test_tower_windows import structure

class CopperQuay(unittest.TestCase):
    def setUp(self):
        self.base = Path(__file__).parent / 'hub-service-walk/excavator'
        self.p = json.loads((self.base / 'copper.json').read_text())

    def test_surface(self):
        model = structure(self.base / 'copper-deck.nbt')
        self.assertEqual(model['size'], [10, 2, 10])
        self.assertEqual(len(model['blocks']), 97)
        self.assertEqual(len({tuple(v['pos']) for v in model['blocks']}), 97)
        low = self.p['bounds'][0]
        actual = {tuple(x + y for x, y in zip(row['pos'], low)): model['palette'][row['state']] for row in model['blocks']}
        self.assertEqual(Counter(r[3] for r in self.p['blocks']), Counter(A=46, L=10, C=11, B=27, T=3))
        for x, y, z, k, stage in self.p['blocks']:
            b = actual[x, y, z]
            name, meta = self.p['palette'][k].split('@')
            if k == 'T':
                self.assertEqual(b['Properties']['facing'], 'south')
                self.assertEqual(b['Properties']['type'], 'black_granite')
            else:
                self.assertEqual(b['Name'], name)
                if name.startswith('chisel:'):
                    self.assertEqual(b['Properties']['variation'], meta)
            self.assertEqual(y, -4 if stage == 'deck' else -3)
        ET.parse(self.base / 'copper.svg')

    def test_connections(self):
        drive = json.loads((self.base / self.p['drive']).read_text())
        full = {tuple(cell[:3]) for cell in drive['cells']}
        platform = {tuple(cell[:3]) for cell in self.p['blocks']}
        self.assertEqual(len(full), 80)
        self.assertFalse(full & platform)
        self.assertEqual(self.p['ducts'], [[-i, 1, -5] for i in range(22)])
        self.assertFalse(full.intersection(map(tuple, self.p['ducts'])))
        self.assertEqual(self.p['fromMagnetite'], [21, 0, 0])
        self.assertEqual(len(set(self.p['returnSlots'])), 4)
        self.assertEqual(self.p['drawer'], [0, 0, -5])
        for span, limit in zip(self.p['supply'], [16, 32]):
            length = sum((x-y)**2 for x,y in zip(span['start'],span['end']))**0.5
            self.assertEqual(round(length, 2), span['length'])
            self.assertLessEqual(length, limit)
