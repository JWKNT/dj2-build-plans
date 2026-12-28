import json
from pathlib import Path
import unittest
from xml.etree import ElementTree

class Enrichment(unittest.TestCase):
    root = Path(__file__).parent / "aster-drive-bank"
    def setUp(self):
        self.station = json.loads((self.root / "enrichment.json").read_text())
        self.book = json.loads((self.root / "recursive-orders.json").read_text())

    def test_slots(self):
        s = self.station
        self.assertEqual((s["slotBase"], s["enabled"], s["access"]), (1, 18, "south"))
        self.assertEqual(s["upgrades"], [{"socket": 1, "item": "appliedenergistics2:material@58"}])
        self.assertEqual([p["slot"] for p in s["process"]], list(range(1, 11)))
        self.assertEqual([p["make"] for p in s["process"]], [1, 4, 6, 4, 1, 1, 2, 12, 12, 1])
        self.assertEqual(len(set(p["output"] for p in s["process"])), 10)
        for p in s["process"]:
            self.assertEqual(self.book["recipes"][p["output"]], {
                "yieldPerOperation": p["make"], "ingredients": {p["input"]: 1}})
        svg = ElementTree.parse(self.root / "enrichment.svg")
        labels = [node.text for node in svg.iter() if node.tag.endswith("}text")]
        self.assertEqual(labels.count("Free"), 8)
        self.assertEqual(labels.count("Pure Certus Quartz Crystal"), 1)

    def test_intermediate_delivery(self):
        m = "appliedenergistics2:material@"
        orders = self.book["receipts"]
        lapis, = [r for r in orders if r["item"] == "minecraft:dye@4" and r["bytes"] == 21]
        self.assertEqual(lapis["withdrawals"], {"minecraft:lapis_ore@0": 1})
        self.assertEqual(lapis["received"], 12)
        job, = [r for r in orders if r["item"] == m + "23" and r["bytes"] == 129]
        self.assertEqual(job["withdrawals"]["appliedenergistics2:quartz_ore@0"], 1)
        self.assertEqual(job["received"], 4)
        self.assertEqual(job["jobs"], {m + k: v for k, v in
                                      [("0", 4), ("10", 2), ("16", 2), ("20", 4), ("23", 4)]})
        self.assertEqual(job["remainder"], {m + "0": 3})
