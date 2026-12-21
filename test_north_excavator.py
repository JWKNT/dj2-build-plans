import json
import math
from pathlib import Path
from unittest import TestCase


class NorthExcavator(TestCase):
    def setUp(self):
        base = Path(__file__).parent / "hub-service-walk/excavator"
        self.iron = json.loads((base / "parts.json").read_text())
        self.coal = json.loads((base / "north.json").read_text())

    def test_turn(self):
        self.assertEqual(self.iron["palette"], self.coal["palette"])
        rotated = {(z, y, -x): k for x, y, z, k in self.iron["blocks"]}
        self.assertEqual(len(rotated), 68)
        self.assertEqual(len(self.coal["blocks"]), 68)
        self.assertEqual(rotated, {(x, y, z): k for x, y, z, k in self.coal["blocks"]})
        self.assertEqual(rotated[tuple(self.coal["hammerBlock"])], "H")
        self.assertEqual(rotated[1, 0, -4], "R")
        for k, (x, y, z) in self.iron["ports"].items():
            self.assertEqual(self.coal["ports"][k], [z, y, -x])
            self.assertNotIn((z, y, -x), rotated)

    def test_power(self):
        relay, tap = self.coal["supplyFromEastUpSouth"]
        self.assertLess(math.dist(relay, tap), 16)
        self.assertEqual(tap, self.coal["ports"]["power"])
        self.assertEqual(self.coal["maxRF"], self.coal["testSeconds"] * 20 * 1024)
        self.assertAlmostEqual(sum(self.coal["mix"].values()), 1.0)
