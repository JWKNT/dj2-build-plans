import json
from pathlib import Path
from unittest import TestCase


class HarvestCollection(TestCase):
    def setUp(self):
        path = Path(__file__).parent / "hub-service-walk/farming/collector.json"
        self.plan = json.loads(path.read_text())
        self.hopper = self.plan["place"][0]

    def test_outlet_and_mount(self):
        parts = {tuple(p["at"]): p["id"] for p in self.plan["preserve"]}
        x, y, z = self.hopper["at"]
        self.assertNotIn((x, y, z), parts)
        self.assertEqual(self.hopper["itemOutput"], "east")
        self.assertEqual(self.plan["isolate"], {"duct": [x, y, z-1], "face": "south"})
        bridge = {tuple(p["at"]): p["id"] for p in self.plan["place"][1:]}
        self.assertEqual(bridge[x+1,y,z], "storagedrawers:controllerslave@0")
        for i in (1, 2):
            self.assertEqual(bridge[x+1,y,z-i], "storagedrawers:customtrim@0")
        self.assertEqual(parts[x+1,y,z-3], "storagedrawers:basicdrawers@0")
        self.assertFalse(set(parts).intersection(bridge))
        self.assertEqual(parts[x, y+1, z], "minecraft:sandstone@0")
        for dz in (1, 2):
            self.assertEqual(parts[x, y, z-dz], "thermaldynamics:duct_32@0")
        self.assertEqual(parts[x, y, z-3], "storagedrawers:controller@2")

    def test_coverage(self):
        upgrades = self.hopper["upgrades"]["mob_grinding_utils:absorption_upgrade@0"]
        r = 3 + upgrades
        self.assertEqual(r, self.plan["radius"])
        center = [a+b for a, b in zip(self.hopper["at"], self.hopper["offset"])]
        self.assertEqual(self.plan["targetBlocks"], [[v+d for v in center] for d in (-r, r)])
        lo, hi = self.plan["bed"]
        field = [(x, 0, z) for x in range(lo[0], hi[0]+1) for z in range(lo[2], hi[2]+1)]
        self.assertEqual(len(field), 240)
        self.assertEqual(max(abs(a-b) for p in field for a, b in zip(p, center)), r)
        for z in self.plan["rootsRows"]:
            for x in range(16):
                self.assertLessEqual(max(abs(a-b) for a, b in zip((x,0,z), center)), r)

    def test_six_crafts(self):
        self.assertEqual(self.plan["partsForUpgrades"], {
            "projectred-core:resource_item@103": 24,
            "contenttweaker:mobgrindium_ingot@0": 24,
            "minecraft:ender_pearl@0": 24,
        })

    def test_pair(self):
        path = Path(__file__).parent / "hub-service-walk/farming/east.json"
        east = json.loads(path.read_text())
        pos = east["installed"]
        self.assertEqual(pos["birch 1x2 facing west"], [-1, 0, 0])
        self.assertEqual(east["station"]["west"], "PUSH")
        crops = set(map(tuple, east["crops"]))
        self.assertEqual(len(crops), 18)
        self.assertFalse(crops.intersection(map(tuple, pos.values())))
        self.assertLessEqual(max(abs(n) for p in crops for n in p), east["station"]["radius"])

    def test_east_feeder(self):
        path = Path(__file__).parent / "hub-service-walk/farming/east.json"
        plan = json.loads(path.read_text())
        pos = plan["installed"]
        x, y, z = pos["sprinkler"]
        self.assertEqual(pos["hopper facing west"], [x+1, y, z])
        self.assertEqual(pos["small storage crate"], [x+1, y+1, z])
        self.assertEqual(pos["reservoir"], [x+1, y-1, z])
        self.assertEqual(len(set(map(tuple, pos.values()))), len(pos))
        data = plan["fertilizer"]
        self.assertEqual(data["added"], 320 * 6)
        self.assertEqual(data["slots"], [117, 5, 9])
        self.assertEqual(data["block"], "actuallyadditions:block_giant_chest@0")
        self.assertEqual([v["added"] for v in data["batches"]], [640] * 3)
        self.assertEqual(data["batches"][0]["before"], data["before"])
        self.assertEqual(data["batches"][-1]["after"], data["after"])
        self.assertGreaterEqual(sum(data["after"]), 24*120)
        for row in data["batches"]:
            self.assertEqual(row["after"][1:], [320, 576])
            self.assertLess(row["atSeconds"], row["endSeconds"])
            delta = sum(row["before"]) + row["added"] - sum(row["after"])
            self.assertAlmostEqual(delta, (row["endSeconds"]-row["atSeconds"])/30, delta=1.5)
        for key in ["before", "after"]:
            for quantity, slots in zip(data[key], data["slots"]):
                self.assertTrue(0 <= quantity <= 64*slots)
        used = sum(data["before"]) + data["added"] - sum(data["after"])
        expected = data["sampleSeconds"] * 20 / data["configuredTicksPerItem"]
        self.assertAlmostEqual(used, expected, delta=1.5)

    def test_fermenter_feed(self):
        feed = self.plan["fruitFeed"]
        x, y, z = feed["at"]
        self.assertEqual(feed["source"], [x, y, z-1])
        self.assertEqual(feed["join"], [x, y, z+1])
        self.assertEqual(self.plan["isolate"]["duct"], [x-1, y+1, z+1])
        self.assertEqual(feed["servo"]["face"], "north")
        self.assertEqual(feed["servo"]["allow"], ["mysticalworld:aubergine@0"])
        self.assertEqual(feed["servo"]["id"], "thermaldynamics:servo@1")
        self.assertEqual(feed["servo"]["batch"], 16)
        trial = feed["burnTest"]
        self.assertEqual(trial["servo"], "thermaldynamics:servo@0")
        self.assertTrue(trial["seedRefilledDuringBurn"])
        self.assertGreater(min(trial["steadyFruit"]), trial["previousFinalFruit"])
        self.assertEqual(feed["servo"]["redstone"], "ignored")
        self.assertEqual(feed["destination"], "Fermenter")
