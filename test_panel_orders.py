import json
from pathlib import Path
import runpy
import unittest


class SolarChain(unittest.TestCase):
    folder = Path(__file__).parent / "aster-drive-bank"

    def setUp(self):
        self.db = json.loads((self.folder / "solar-grids.json").read_text())
        self.order = runpy.run_path(str(self.folder / "solar_order.py"))["order"]

    def test_addresses_and_production(self):
        live = json.loads((self.folder / "autocrafting.json").read_text())["north"]["patterns"]
        self.assertEqual(len(self.db["tiers"]), 13)
        known = set()
        for row in self.db["patterns"]:
            self.assertNotIn(row["result"], known)
            self.assertEqual(len(row["grid"]), 9)
            self.assertTrue(all(x in known for x in row["grid"] if x and x.startswith("solarflux:")))
            known.add(row["result"])
            if "northSlot" in row:
                ref = live[row["northSlot"] - 1]
                for key in ("result", "grid", "count"):
                    self.assertEqual(row[key], ref[key])
        self.assertEqual(len(known), 25)

    def test_batches(self):
        for stock, mirrors, mana in [({}, 141, 47), ({"solarflux:solar_panel_4@0": 2}, 108, 36)]:
            plan = self.order(6, 2, stock)
            self.assertEqual(plan["make"]["solarflux:mirror@0"], mirrors)
            self.assertEqual(plan["supply"]["thermalfoundation:material@1028"], mana)
        for i, tier in enumerate(self.db["tiers"], 1):
            result = self.order(i, 1)
            self.assertEqual(result["remaining"][tier["item"]], result["make"][tier["item"]] - 1)
            self.assertFalse(any(k.startswith("solarflux:") for k in result["supply"]))

    def test_live_receipts(self):
        orders = json.loads((self.folder / "recursive-orders.json").read_text())
        tests = [r for r in orders["receipts"] if r["item"].startswith("solarflux:solar_panel_")]
        self.assertTrue({21,220,356,471}.issubset({r["bytes"] for r in tests}))
        for r in tests:
            tier = int(r["item"].split("@")[0].split("_")[-1])
            plan = self.order(tier, r["count"], r["withdrawals"])
            for key, amount in plan["make"].items():
                self.assertEqual(r["jobs"][key], amount)
