import json
import unittest
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree


class LanternBalcony(unittest.TestCase):
    def test_walk_and_service_access(self):
        root = Path(__file__).parent
        service = root / 'foundry-service-walk'
        folder = service / 'lantern-balcony'
        old = json.loads((service / 'plan.json').read_text())
        plan = json.loads((folder / 'plan.json').read_text())
        feed = json.loads((root / 'east-machine-gallery/reliquary-feed.json').read_text())
        self.assertEqual(plan['anchor'], old['anchor'])
        previous = {tuple(r[:3]): r[3] for r in old['blocks']}
        cells = {tuple(r[:3]): r[3] for r in plan['blocks']}
        self.assertEqual(len(cells), len(plan['blocks']))
        self.assertEqual(Counter(cells.values()), dict(E=42, S=24, B=8, L=5, G=24))
        self.assertEqual(previous[34, -5, 8], 'L')
        self.assertFalse(set(cells).intersection(previous))
        reserved = {tuple(row[:3]) for row in json.loads((root / 'me-hub/services.json').read_text())['cells']}
        route = set(map(tuple, feed['route']))
        self.assertFalse((reserved | route).intersection(cells))
        lamps = [(x, z) for (x, h, z), key in cells.items() if key == 'L']
        for x in range(26, 43):
            for z in range(9, 13):
                self.assertIn((x, -5, z), cells)
                edge = x in (26, 42) or z == 12 or (z == 9 and abs(x - 34) > 1)
                self.assertEqual((x, -4, z) in cells, edge)
                self.assertLessEqual(min(abs(x-i)+abs(z-j) for i,j in lamps), 4)
                self.assertEqual(cells[x, -5, z], cells[68-x, -5, z])
                self.assertEqual(cells.get((x, -4, z)), cells.get((68-x, -4, z)))
                for h in (-3, -2):
                    self.assertNotIn((x,h,z), cells.keys() | previous.keys() | route)
            if 28 <= x <= 41:
                self.assertIn((x, -1, 10), route)
                self.assertNotIn((x, -4, 11), cells)
        for h in (-5, -4):
            ElementTree.parse(folder / f'layer-{h}.svg')

    def test_access_diagram(self):
        folder = Path(__file__).parent / 'foundry-service-walk/lantern-balcony'
        plan = json.loads((folder / 'plan.json').read_text())
        self.assertEqual(plan['status'], 'Built')
        cells = {tuple(r[:3]): r[3] for r in plan['blocks']}
        floor = {(x, z): code for (x, h, z), code in cells.items()
                 if h == -5 and (x, -4, z) not in cells}
        diagram = ElementTree.parse(folder / 'access.svg')
        readings = {(int(t.get('x')), int(t.get('y'))): int(t.text)
                    for t in diagram.iter('{http://www.w3.org/2000/svg}text')
                    if t.get('font-size') == '17'}
        self.assertEqual(len(readings), len(floor))
        for (x, z), tile in floor.items():
            light = readings[116 + 44 * (x - 26), 148 + 44 * (z - 5)]
            self.assertIn(light, (12, 13, 14))
            self.assertEqual(light == 14, tile == 'L')
