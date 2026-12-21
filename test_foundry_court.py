import json
import unittest
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree


class Bindery(unittest.TestCase):
    def test_junction(self):
        folder = Path(__file__).parent / 'foundry-service-walk/bindery'
        ElementTree.parse(folder / 'junction.svg')
        doc = json.loads((folder / 'junction.json').read_text())
        blocks = {tuple(r[:3]): r[3] for r in doc['blocks']}
        self.assertEqual(len(blocks), len(doc['blocks']))
        self.assertEqual(Counter(blocks.values()), dict(E=17, S=13, L=8, B=7))
        self.assertEqual(doc['counts'], Counter(blocks.values()))
        self.assertEqual(doc['blocks'][0], [36, -5, 5, 'E', 'guard'])
        removed = {tuple(r[:3]): r[3] for r in doc['remove']}
        self.assertEqual(removed[33, -5, 5], doc['palette']['E'])
        self.assertEqual(Counter(removed.values()), {doc['palette']['E']: 9, doc['palette']['L']: 1})
        aisle = {(x, h, z) for x in range(33, 36) for h in range(-5, -2) for z in range(1, 7)}
        self.assertEqual(set(map(tuple, doc['keep_clear'])), aisle)
        light = {tuple(r[:3]): r[3] for r in doc['light']}
        self.assertEqual(light.keys(), {p for p in aisle if p[1] == -5})
        self.assertGreaterEqual(min(light.values()), 12)
        self.assertTrue(removed.keys() <= light.keys())
        services = {tuple(r[:3]) for r in doc['services']}
        books = set(map(tuple, doc['shelves']))
        self.assertEqual((len(books), len(services)), (15, 34))
        self.assertFalse(aisle & blocks.keys())
        self.assertFalse((aisle | blocks.keys()) & (services | books | {tuple(doc['machine'])}))
