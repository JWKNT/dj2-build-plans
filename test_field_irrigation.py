import json
from pathlib import Path
import unittest


class MainField(unittest.TestCase):
    def setUp(self):
        source = Path(__file__).parent / 'hub-service-walk/farming/irrigation.json'
        self.layout = json.loads(source.read_text())
        self.pipe, self.heads, self.pads = [
            set(map(tuple, part['at'])) for part in self.layout['parts']
        ]

    def test_materials(self):
        self.assertEqual([41, 4, 4], [p['count'] for p in self.layout['parts']])
        self.assertEqual(len(self.pipe | self.heads | self.pads), 49)
        self.assertEqual({(x, 0, z) for x, y, z in self.heads}, self.pads)
        for x, y, z in self.heads:
            self.assertEqual(y, 1)
            self.assertIn((x, 2, z), self.pipe)
            self.assertIn((x, 3, z), self.pipe)

    def test_supply(self):
        visited = {(11, 2, 26)}
        for _ in self.pipe:
            visited |= {p for p in self.pipe if any(
                sum(abs(a-b) for a, b in zip(p, q)) == 1 for q in visited)}
        self.assertEqual(visited - {(11, 2, 26)}, self.pipe)

    def test_coverage(self):
        hits = [sum(max(abs(x-a), abs(z-b)) <= 4 for a, _, b in self.heads)
                for x in range(16) for z in range(15)]
        self.assertEqual(sum(n > 0 for n in hits), 240)
        self.assertEqual(sum(n > 1 for n in hits), self.layout['overlap'])
