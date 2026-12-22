import json
import unittest
from pathlib import Path


class TransportSplit(unittest.TestCase):
    def test_contacts(self):
        data = json.loads((Path(__file__).parent / 'me-hub' / 'transport-split.json').read_text())
        x, y, z = data['controller']
        up, north = (data['branches'][side] for side in ('up', 'north'))
        self.assertEqual(up['connection'], [x, y+1, z])
        self.assertEqual(north['connection'], [x, y, z-1])
        self.assertEqual([len(v['active']) for v in (up, north)], [8, 1])
        self.assertEqual(len(set(map(tuple, up['active']+north['active']))), 9)
        self.assertEqual(data['remove'], [[x, y+1, z-1]])
        self.assertEqual(data['add'], [[x, y, z-1], [x, y, z-2]])
        self.assertIn([x, y+1, z-2], data['keep'])
        self.assertIn([4, -1, 19, 'south'], up['active'])
        self.assertIn([1, -2, -21, 'west'], north['active'])
        self.assertEqual(data['verifiedBuses'], [[0, -1, -21, 'north'], [-1, 0, 20, 'up']])
