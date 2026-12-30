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
        self.assertEqual([p["slot"] for p in s["process"]], list(range(1, 17)))
        self.assertEqual([p["make"] for p in s["process"]], [1, 4, 6, 4, 1, 1, 2, 12, 12, 1, 4, 1, 2, 2, 1, 4])
        self.assertEqual(len(set(p["output"] for p in s["process"])), 16)
        for p in s["process"]:
            self.assertEqual(self.book["recipes"][p["output"]], {
                "yieldPerOperation": p["make"], "ingredients": {p["input"]: 1}})
        # A Compacting Drawer lists one material twice. Splitting its blocks by pattern counts the stock twice.
        for block, piece in (("minecraft:glowstone@0", "minecraft:glowstone_dust@0"),
                             ("minecraft:redstone_block@0", "minecraft:redstone@0"),
                             ("minecraft:iron_block@0", "minecraft:iron_ingot@0"),
                             ("thermalfoundation:storage_alloy@0", "thermalfoundation:material@160")):
            for shelf in ("recipes", "fallbackRecipes"):
                self.assertNotIn(block, self.book[shelf].get(piece, {}).get("ingredients", {}))
        svg = ElementTree.parse(self.root / "enrichment.svg")
        labels = [node.text for node in svg.iter() if node.tag.endswith("}text")]
        self.assertEqual(labels.count("Free"), 2)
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

    def test_crusher_and_seed_tags(self):
        station = json.loads((self.root / "crusher.json").read_text())
        self.assertEqual(station["enabled"], 18)
        self.assertEqual(station["upgrades"], [{"socket": 1, "item": "appliedenergistics2:material@58"}])
        self.assertEqual([r["slot"] for r in station["process"]], list(range(1, 13)))
        for r in station["process"]:
            # Basalz Powder comes from obsidian first. The rod recipe here is the spare.
            shelf = "fallbackRecipes" if r["output"] in self.book["fallbackRecipes"] else "recipes"
            self.assertEqual(self.book[shelf][r["output"]], {
                "yieldPerOperation": r["make"], "ingredients": {r["input"]: r["take"]}})
        for entry, meta in zip(station["process"][7:9], (2050, 2052)):
            self.assertEqual(entry["input"], f"thermalfoundation:material@{meta}")
            self.assertEqual(entry["output"], f"thermalfoundation:material@{meta+1}")
            self.assertEqual((entry["take"], entry["make"]), (1, 4))
            self.assertEqual(entry["trial"]["after"] - entry["trial"]["before"], 4)
        dust = station["process"][9]
        self.assertEqual((dust["input"], dust["output"]), ("mekanism:ingot@1", "mekanism:dust@2"))
        self.assertIn(dust["output"], self.book["recipes"]["mekanism:speedupgrade@0"]["ingredients"])
        last = station["process"][6]
        self.assertEqual((last["input"], last["output"]), ("minecraft:coal@1", "thermalfoundation:material@769"))
        bay = json.loads((self.root / "autocrafting.json").read_text())
        grid = bay["patterns"][34]
        process = self.station["process"][11]
        self.assertEqual(grid["result"], "appliedenergistics2:crystal_seed@1200")
        self.assertEqual(grid["result"], process["input"])
        self.assertEqual(grid["count"], 2)
        self.assertEqual(grid["outputForgeCaps"], {"progress": 1200})
        self.assertEqual(process["inputForgeCaps"], grid["outputForgeCaps"])
        self.assertEqual(grid["grid"], ["minecraft:sand@0", "appliedenergistics2:material@8"] + [None] * 7)

    def test_two_station_jobs(self):
        jobs = self.book["receipts"]
        pure = "appliedenergistics2:material@12"
        result, = [r for r in jobs if r["item"] == pure and r["bytes"] == 39]
        self.assertEqual(result["withdrawals"], {"minecraft:sand@0": 1, "appliedenergistics2:material@7": 1})
        self.assertEqual(result["jobs"], {pure: 2, "appliedenergistics2:material@8": 1,
                                         "appliedenergistics2:crystal_seed@1200": 2})
        self.assertEqual(result["received"], 2)
        charcoal, = [r for r in jobs if r["item"] == "thermalfoundation:material@769" and r["bytes"] == 20]
        self.assertEqual(charcoal["withdrawals"], {"minecraft:coal@1": 2})
        self.assertEqual(charcoal["received"], 2)

    def test_last_slot_fiber(self):
        bay = json.loads((self.root / "autocrafting.json").read_text())
        slot = bay["patterns"][35]
        fiber = "appliedenergistics2:part@140"
        glass = "minecraft:glass@0"
        ore = "appliedenergistics2:quartz_ore@0"
        dust = "appliedenergistics2:material@2"
        crystal = "appliedenergistics2:material@0"
        self.assertEqual((slot["result"], slot["count"]), (fiber, 2))
        self.assertEqual(slot["grid"], [glass]*3 + [dust]*3 + [glass]*3)
        run, = [row for row in self.book["receipts"] if row["item"] == fiber and row["bytes"] == 101]
        self.assertEqual(run["withdrawals"], {glass: 12, crystal: 2, ore: 1})
        self.assertEqual(run["jobs"], {crystal: 4, dust: 6, fiber: 4})
        self.assertEqual((run["received"], run["remainder"]), (4, {}))

    def test_cable_uses_both_interfaces(self):
        records = self.book["receipts"]
        key = "appliedenergistics2:part@16"
        job, = [r for r in records if r["item"] == key and r["bytes"] == 173]
        self.assertEqual(job["received"], 12)
        self.assertEqual(job["jobs"], {
            key: 12, "appliedenergistics2:material@12": 4,
            "appliedenergistics2:crystal_seed@1200": 4, "appliedenergistics2:material@8": 2,
            "appliedenergistics2:part@140": 2, "appliedenergistics2:material@2": 3,
            "appliedenergistics2:material@0": 4})
        self.assertEqual(job["remainder"], {"appliedenergistics2:material@0": 2})

    def test_smart_cable(self):
        bay = json.loads((self.root / "autocrafting.json").read_text())
        slots = bay["north"]["patterns"]
        names = ["appliedenergistics2:part@" + str(m) for m in (16,36,56)]
        self.assertEqual([s["result"] for s in slots[:3]], names)
        self.assertEqual([s["slot"] for s in slots[:3]], [0,1,2])
        self.assertEqual(slots[1]["grid"], ["minecraft:wool@0",names[0]]+[None]*7)
        self.assertEqual(slots[2]["grid"], [names[1],"minecraft:redstone@0","minecraft:glowstone_dust@0"]+[None]*6)
        job, = [r for r in self.book["receipts"] if r["item"] == names[2] and r["bytes"] == 88]
        self.assertEqual(job["received"],4)
        self.assertEqual(job["jobs"],{names[1]:4,names[2]:4})
        self.assertEqual(job["withdrawals"],{names[0]:4,"minecraft:wool@0":4,"minecraft:glowstone_dust@0":4,"minecraft:redstone@0":4})
        labels = [t.text for t in ElementTree.parse(self.root / "bay.svg").findall(".//{*}text")]
        self.assertIn(f"NORTH INTERFACE     /     {len(slots)} OF {bay['north']['enabled']}", labels)
        self.assertIn(f"BRANCH BUDGET     /     {max(bay['branchLoadsBefore'])+bay['requestedChannels']} OF 8", labels)

    def test_two_tables(self):
        bay = json.loads((self.root / "autocrafting.json").read_text())
        pick, axe, base, table = bay["north"]["patterns"][3:7]
        self.assertEqual([s["slot"] for s in (pick,axe,base,table)], [3,4,5,6])
        self.assertEqual(table["grid"], [pick["result"],axe["result"],None,
                                          base["result"],base["result"],None,None,None,None])
        self.assertEqual(base["grid"], ["minecraft:planks@2"]*2+[None]+["minecraft:log@2"]*2+[None]*4)
        job, = [r for r in self.book["receipts"] if r["item"] == "minecraft:crafting_table@0"]
        self.assertEqual(job["received"],2)
        for k, n in (("minecraft:stone_pickaxe@0",2), ("minecraft:stone_axe@0",2), ("contenttweaker:crafting_base@0",4)):
            self.assertEqual(job["jobs"][k],n)
            self.assertNotIn(k,job["withdrawals"])

    def test_red_alloy(self):
        bay = json.loads((self.root / "autocrafting.json").read_text())
        compound = "projectred-core:resource_item@251"
        result = "projectred-core:resource_item@103"
        row = bay["north"]["patterns"][7]
        self.assertEqual((row["result"],row["slot"]),(compound,7))
        dust, iron = "minecraft:redstone@0", "minecraft:iron_ingot@0"
        self.assertEqual(row["grid"], [dust]*4 + [iron] + [dust]*4)
        self.assertEqual(self.book["recipes"][result], {"ingredients":{compound:1},"yieldPerOperation":1})
        job, = [r for r in self.book["receipts"] if r["item"] == result and r["bytes"] == 54]
        self.assertEqual(job["jobs"], {result:2,compound:2})
        self.assertEqual(job["withdrawals"], {iron:2,dust:16})
        self.assertEqual(job["received"],2)
