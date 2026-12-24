"""Keep the Ruby entrance and wire crossings open on the east edge."""
from collections import Counter
import json
from pathlib import Path
import unittest
from xml.etree import ElementTree as ET


class MiningRail(unittest.TestCase):
    def test_rail(self):
        root = Path(__file__).parent / 'hub-service-walk/excavator'
        rail = json.loads((root/'east-rail.json').read_text())
        access = json.loads((root/'mining-access.json').read_text())
        gate = json.loads((root/'lift-gate.json').read_text())
        for key in ('anchor', 'axes', 'edge'):
            self.assertEqual(rail[key], access[key])
        for key in ('L', 'B', 'S'):
            self.assertEqual(rail['palette'][key], gate['palette'][key])
        self.assertEqual(rail['palette']['P'], 'chisel:glasspane@4')
        tiles = {(x,y,z): c for x,y,z,c in rail['blocks']}
        self.assertEqual(len(tiles), len(rail['blocks']))
        self.assertEqual(Counter(tiles.values()), dict(P=35,L=9,S=1,B=6))
        self.assertEqual({x for x,y,z in tiles}, {23})
        self.assertEqual({z for x,y,z in tiles if y==1}, set(range(-23,21)))
        self.assertEqual({z for (x,y,z),c in tiles.items() if c=='L'},
                         {-23,-17,-11,-5,0,5,10,15,20})
        self.assertEqual({z for x,y,z in tiles if y==2}, {-23,-17,-11,-5,0,15,20})
        self.assertEqual(tiles[23,2,0], 'S')
        for (x,y,z),c in tiles.items():
            if y == 2:
                self.assertEqual(tiles[x,1,z], 'L')
        self.assertEqual(set(map(tuple, rail['crossing'])),
                         {(x,1,z) for x in range(22,25) for z in (21,22)})
        self.assertTrue(tiles.keys().isdisjoint(map(tuple, rail['crossing'])))
        self.assertIn(rail['existingLight'], access['lights']['edge'])
        self.assertNotIn(tuple(rail['existingLight']), tiles)
        self.assertEqual(rail['walkEast'],22)
        self.assertEqual(set(map(int, rail['lightBySouth'])), set(range(-23,21)))
        self.assertGreaterEqual(min(rail['lightBySouth'].values()),8)
        self.assertEqual(sorted(rail['removedTorches']), [[23,1,-6],[23,1,1]])
        self.assertFalse(rail['covers'] or rail['facades'])
        self.assertFalse(ET.parse(root/'east-rail.svg').findall('.//{*}image'))
