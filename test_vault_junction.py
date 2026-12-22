import json
import unittest
from pathlib import Path


class VaultJunction(unittest.TestCase):
    def test_steel_feed(self):
        site = Path(__file__).parent / 'east-machine-gallery'
        old = json.loads((site / 'reliquary-feed.json').read_text())
        link = json.loads((site / old['currentRoute']).read_text())
        path = link['fullPath']
        self.assertEqual(path[0], [15, -1, 4])
        self.assertEqual(path[-1], old['end'])
        self.assertEqual(len(path), len(set(map(tuple, path))))
        for a, b in zip(path, path[1:]):
            self.assertEqual(sum(abs(u-v) for u, v in zip(a, b)), 1)
        split, riser = link['replace']
        self.assertNotIn(split['position'], path)
        self.assertEqual(split['before'], riser['after'])
        i = path.index(riser['position'])
        self.assertEqual(path[i-1:i+2], [[28, y, 7] for y in [-3, -2, -1]])
        self.assertEqual(path[i+1:-1], old['route'][old['route'].index([28, -1, 7]):])
        for branch in link['endpoints'].values():
            self.assertEqual(sum(branch.values()), link['maxChannels'])

    def test_independent_input(self):
        site = Path(__file__).parent / 'east-machine-gallery'
        link = json.loads((site / 'vault-junction.json').read_text())
        feed = link['separateInput']
        x, y, z = feed['at']
        self.assertEqual(feed['controller'], [x, y + 1, z])
        self.assertEqual(feed['connectTo'], [x + 1, y, z])
        x, y, z = feed['output']
        self.assertEqual(feed['outputFace'], 'east')
        self.assertEqual(link['fullPath'][0], [x + 1, y, z])
        self.assertEqual(feed['unchangedFaces'], ['north', 'south'])
