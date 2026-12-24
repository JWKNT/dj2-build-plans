import json
import unittest
from pathlib import Path

GALLERY = Path(__file__).resolve().parent / "east-machine-gallery"


class SmeltingFactory(unittest.TestCase):
    def setUp(self):
        self.equipment = json.loads((GALLERY / "equipment.json").read_text())
        self.station = self.equipment["stations"][2]

    def test_active_intakes(self):
        for row in self.equipment["stations"]:
            link = row["link"]
            self.assertEqual(link["item"], "enderio:item_item_conduit@0")
            self.assertEqual([link["extract"], link["insert"]], row["conduits"])
            self.assertEqual((link["color"],link["redstone"],link["face"]), ("green","IGNORE","south"))
            self.assertIsNone(link["filter"])
            self.assertEqual(row["power_input"], "down")
        self.assertEqual(self.equipment["jointTrial"]["outputs"], [32,32,32,2])

    def test_signalum_orders(self):
        stations = self.equipment["stations"]
        for each in stations:
            servo = each["prior_servo"]
            self.assertEqual(servo["item"], "thermaldynamics:servo@3")
            self.assertEqual(servo["face"], "south")
            self.assertEqual(servo["redstone"], "ignore")
            self.assertEqual(servo["position"], each["conduits"][0])
            self.assertEqual((servo["maxPerPull"], servo["delayTicks"], servo["speed"]), (64, 10, 2))
            order = each["signalum_trial"]
            self.assertLessEqual(order["count"], servo["maxPerPull"])
            self.assertGreater(order["seconds"], 0)
        red, wheat, bread, glow = [s["signalum_trial"] for s in stations]
        self.assertEqual(red["output"], stations[0]["redstone_trial"]["output"])
        self.assertEqual(wheat["output"], bread["input"])
        self.assertEqual(wheat["count"], bread["count"])
        self.assertEqual(bread["output"], "minecraft:bread@0")
        self.assertEqual(glow["output"], "mekanism:ingot@3")

    def test_crusher_intake(self):
        crusher = self.equipment["stations"][1]
        servo = crusher["prior_servo"]
        self.assertEqual(servo["position"], crusher["conduits"][0])
        self.assertEqual(servo["redstone"], "ignore")
        self.assertEqual(servo["item"], "thermaldynamics:servo@3")
        trial = crusher["transfer_trial"]
        self.assertEqual(trial["ticksPerOperation"], crusher["upgrades"]["ticks"])
        old, new = trial["runs"]
        for key in ("delayTicks", "speed", "maxPerPull"):
            self.assertEqual(new[key], servo[key])
        for run in (old, new):
            times, counts = zip(*run["observations"])
            self.assertEqual(list(times), sorted(set(times)))
            self.assertEqual(list(counts), list(range(1, trial["count"] + 1)))
            self.assertLess(run["empty"], times[0])
        self.assertLess(new["observations"][-1][0], old["observations"][-1][0])

    def test_ports(self):
        station = self.station
        self.assertEqual(station["name"], "Basic Smelting Factory")
        self.assertEqual(station["parallel_slots"], 3)
        self.assertEqual(station["machine"], [74, 1, -6])
        self.assertEqual(station["conduits"][-1], [74, 1, -7])
        self.assertEqual(station["item_faces"][station["item_input"]], "Input")
        self.assertEqual(station["item_faces"]["east"], "Output")
        self.assertTrue(station["auto_eject"])
        self.assertEqual(station["power_input"], "down")
        self.assertEqual(self.equipment["power"]["idle"][2],
                         {"east": 74, "energy": 300000, "capacity": 300000})

    def test_transfer(self):
        trial = self.station["trial"]
        self.assertEqual(trial["input"], "minecraft:sand@0")
        self.assertEqual(trial["output"], "minecraft:glass@0")
        self.assertEqual(sum(trial["batches"]), trial["input_count"])
        self.assertEqual(trial["input_count"], trial["output_count"])
        self.assertTrue(trial["output_recovered"])
        self.assertEqual(self.station["previous_trial"]["name"], "Energized Smelter")
        self.assertIn("12 glass recovered", (GALLERY / "README.md").read_text())

    def test_east_upgrades(self):
        stations = self.equipment["stations"]
        power = self.equipment["power"]["idle"]
        self.assertEqual(len(stations), 4)
        self.assertEqual(len(power), 4)
        base = [20000, 20000, 30000, 80000]
        for i, (row, source) in enumerate(zip(stations, power)):
            with self.subTest(machine=row["name"]):
                self.assertEqual(source["east"], row["machine"][0])
                self.assertEqual(source["energy"], source["capacity"])
                upgrades = row["upgrades"]
                self.assertTrue(0 <= upgrades["speed"] <= upgrades["energy"] <= 8)
                self.assertEqual(upgrades["ticks"], int(200 * 10 ** (-upgrades["speed"] / 8)))
                capacity = base[i] * 10 ** (upgrades["energy"] / 8)
                self.assertAlmostEqual(source["capacity"], capacity, delta=0.01)
        for machine in stations:
            self.assertEqual(machine["upgrades"], {"speed": 8, "energy": 8, "ticks": 20})
        bronze = stations[1]["bronze_trial"]
        self.assertEqual((bronze["input"], bronze["output"], bronze["count"]),
                         ("thermalfoundation:material@163", "thermalfoundation:material@99", 3))
        for sample in (bronze, stations[0]["redstone_trial"]):
            self.assertEqual(sample["upgradedTicks"], 20)
            self.assertGreaterEqual(sample["upgradedSeconds"], sample["count"])
        trial = stations[1]["osmium_trial"]
        self.assertEqual(trial["input"], stations[3]["supply"])
        self.assertEqual(trial["output"], "mekanism:dust@2")
        self.assertEqual(trial["count"], 4)
        self.assertLess(trial["upgradedSeconds"], trial["baselineSeconds"])
        self.assertLess(stations[1]["upgrades"]["ticks"], trial["baselineTicks"])

    def test_redstone_order(self):
        chamber = self.equipment["stations"][0]
        run = chamber["redstone_trial"]
        self.assertEqual(chamber["name"], "Enrichment Chamber")
        self.assertEqual((run["input"], run["output"]),
                         ("minecraft:redstone@0", "mekanism:compressedredstone@0"))
        self.assertEqual(run["count"], 5)
        self.assertLess(chamber["upgrades"]["ticks"], run["baselineTicks"])
        for seconds, ticks in ((run["baselineSeconds"], run["baselineTicks"]),
                               (run["upgradedSeconds"], chamber["upgrades"]["ticks"])):
            self.assertGreaterEqual(seconds * 20, run["count"] * ticks)

    def test_mill_to_bakery(self):
        stations = self.equipment["stations"]
        mill = stations[1]
        bake = mill["bread_trial"]
        factory = stations[bake["bakeAt"] - 1]
        self.assertEqual(mill["name"], "Crusher")
        self.assertEqual(factory["name"], "Basic Smelting Factory")
        self.assertEqual((bake["input"], bake["flour"], bake["output"]),
                         ("minecraft:wheat@0", "natura:materials@2", "minecraft:bread@0"))
        self.assertEqual(bake["count"], 48)
        self.assertGreaterEqual(bake["crushingSeconds"] * 20,
                                bake["count"] * mill["upgrades"]["ticks"])
        self.assertGreaterEqual(bake["bakingSeconds"] * 20 * factory["parallel_slots"],
                                bake["count"] * factory["upgrades"]["ticks"])
        self.assertLess(mill["upgrades"]["ticks"], mill["osmium_trial"]["upgradedTicks"])
