"""Verify the lamp pairs, the lookout opening and measured stair lighting."""
import json
from pathlib import Path
import unittest
from xml.etree import ElementTree

ROOT = Path(__file__).parent / "harbour-stair"


def read(name):
    return json.loads((ROOT / name).read_text())


class HarbourLights(unittest.TestCase):
    def setUp(self):
        self.treads = read("plan.json")
        self.lamps = read("rail-lamps.json")
        self.report = read("rail-check.json")

    def test_rail_plan(self):
        for key in ("axes", "anchor"):
            self.assertEqual(self.treads[key], self.lamps[key])
            self.assertEqual(self.lamps[key], self.report[key])
        for key in ("project", "revision"):
            self.assertEqual(self.lamps[key], self.report[key])
        self.assertEqual(self.lamps["status"], "Built")
        expected = {(-w, w + 1, side) for w in range(3, 60, 4) for side in (-2, 2)}
        self.assertCountEqual(expected, map(tuple, self.report["checked"]))
        self.assertCountEqual([(*pos, "L", "rail") for pos in expected],
                              map(tuple, self.lamps["blocks"]))
        changes = self.lamps["changes"]
        self.assertCountEqual(expected, [(x, y, z) for x, y, z, c, _ in changes if c == "B"])
        torches = {(x, y, z) for x, y, z, c, _ in changes if c == "T"}
        self.assertEqual(len(torches), 58)
        self.assertTrue(all(x + y == 2 and -60 <= x <= -2 and abs(z) == 2
                            for x, y, z in torches))
        self.assertTrue(all((x, y, z) not in torches | expected
                            for x, y, z in [(-34, 35, -2), (-34, 36, -2),
                                            (-1, 3, -2), (-1, 3, 2)]))
        self.assertEqual(self.report["wallTorches"], [])

    def test_light_coverage(self):
        rows = self.report["treadBlockLight"]
        self.assertEqual([row[0] for row in rows], list(range(1, 63)))
        measured = {(-w, w, z): level for w, *levels in rows
                    for z, level in enumerate(levels, start=-1)}
        self.assertCountEqual(measured.keys(), [tuple(r[:3]) for r in self.treads["blocks"]])
        side = self.report["landingBlockLight"]
        self.assertEqual([z for z, level in side], list(range(-2, -9, -1)))
        for value in list(measured.values()) + [n for z, n in side]:
            self.assertTrue(8 <= value <= 15)
        ElementTree.parse(ROOT / "rail-light.svg")
