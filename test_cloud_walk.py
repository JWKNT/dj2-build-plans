"""Check the north turn against the current Foundry landing."""
from collections import Counter
import unittest
from test_lantern_crossing import load, part


class CloudWalk(unittest.TestCase):
    def test_turn(self):
        walk = load("aster-foundry/cloud-walk")
        world = {}
        for name in ("hub-east-link", "aster-foundry", "hub-east-link/lantern-crossing", "aster-foundry/cloud-walk"):
            plan = load(name)
            self.assertEqual(plan["anchor"], walk["anchor"])
            if name.count("/"):
                for x, y, z, c, _ in plan["changes"]:
                    self.assertEqual(world.pop((x, y, z)), part(plan, c))
            for x, y, z, c, _ in plan["blocks"]:
                if name.count("/"):
                    self.assertNotIn((x, y, z), world)
                world[x, y, z] = part(plan, c)
        self.assertEqual(Counter(row[3] for row in walk["changes"]), Counter(L=1, E=2))
        self.assertEqual(Counter(row[3] for row in walk["blocks"]), Counter(H=32, F=31, A=4, L=1))
        self.assertEqual(world[25, 2, -4], part(walk, "L"))
        for north in range(4, 14):
            for east in range(21, 26):
                self.assertIn((east, 0, -north), world)
                if east in (21, 25):
                    self.assertIn((east, 1, -north), world)
                    if north in (7, 11):
                        self.assertEqual(world[east, 1, -north], part(walk, "A"))
                        self.assertEqual(world[east, 2, -north], part(walk, "H"))
                else:
                    for up in (1, 2, 3):
                        self.assertNotIn((east, up, -north), world)
