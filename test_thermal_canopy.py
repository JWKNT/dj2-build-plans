from collections import Counter
import json
from pathlib import Path
import unittest
from xml.etree import ElementTree


class Canopy(unittest.TestCase):
    room = Path(__file__).parent / "hub-service-walk" / "thermal"
    spec = json.loads((room / "canopy.json").read_text())
    frame = json.loads((room / spec["applyAfter"]).read_text())
    inset = {tuple(row[:3]): row[3] for row in spec["blocks"]}

    def test_complete_plane(self):
        self.assertEqual(self.spec["origin"], [9, -1, 7])
        self.assertEqual(self.spec["size"], [9, 1, 11])
        self.assertEqual(len(self.inset), len(self.spec["blocks"]))
        self.assertEqual(set(self.inset), {(x, -1, z) for x in range(9, 18)
                                           for z in range(7, 18)})
        self.assertTrue(set(self.inset).isdisjoint(tuple(row[:3]) for row in self.frame["blocks"]))
        self.assertEqual(self.spec["palette"], self.frame["palette"])
        self.assertEqual(self.spec["anchor"], self.frame["anchor"])
        self.assertEqual(Counter(self.inset.values()), self.spec["counts"])

    def test_diamond(self):
        for (x, h, z), block in self.inset.items():
            self.assertEqual(block, self.inset[26 - x, h, z])
            self.assertEqual(block, self.inset[x, h, 24 - z])
        lamps = {q for q, code in self.inset.items() if code == "L"}
        self.assertEqual(lamps, {(13, -1, 12)} | {(x, -1, z) for x in (11, 15) for z in (9, 15)})

    def test_structure_and_key(self):
        self.assertEqual((self.room / self.spec["structure"]).read_bytes()[:2], b"\x1f\x8b")
        ElementTree.parse(self.room / "canopy.svg")
