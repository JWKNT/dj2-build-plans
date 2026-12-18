"""Check both drawings as a single crossing before releasing them."""
from pathlib import Path
import json
import unittest

def read_plan(folder):
    return json.loads((Path(__file__).parent / folder / 'plan.json').read_text())

def neighbors(pos):
    x, z = pos
    return {(x-1,z), (x+1,z), (x,z-1), (x,z+1)}

class WestApproach(unittest.TestCase):
    def setUp(self):
        iris, narrows = map(read_plan, ('aster-iris', 'wheel-narrows'))
        self.assertEqual(iris['anchor'], narrows['anchor'])
        self.assertLessEqual(len({row[3] for row in iris['blocks']}), 5)
        rows = iris['blocks'] + narrows['blocks']
        self.blocks = {(x,y,z):k for x,y,z,k,_ in rows}
        self.assertEqual(len(rows), len(self.blocks))
        self.floor = {(x,z) for x,y,z in self.blocks if y == 0}
        self.walk = {(x,z) for x,z in self.floor if (x,1,z) not in self.blocks}
        self.doors = {(-16,z) for z in range(-2,3)} | {(-40,20),(-39,20)} | {(x,-6) for x in range(-27,-24)}

    def test_closed_edges(self):
        exits = set().union(*(neighbors(q) for q in self.walk)) - self.floor
        self.assertEqual(exits, self.doors)
        for x,y,z in self.blocks:
            if y > 0:
                self.assertIn((x,y-1,z), self.blocks)

    def test_continuous_lanes(self):
        pending = [(-17,0)]
        seen = set()
        while pending:
            q = pending.pop()
            if q not in seen:
                seen.add(q)
                pending.extend((neighbors(q) & self.walk) - seen)
        self.assertEqual(seen, self.walk)
        for x in (-40,-39):
            for z in range(0,20):
                self.assertIn((x,z), self.walk)
        for x in range(-40,-16):
            for z in range(-1,2):
                self.assertIn((x,z), self.walk)

    def test_reach_of_light(self):
        # Check walking distances around solid rails. Verify actual light in game.
        lit = {(x,z) for x,y,z in self.blocks if y == 0 and self.blocks[x,y,z] == 'L'}
        for _ in range(5):
            lit |= set().union(*(neighbors(q) for q in lit)) & self.walk
        self.assertFalse(self.walk - lit)

    def test_west_arch_connects_to_all_five_lanes(self):
        gates = json.loads((Path(__file__).parent / 'me-hub/gates.json').read_text())
        kept = {tuple(row) for row in gates['keep_open']}
        guards = {tuple(row[:3]) for row in gates['installed']}
        for z in range(-2, 3):
            self.assertIn((-16, 1, z), kept)
            self.assertNotIn((-16, 1, z), guards)
            self.assertIn((-17, z), self.walk)
        self.assertTrue(guards.isdisjoint(kept))
