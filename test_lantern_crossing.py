"""Apply the crossing to both approach plans in their shared coordinates."""
import json
from collections import Counter
from pathlib import Path
import unittest


def load(key):
    return json.loads((Path(__file__).parent / key / "plan.json").read_text())


def part(plan, code):
    item = plan["palette"][code]
    return item["id"], item["meta"]


class LanternCrossing(unittest.TestCase):
    def setUp(self):
        overlay = load("hub-east-link/lantern-crossing")
        self.overlay = overlay
        self.base = {}
        for plan in (load("hub-east-link"), load("aster-foundry")):
            self.assertEqual(plan["anchor"], overlay["anchor"])
            for x, y, z, c, _ in plan["blocks"]:
                self.base[x, y, z] = part(plan, c)
        self.new = {(x, y, z): c for x, y, z, c, _ in overlay["blocks"]}
        self.assertEqual(len(self.new), len(overlay["blocks"]))
        self.assertFalse(self.new.keys() & self.base.keys())

    def test_old_rails(self):
        lifted = Counter()
        for x, y, z, c, _ in self.overlay["changes"]:
            self.assertEqual(y, 1)
            self.assertEqual(self.base.pop((x, y, z)), part(self.overlay, c))
            lifted[c] += 1
        self.assertEqual(lifted, Counter(E=6, S=4, L=2))
        self.assertEqual(lifted["L"], list(self.new.values()).count("L"))
        merged = set(self.base) | set(self.new)
        for x in range(17, 23):
            for z in range(-4, 5):
                self.assertIn((x, 0, z), merged)
                if abs(z) == 4:
                    self.assertIn((x, 1, z), merged)
                else:
                    for y in range(1, 4):
                        self.assertNotIn((x, y, z), merged)

    def test_arch(self):
        self.assertEqual(len(self.overlay["palette"]), 5)
        self.assertEqual(self.new[20, 8, 0], "A")
        self.assertEqual(self.new[20, 7, 0], "S")
        for (x, y, z), c in self.new.items():
            self.assertGreaterEqual(y, 0)
            self.assertEqual(c, self.new[x, y, -z])
            if y >= 2:
                self.assertEqual(x, 20)
        walk = set(self.new)
        todo = [(20, 8, 0)]
        while todo:
            x, y, z = todo.pop()
            if (x, y, z) in walk:
                walk.remove((x, y, z))
                for step in (-1, 1):
                    todo.extend([(x+step,y,z), (x,y+step,z), (x,y,z+step)])
        self.assertFalse(walk)
