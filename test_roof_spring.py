"""Check the transfer path against the built terrace and furnace plans."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).parent
SPRING = ROOT / "forge-terrace" / "roof-spring"


def read(name):
    return json.loads(name.read_text(encoding="utf8"))


def blocks(name):
    return {tuple(r[:3]): r[3] for r in read(name / "plan.json")["blocks"]}


class RoofSpring(unittest.TestCase):
    def setUp(self):
        self.cells = read(SPRING / "cells.json")
        self.body = blocks(SPRING)

    def test_overlay(self):
        for folder in (ROOT / "stone-line", ROOT / "forge-terrace", SPRING):
            plan = read(folder / "plan.json")
            self.assertEqual(plan["anchor"], self.cells["anchor"])
            self.assertEqual(plan["axes"], self.cells["axes"])
            if folder != SPRING:
                self.assertTrue(self.body.keys().isdisjoint(blocks(folder)))
        self.assertEqual(len(self.body), 18)
        self.assertEqual(list(self.body.values()).count("E"), 13)

    def test_collection(self):
        x, y, z = self.cells["generated_cobble"]
        self.assertEqual(self.cells["feed"], [x, y-1, z])
        self.assertEqual(self.body[x, y-1, z], "H")
        self.assertEqual(self.cells["existing_buffer"], [x+1, y-1, z])
        self.assertEqual(blocks(ROOT / "stone-line")[x+1, y-1, z], "B")
        self.assertEqual(self.cells["east_window"], [x+1, y, z])
        self.assertEqual(read(SPRING / "plan.json")["palette"]["H"]["properties"]["facing"], "east")

    def test_fluid_positions(self):
        x, y, z = self.cells["generated_cobble"]
        self.assertEqual(self.cells["lava"], [x, y, z-1])
        self.assertEqual(self.body[x, y+1, z-1], "W")
        self.assertEqual(self.cells["flow"], [x, y, z+1])
        self.assertEqual(self.cells["drain"], [x, y-1, z+1])
        self.assertEqual(self.body[x, y-2, z+1], "E")
        free = [self.cells[k] for k in ("generated_cobble", "flow", "drain", "lava", "east_window")]
        for position in free + self.cells["pool_sources"]:
            self.assertNotIn(tuple(position), self.body)
