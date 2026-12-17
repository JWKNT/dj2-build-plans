"""Crate counts, grid orientation and access across both sides of the south gate."""
import json
import unittest
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

root = Path(__file__).parent
hub = root/'me-hub'

class CrateSigns(unittest.TestCase):
    def setUp(self):
        self.p = json.loads((hub/'crate-signs.json').read_text())
        self.wall = json.loads((root/'aster-south-landing'/'storage.json').read_text())
        self.fit = json.loads((hub/'fit-out.json').read_text())

    def test_stock_and_alignment(self):
        self.assertEqual(self.p['anchor'], self.wall['anchor'])
        self.assertEqual(self.p['anchor'], self.fit['anchor'])
        self.assertEqual(self.p['crate'], self.wall['block'])
        ports = self.fit['zones']['Early crates']['ports']
        existing = [s[k] for s in self.wall['stacks'] for k in ('lower','upper') if k in s]
        moves = self.p['relocate']
        self.assertCountEqual([m['source'] for m in moves],[s['inlay'] for s in self.wall['stacks'] if 'inlay' in s])
        self.assertCountEqual([m['target'] for m in moves], ports.values())
        self.assertEqual(len(set(map(tuple,existing+list(ports.values())))),8)
        self.assertEqual(self.p['crate_slots'],117)
        self.assertEqual(ports,{'parts':[7,1,9],'blocks':[8,1,9]})

    def test_panels(self):
        recovered = Counter()
        placed = Counter()
        tiles = set()
        for panel in self.p['panels']:
            x,h,z = panel['at']
            self.assertEqual(h,2)
            self.assertEqual((panel['face'],panel['depth']), ('north',0) if z==9 else ('south',15))
            self.assertEqual(len(panel['rows']),16)
            self.assertTrue(all(len(r)==16 for r in panel['rows']))
            self.assertEqual(Counter(''.join(panel['rows'])), {panel['blank']:192,panel['ink']:64})
            recovered[panel['blank']] += 64
            placed[panel['ink']] += 64
            tiles.add((x,z))
        self.assertEqual(tiles,{(2,20),(5,20),(7,9),(8,9)})
        self.assertEqual(recovered,placed)
        self.assertEqual(placed,{'L':128,'E':128})
        svg = ElementTree.parse(hub/'crate-signs.svg')
        self.assertEqual(len(list(svg.iter('{http://www.w3.org/2000/svg}rect'))),1025)

    def test_crafting_access(self):
        path = self.p['verified']['walk']
        self.assertEqual({(x,h,z)for x,h,z,l in path},{(x,1,z)for x in range(4,12)for z in [7,8]})
        self.assertGreaterEqual(min(r[-1] for r in path),8)
