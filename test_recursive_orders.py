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
        self.assertEqual(sorted(r["bytes"] for r in records["receipts"]), [295,339,385,408,486,494,502,744])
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
            expected = {"thermalfoundation:material@160": 1} if receipt["bytes"] in (295, 486, 494, 744) else {}
            if receipt["bytes"] == 744:
                expected["minecraft:quartz@0"] = 1
            self.assertEqual(receipt["remainder"], expected)

    def test_second_cpu(self):
        root = Path(__file__).parent
        west = json.loads((root / 'me-hub/southwest-workshop/west-feed.json').read_text())
        cpu = west['cpu']
        def touches(p):
            return sum(abs(i-j) for i,j in zip(cpu['at'],p)) == 1
        self.assertEqual([p for p in west['path'] if touches(p)], [cpu['tap']])
        self.assertNotIn(cpu['at'], west['path'])
        self.assertEqual(cpu['mount'], [cpu['at'][0],cpu['at'][1]+1,cpu['at'][2]])
        self.assertEqual((cpu['channels'],cpu['extraCable'],cpu['bytes']),(1,0,1024))
        data = json.loads((root / 'aster-drive-bank/autocrafting.json').read_text())
        part, unit, storage, polished = data['patterns'][12:16]
        self.assertEqual(storage['result'], cpu['item'])
        for component in (unit,part):
            self.assertEqual(storage['grid'].count(component['result']), 1)
        self.assertEqual(part['grid'].count('appliedenergistics2:material@10'), 4)
        self.assertEqual(polished['grid'][4], 'contenttweaker:gp_powder@0')
        self.assertEqual(polished['grid'].count('minecraft:stone@0'), 8)
        self.assertEqual(polished['count'],4)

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

    def test_frame_order(self):
        root = Path(__file__).parent / "aster-drive-bank"
        bay = json.loads((root / "autocrafting.json").read_text())
        order = bay["frameTrial"]
        self.assertTrue(order["spareCasingRestored"])
        self.assertEqual(order["received"], 1)
        self.assertEqual(order["item"], "thermalexpansion:frame@0")
        self.assertLessEqual(order["bytes"], bay["cpuBytes"])
        plate = "thermalfoundation:material@352"
        steel = "thermalfoundation:material@160"
        patterns = bay["patterns"][9:12]
        case, block, frame = (row["result"] for row in patterns)
        self.assertEqual(order["jobs"], {frame:1, block:1, case:1, plate:1})
        self.assertEqual(order["remainder"], {})
        inputs = Counter(x for row in patterns for x in row["grid"] if x)
        inputs[steel] += 1
        outputs = Counter(order["jobs"])
        self.assertEqual(inputs + Counter({frame:1}), Counter(order["withdrawals"]) + outputs)
        self.assertEqual(order["withdrawals"][plate], 3)
