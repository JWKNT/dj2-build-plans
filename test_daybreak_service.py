import json
import unittest
from collections import Counter
from pathlib import Path


class ServiceDeck(unittest.TestCase):
    root = Path(__file__).parent / "hub-service-walk" / "thermal"

    def setUp(self):
        self.plan = json.loads((self.root / "service.json").read_text())
        self.blocks = {(x,y,z): code for x,y,z,code,_ in self.plan["blocks"]}

    def test_materials(self):
        self.assertEqual(len(self.blocks), len(self.plan["blocks"]))
        self.assertEqual(Counter(self.blocks.values()), dict(G=62, N=12, S=1, R=25, L=5, H=1))
        self.assertEqual(self.plan["bounds"], [[8,-13,6],[18,-7,11]])
        self.assertTrue((self.root / self.plan['structure']).is_file())

    def test_floor_and_edges(self):
        for x in range(8,19):
            for z in range(6,12):
                self.assertIn(self.blocks[x,-13,z], "GNS")
                if x in (8,18) or z in (6,11):
                    self.assertIn(self.blocks[x,-12,z],"GR")
                elif (x,z)!=(17,10):
                    for y in (-12,-11):
                        self.assertNotIn((x,y,z), self.blocks)

    def test_ladder(self):
        b = self.blocks
        self.assertEqual(b[17,-13,10], "S")
        self.assertEqual(b[17,-7,10], "H")
        for y in range(-12,-7):
            self.assertEqual(b[17,y,10], "L")
            self.assertEqual(b[18,y,10], "G")
        self.assertEqual(self.plan["palette"]["H"][2],dict(facing="west",half="top",open="false"))
        self.assertEqual(self.plan["palette"]["L"][2],dict(facing="west"))

    def test_restocker_clearance(self):
        feed = json.loads((self.root / "meter.json").read_text())
        cells = {tuple(row[:3]) for group in ('cable','panel','remove') for row in feed[group]}
        self.assertFalse(cells.intersection(self.blocks))
