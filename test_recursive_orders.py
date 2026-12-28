from collections import Counter
import json
from pathlib import Path
import unittest


class RecursiveOrders(unittest.TestCase):
    def test_receipts_balance(self):
        root = Path(__file__).parent / "aster-drive-bank"
        bay = json.loads((root / "autocrafting.json").read_text())
        records = json.loads((root / "recursive-orders.json").read_text())
        rules = records["recipes"]
        for row in bay["patterns"]:
            if row["result"] in rules:
                rule = rules[row["result"]]
                self.assertEqual(row["count"], rule["yieldPerOperation"])
                inputs = Counter(x for x in row["grid"] if x)
                self.assertEqual(inputs, rule["ingredients"])
        self.assertEqual(sorted(r["bytes"] for r in records["receipts"]), [339,385,408,502])
        for receipt in records["receipts"]:
            self.assertLessEqual(receipt["bytes"], bay["cpuBytes"])
            self.assertEqual(receipt["count"], receipt["received"])
            required = Counter({receipt["item"]: receipt["received"]})
            jobs = receipt["jobs"]
            for product, units in jobs.items():
                recipe = rules[product]
                runs, spare = divmod(units, recipe["yieldPerOperation"])
                self.assertEqual(spare, 0)
                self.assertGreater(runs, 0)
                for material, n in recipe["ingredients"].items():
                    required[material] += n * runs
            supplied = Counter(receipt["withdrawals"]) + Counter(jobs)
            self.assertEqual(supplied, required + Counter(receipt["remainder"]))
            self.assertEqual(receipt["remainder"], {})

    def test_expansion(self):
        root = Path(__file__).parent / "aster-drive-bank"
        bay = json.loads((root / "autocrafting.json").read_text())
        card = bay["patternExpansion"]
        self.assertEqual((card["slot"], card["enabled"], card["extraChannels"]), (0, 18, 0))
        self.assertLessEqual(len(bay["patterns"]), card["enabled"])
        blank = bay["patterns"][7]["result"]
        interface = bay["patterns"][0]["result"]
        steel = "thermalfoundation:material@160"
        self.assertEqual(card["grid"], [
            blank, steel, None,
            interface, "appliedenergistics2:material@28", steel,
            blank, steel, None,
        ])

    def test_laser_return(self):
        root = Path(__file__).parent / "foundry-service-walk" / "lantern-viaduct"
        lane = json.loads((root / "laser-return.json").read_text())
        laser = json.loads((root / "laser-machines.json").read_text())
        self.assertEqual(lane["anchor"], laser["anchor"])
        self.assertEqual(lane["axes"], laser["axes"])
        self.assertFalse(lane["lensAccessOnTop"])
        self.assertEqual(lane["trial"]["lensesBefore"], len(laser["lenses"]))
        self.assertEqual(lane["trial"]["lensesAfter"], len(laser["lenses"]))
        self.assertEqual(lane["trial"]["depth"], laser["depth"])
        path = lane["itemConduits"]
        x, y, z = next(row[:3] for row in laser["blocks"] if row[3] == "A")
        self.assertEqual(path[0], [x, y+1, z])
        self.assertEqual(len(path), len(set(map(tuple, path))))
        self.assertIn(lane["join"], path)
        for a, b in list(zip(path, path[1:])) + [(lane["join"], lane["e62Return"])]:
            self.assertEqual(sum(abs(i-j) for i, j in zip(a,b)), 1)
