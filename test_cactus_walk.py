from collections import Counter, deque
from pathlib import Path
import json
import unittest


class CactusWalk(unittest.TestCase):
    def setUp(self):
        base = Path(__file__).parent / 'nursery'
        nursery = json.loads((base / 'plan.json').read_text())
        plan = json.loads((base / 'cactus-walk/plan.json').read_text())
        self.assertEqual(plan['anchor'], nursery['anchor'])
        self.g = {(x, y, z): c for x, y, z, c, _ in plan['blocks']}
        self.assertEqual(len(plan['blocks']), len(self.g))
        self.assertEqual(Counter(self.g.values()),
                         dict(C=69, K=45, J=32, G=32, T=11, D=16, S=4))
        self.original = {(x, y, z): c for x, y, z, c, _ in nursery['blocks']}
        self.doors = {(x, 1, 4) for x in (2, 3, 15, 16)}
        self.assertEqual(self.original.keys() & self.g.keys(), self.doors)
        self.assertEqual({tuple(row[:3]) for row in plan['changes']}, self.doors)
        self.assertTrue(all(row[3] == 'V' for row in plan['changes']))
        self.assertEqual(plan['palette']['S']['properties']['facing'], 'south')
        self.assertEqual(plan['palette']['D']['properties']['moisture'], '7')

    def test_continuous_walk(self):
        tiles = {(x,z) for (x,y,z),c in self.g.items()
                 if y == 1 and (x,2,z) not in self.g and c not in ('D','S')}
        self.assertEqual(len(tiles), 92)
        for x,y,z in self.doors:
            self.assertEqual((self.original[x,y,z], self.g[x,y,z]), ('G','S'))
            self.assertIn((x,z+1), tiles)
        visited = set()
        queue = deque([(2,5)])
        while queue:
            x,z = queue.popleft()
            if (x,z) in visited:
                continue
            visited.add((x,z))
            for i,j in [(x-1,z), (x+1,z), (x,z-1), (x,z+1)]:
                if (i,j) in tiles:
                    queue.append((i,j))
                elif (i,1,j) not in self.g:
                    self.assertTrue(8 <= i <= 14 and 5 <= j <= 11)
        self.assertEqual(tiles,visited)
        for x in range(8,15):
            for z in range(12,15):
                self.assertIn((x,z),tiles)

    def test_planting_and_clearance(self):
        beds = {(x,z) for (x,y,z),c in self.g.items() if c == 'D'}
        self.assertEqual(beds, {(x,z) for x in (6,7,15,16) for z in range(7,11)})
        for x,z in beds:
            self.assertNotIn((x,2,z), self.g)
            self.assertLessEqual(min(abs(x-9), abs(x-13)), 3)
        for (x,y,z),c in self.g.items():
            self.assertFalse(8 <= x <= 14 and 5 <= z <= 11)
            if c == 'T':
                self.assertEqual(self.g[x,y-1,z], 'J')
            elif c == 'G':
                self.assertIn(self.g[x,y-1,z], ('K','C'))
