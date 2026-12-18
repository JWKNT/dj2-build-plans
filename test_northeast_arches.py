"""Fit and sight lines for the four openings behind the drives."""
import json
import unittest
from collections import Counter
from pathlib import Path

base = Path(__file__).parent / "me-hub"


def source(name):
    return json.loads((base / (name + ".json")).read_text())


class NortheastArches(unittest.TestCase):
    def setUp(self):
        self.plan = source('northeast-arches')
        self.tiles = {(x,y,z):k for x,y,z,k,name in self.plan['blocks']}

    def test_storage_emblem(self):
        data = source('storage-emblem')
        base_tiles = {(x,y,z): c for x,y,z,c,_ in data['blocks']}
        self.assertEqual(set(base_tiles), {(x,y,-15) for x in range(4,8) for y in range(1,5)})
        self.assertFalse(set(base_tiles) & (set(self.tiles) | set(map(tuple, self.plan['keep_clear']))))
        self.assertEqual(Counter(base_tiles.values()), {'E':8, 'S':4, 'C':4})
        self.assertEqual(base_tiles, {(11-x,y,z):c for (x,y,z),c in base_tiles.items()})
        drawing = data['inlay']
        self.assertEqual(drawing['lamps'], [[-4,3,-19],[4,3,-19]])
        for grid, size, fill, count in [(drawing['screen'],32,'L',128),(drawing['lamp'],16,'E',64)]:
            self.assertEqual(len(grid),size)
            self.assertTrue(all(len(r)==size and set(r)<=set('EL') and r==r[::-1] for r in grid))
            self.assertEqual(''.join(grid).count(fill),count)
        light = data['verified']['aisle']['foot_light']
        self.assertEqual(list(map(len,light)),[6,6,6])
        self.assertGreaterEqual(min(map(min,light)),8)
        self.assertTrue((base / 'storage-emblem.nbt').is_file())
        self.assertTrue((base / 'storage-emblem.svg').is_file())

    def test_reflection(self):
        self.assertEqual(len(self.tiles),36)
        self.assertEqual(Counter(self.tiles.values()),self.plan['counts'])
        self.assertEqual(self.tiles,{(-z,y,-x):k for (x,y,z),k in self.tiles.items()})
        self.assertEqual(sum(k=='L' for k in self.tiles.values()),6)

    def test_sight_lines(self):
        hall = source('plan')
        self.assertEqual(hall['anchor'],self.plan['anchor'])
        self.assertEqual(hall['axes'],self.plan['axes'])
        frame = {tuple(row[:3]) for row in hall['blocks']}
        opening = set(map(tuple,self.plan['keep_clear']))
        self.assertEqual(len(opening),64)
        self.assertTrue(opening.isdisjoint(self.tiles))
        self.assertTrue(frame.isdisjoint(opening | self.tiles.keys()))
        for span in self.plan['bays']:
            for x,z in span['columns']:
                self.assertTrue({(x,1,z),(x,7,z)} <= frame)
                self.assertTrue({(x,3,z),(x,4,z)} <= opening)
                self.assertTrue({(x,h,z) for h in range(2,7)} <= opening | self.tiles.keys())

    def test_walk(self):
        from math import dist
        v = self.plan['verified']
        self.assertEqual(self.plan['status'], 'Built')
        self.assertEqual(v['installed'], len(self.tiles))
        self.assertEqual(v['open'], len(self.plan['keep_clear']))
        self.assertEqual(v['frame'], 5*7 + 2*20)
        walk = v['aisle']
        self.assertEqual(len(walk),19)
        self.assertTrue(all(dist(a[:3], b[:3]) == 1 for a,b in zip(walk,walk[1:])))
        self.assertGreaterEqual(min(pos[-1] for pos in walk),8)
        for x,y,z,light in walk:
            self.assertNotIn((x,y,z), self.tiles)
            self.assertNotIn((x,y+1,z), self.tiles)

    def test_drawing(self):
        from xml.etree import ElementTree as ET
        svg = ET.parse(base/'northeast-arches.svg')
        ns = '{http://www.w3.org/2000/svg}'
        labels = {t.text for t in svg.iter(ns+'text')}
        for bay in self.plan['bays']:
            self.assertIn(bay['name'].upper(),labels)
        lamps = [(float(p.attrib['d'].split()[0][1:]),float(p.attrib['d'].split()[1].split('l')[0]))
                 for p in svg.iter(ns+'path')]
        self.assertEqual(sum(y > 440 for x,y in lamps),1)  # legend
        for plan_view in (True,False):
            self.assertEqual(sum(y < 440 and (x > 830) == plan_view for x,y in lamps),6)
        self.assertIn('northeast-arches.svg', (base/'README.md').read_text())
