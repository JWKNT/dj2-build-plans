from collections import Counter, deque
from pathlib import Path
from unittest import TestCase
import json
from xml.etree import ElementTree

ROOT = Path(__file__).parent / 'hub-service-walk/farming'


def load(name):
    return json.loads((ROOT / (name + '.json')).read_text())


class AcaciaRoute(TestCase):
    def test_drawer(self):
        feed = load('timber-feed')
        x, y, z = feed['gathererBranch'][-1]
        sap = feed['saplings']
        self.assertEqual(feed['gatherer']['at'], [x, y, z+1])
        self.assertEqual(sap['at'], [x+1, y, z])
        self.assertEqual(sap['front'], 'south')
        self.assertEqual(sap['channel'], load('terrace-returns')['channel'])
        self.assertEqual((sap['sowerPriority'], sap['drawerPriority']), (0, -1))
        self.assertEqual(sap['lock'], 'minecraft:sapling@4')
        self.assertEqual(sap['wood'], 'birch')
        self.assertEqual(sap['capacity'], 2048)
        self.assertTrue(sap['void'])
        self.assertEqual(feed['connector']['at'], [x+1, y-2, z+1])
        trial = sap['trial']
        self.assertEqual(trial['prime'] + trial['surplus'], trial['stored'])
        self.assertEqual(trial['planted'], len(feed['planting']))
        ElementTree.parse(ROOT / 'acacia-return.svg')

    def test_walk(self):
        plan = load('acacia-walk')
        feed = load('timber-feed')
        for k in ['origin', 'axes']:
            self.assertEqual(plan[k], feed[k])
        self.assertEqual(plan['bounds'], [[-12, -1, 9], [-9, 0, 29]])
        rows = plan['blocks']
        cells = {tuple(r[:3]): r[3] for r in rows}
        self.assertEqual(len(cells), len(rows))
        self.assertEqual(Counter(cells.values()), dict(B=42,G=42,L=6,D=36))
        self.assertEqual(Counter(cells.values()), plan['counts'])
        deck = {(x,z) for x,y,z in cells if y == -1}
        self.assertEqual(deck, {(x,z) for x in range(-12,-8) for z in range(9,30)})
        lanes = {(x,z) for x in (-11,-10) for z in range(10,30)} | {(-9,10), (-9,11)}
        gates = {(x,z) for x,y,z,k in plan['remove']}
        self.assertEqual(gates, {(-8,10),(-8,11),(-11,30),(-10,30)})
        rail = {(x,z) for (x,y,z), k in cells.items() if y == 0 and k == 'G'}
        self.assertEqual(rail, deck - lanes)
        queue, visited = deque([(-8,10)]), set()
        while queue:
            x,z = queue.popleft()
            if (x,z) in visited:
                continue
            visited.add((x,z))
            for n in ((x-1,z),(x+1,z),(x,z-1),(x,z+1)):
                if n in lanes | gates:
                    queue.append(n)
                elif (x,z) in lanes:
                    self.assertIn(n, rail)
        self.assertEqual(visited, lanes | gates)
        self.assertGreaterEqual(min(plan['walkingLight']), 8)
        chart = ElementTree.parse(ROOT / 'acacia-walk.svg')
        labels = Counter(v.text for v in chart.findall('.//{*}text') if v.text in plan['palette'])
        self.assertEqual(labels, Counter(cells.values()) + Counter(plan['palette'].keys()))
        self.assertTrue((ROOT / 'acacia-walk.nbt').read_bytes().startswith(b'\x1f\x8b'))
