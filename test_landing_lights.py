"""Check the layout, light survey and service clearance together."""
import json
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET


class LandingLights(unittest.TestCase):
    def test_floor(self):
        site = Path(__file__).parent / "hub-service-walk/excavator"
        lamps = json.loads((site / "landing-lights.json").read_text())
        gate = json.loads((site / "lift-gate.json").read_text())
        for field in ("anchor", "axes", "covers", "facades"):
            self.assertEqual(lamps[field], gate[field])
        self.assertEqual(lamps["material"], gate["palette"]["L"])
        floor = set(map(tuple, lamps["floorLights"]))
        clear = set(map(tuple, lamps["removedTorches"]))
        self.assertEqual(len(floor), 12)
        self.assertEqual(len(floor), len(lamps["floorLights"]))
        self.assertNotIn((0, 0, 0), floor)
        self.assertEqual({y for x, y, z in floor}, {0})
        self.assertEqual({(x, 1, z) for x, _, z in floor} - clear, {(0, 1, 19)})
        self.assertIn((0, 1, 21), clear)
        self.assertNotIn((0, 0, 21), floor)
        self.assertIn(tuple(lamps["coalLight"]), floor)
        self.assertTrue(clear.isdisjoint(map(tuple, gate["preserve"])))
        self.assertTrue(clear.isdisjoint(tuple(p[:3]) for p in gate["blocks"]))
        self.assertEqual({z for x, y, z in floor if x == -12}, {3, 9, 15, 21})
        self.assertEqual({x for x, y, z in floor if z == 15}, {-12, -6, 0, 6})
        self.assertGreaterEqual(min(map(int, lamps["lightCounts"])), 8)
        self.assertEqual(sum(lamps["lightCounts"].values()), lamps["clearPositions"])
        self.assertGreater(lamps["clearPositions"], 550)
        graphic = ET.parse(site / "landing-lights.svg")
        tiles = graphic.findall(".//{*}rect[@width='22']")
        self.assertEqual(len(tiles), 625)
        lit = {((int(t.get("x"))-48)//24-12, 0, (int(t.get("y"))-79)//24-3)
               for t in tiles if t.get("fill") == "#ffbf58"}
        self.assertEqual(lit, floor)
