import json
from pathlib import Path
import runpy
import unittest


class SolarChain(unittest.TestCase):
    folder = Path(__file__).parent / "aster-drive-bank"

    def test_eighth_tier_proposal(self):
        from collections import Counter
        p = json.loads((self.folder / "tier-viii-feed.json").read_text())
        roof = json.loads((self.folder / p["route"]).read_text())
        self.assertEqual(p["status"], "proposal")
        route = [part["at"] for part in p["parts"]]
        self.assertEqual(route, roof["conduits"] + [roof["southRow"]["tap"]])
        for a, b in zip([p["receiver"]] + route, route):
            self.assertEqual(sum(abs(i - j) for i, j in zip(a, b)), 1)
        for x, y, z in p["targets"]:
            self.assertIn([x, y - 1, z], route)
        tiers = Counter(part["tier"] for part in p["parts"])
        self.assertEqual(tiers, {0: 20, 2: 3})
        supply, made = Counter(), Counter()
        for recipe in p["recipes"]:
            tier = recipe["tier"]
            self.assertEqual(len(recipe["grid"]), 9)
            runs = recipe["operations"]
            for key in recipe["grid"]:
                if key == "mekanism:transmitter@0":
                    self.assertEqual(recipe["previousTier"], tier - 1)
                    made[tier - 1] -= runs
                else:
                    supply[key] += runs
            made[tier] += recipe["count"] * runs
        self.assertEqual(dict(supply), p["stock"])
        self.assertEqual(supply["projectred-core:resource_item@103"], 6)
        self.assertEqual(supply["mekanism:reinforcedalloy@0"], 2)
        self.assertEqual(made, tiers + Counter({0: 1}))
        capacity = sum(p["bufferJ"][i] * n for i, n in tiers.items())
        self.assertEqual(p["totalBufferFE"], capacity * p["FEperJ"])
        peak = self.db["tiers"][p["panelTier"] - 1]["peakRFperTick"] * len(p["targets"])
        self.assertEqual(peak, p["peakFEperTick"])
        self.assertGreater(p["totalBufferFE"], peak)
        self.assertEqual(p["existingLimitFEperTick"], roof["connectionLimitFEperTick"])
        self.assertEqual(peak - p["existingLimitFEperTick"], 45056)

    def test_restonia_supply(self):
        parts = self.db["restoniaSupply"]
        recipes = json.loads((self.folder / "recursive-orders.json").read_text())["recipes"]
        wall = self.db["plannedBranch"][parts["clay"]["assemblerSlot"] - 1]
        self.assertEqual(wall["westSlot"], 20)
        self.assertEqual(wall["grid"], ["minecraft:brick@0" if i in (0, 1, 3, 4) else None for i in range(9)])
        expected = {"alloy": {"enderio:item_alloy_ingot@3": 7},
                    "clay": {"minecraft:brick_block@0": 7},
                    "gear": {"thermalfoundation:material@293": 7, "thermalfoundation:material@165": 1}}
        self.assertEqual(set(parts), set(expected))
        for kind, part in parts.items():
            trial = part["trial"]
            balance = dict(trial["storage"])
            for key, count in trial["pending"].items():
                batches, remainder = divmod(count, recipes[key]["yieldPerOperation"])
                self.assertEqual(remainder, 0)
                balance[key] = balance.get(key, 0) + count
                for item, n in recipes[key]["ingredients"].items():
                    balance[item] = balance.get(item, 0) - n * batches
            self.assertEqual({k: n for k, n in balance.items() if n}, expected[kind])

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

    def test_recovered_panels_in_next_tier(self):
        for available, first, mirrors, mana in [(0, 128, 285, 99), (2, 64, 144, 50), (4, 0, 3, 1)]:
            stock = {"solarflux:solar_panel_6@0": available}
            jobs = self.order(7, 2, stock, upstream=True)["make"]
            self.assertEqual(jobs.get("solarflux:solar_panel_1@0", 0), first)
            self.assertEqual(jobs["solarflux:mirror@0"], mirrors)
            self.assertEqual(jobs["thermalfoundation:material@1028"], mana)
            self.assertEqual(jobs["solarflux:photovoltaic_cell_5@0"], 3)

    def test_west_rack(self):
        from collections import Counter
        west = self.db["west"]
        route = json.loads((self.folder.parent / "me-hub/southwest-workshop/west-feed.json").read_text())
        self.assertIn(west["tap"], route["path"])
        sequence = [route["cpu"]["at"], west["tap"], west["interface"], west["assembler"]]
        self.assertEqual(sequence, [[-5, -1, z] for z in (2, 1, 0, -1)])
        live = [p for p in self.db["plannedBranch"] if "westSlot" in p]
        self.assertEqual(len(live), west["installed"])
        self.assertLessEqual(len(live), west["enabled"])
        rules = json.loads((self.folder / "recursive-orders.json").read_text())["recipes"]
        for i, row in enumerate(live, 1):
            self.assertEqual(i, row["westSlot"])
            recipe = rules[row["result"]]
            self.assertEqual(row["count"], recipe["yieldPerOperation"])
            self.assertEqual(Counter(x for x in row["grid"] if x), recipe["ingredients"])
        self.assertEqual([p["result"] for p in live[:5]], [
            "minecraft:dye@12", "minecraft:dye@6", "minecraft:stained_glass@3",
            "minecraft:stained_glass@9", "minecraft:stained_glass@11"])

    def test_future_slots(self):
        future = self.db["plannedBranch"]
        self.assertEqual([row["plannedSlot"] for row in future], list(range(1, 37)))
        rows = {row["result"]: row for row in future}
        self.assertEqual(len(rows), len(future))
        glass = {k for row in self.db["patterns"] for k in row["grid"]
                 if k and k.startswith("minecraft:stained_glass@")}
        self.assertEqual(len(glass), 10)
        for product in glass:
            self.assertEqual(rows[product]["count"], 8)
            self.assertEqual(rows[product]["grid"].count("minecraft:glass@0"), 8)
            color = int(product.split("@")[1])
            self.assertEqual(rows[product]["grid"][4], f"minecraft:dye@{15-color}")
        for row in self.db["patterns"]:
            if row["result"] in rows:
                for attr in ("grid", "count"):
                    self.assertEqual(row[attr], rows[row["result"]][attr])

    def test_upper_panels_reuse_an_existing_set(self):
        self.assertEqual(self.db["west"]["installed"], 36)
        grids = self.db["plannedBranch"]
        for i, name in enumerate(("Wyvern", "Draconic", "Chaotic", "Neutronium", "Infinity")):
            cell, panel = grids[26 + 2*i:28 + 2*i]
            tier = self.db["tiers"][8+i]
            self.assertEqual(tier["name"], name)
            self.assertEqual(tier["item"], panel["result"])
            supplies = {}
            for grid in (cell, panel):
                for ingredient in grid["grid"]:
                    if ingredient != cell["result"]:
                        supplies[ingredient] = supplies.get(ingredient, 0) + 1
            upgrade = self.order(9+i, 2, supplies, installed=True)
            self.assertEqual(upgrade["make"], {cell["result"]: 3, panel["result"]: 2})
            self.assertFalse(upgrade["supply"])
            self.assertFalse(upgrade["remaining"])
            core = panel["grid"][4]
            supplies[core] -= 1
            missing = self.order(9+i, 2, supplies, installed=True)
            self.assertEqual(missing["supply"], {core: 1})

    def test_upgrades_from_an_empty_network(self):
        for i, light in enumerate((256, 512, 1024, 2048, 4096, 8192), 8):
            plan = self.order(i, 2, installed=True)
            self.assertEqual(plan["make"]["solarflux:solar_panel_1@0"], light)
            self.assertEqual(plan["make"]["solarflux:photovoltaic_cell_6@0"], 3 * (light // 128 - 1))
            self.assertEqual(plan["supply"]["enderutilities:enderpart@16"], light // 128)
            self.assertEqual(plan["make"][self.db["tiers"][i - 1]["item"]], 2)

    def test_installed_only(self):
        installed = json.loads((self.folder / "recursive-orders.json").read_text())["recipes"]
        for i, tier in enumerate(self.db["tiers"], 1):
            plan = self.order(i, 2, installed=True)
            self.assertLessEqual(set(plan["make"]), set(installed))
            # Osmium Ingot and Osmium Dust make each other, so an empty network needs one of them.
            self.assertLessEqual(set(plan["supply"]) & set(installed), {"mekanism:dust@2"})
            if tier["item"] not in installed:
                self.assertEqual(plan["supply"], {tier["item"]: 2})
                self.assertFalse(plan["make"])
        self.assertEqual(self.order(6, 2, installed=True), self.order(6, 2, upstream=True))
        pair = self.order(7, 2, {"solarflux:solar_panel_6@0": 4}, installed=True)
        self.assertEqual(pair["make"]["solarflux:photovoltaic_cell_5@0"], 3)
        self.assertNotIn("solarflux:solar_panel_6@0", pair["make"])
        lime = "minecraft:stained_glass@5"
        if lime not in installed:
            self.assertEqual(pair["supply"][lime], 3)

    def test_lime_from_cactus(self):
        records = json.loads((self.folder / "recursive-orders.json").read_text())
        lime = "minecraft:stained_glass@5"
        dye = "minecraft:dye@10"
        live = {p["result"]: p.get("westSlot") for p in self.db["plannedBranch"]}
        self.assertEqual((live[dye], live[lime]), (8, 9))
        receipt = next(r for r in records["receipts"] if r["item"] == lime and r["bytes"] == 69)
        self.assertEqual(receipt["received"], 16)
        self.assertEqual(receipt["withdrawals"], {"minecraft:glass@0": 16,
                         "minecraft:cactus@0": 1, "minecraft:dye@15": 1})
        self.assertEqual(receipt["jobs"], {lime: 16, dye: 2, "minecraft:dye@2": 1})
        stock = {"solarflux:solar_panel_6@0": 4, "solarflux:photovoltaic_cell_4@0": 3}
        pair = self.order(7, 2, stock, installed=True)
        self.assertEqual(pair["make"][lime], 8)
        self.assertEqual(pair["remaining"][lime], 5)
        self.assertEqual(pair["remaining"][dye], 1)
        self.assertEqual(pair["supply"]["minecraft:cactus@0"], 3)
        stock["actuallyadditions:item_crystal_empowered@4"] = 2
        lime_only = self.order(7, 2, stock, installed=True)
        self.assertEqual(lime_only["supply"]["minecraft:cactus@0"], 1)

    def test_menril_and_crystal_ingredients(self):
        chunk = "integrateddynamics:crystalized_menril_chunk@0"
        block = "integrateddynamics:crystalized_menril_block@0"
        pair = self.order(7, 2, installed=True, daybreak=True)
        self.assertEqual(pair["make"][chunk], 27)
        self.assertEqual(pair["remaining"][chunk], 6)
        self.assertEqual(pair["make"]["thermalfoundation:material@259"], 9)
        for metal in ("5", "6"):
            self.assertEqual(pair["make"]["enderio:item_alloy_endergy_ingot@" + metal], 4)
        stocked = self.order(7, 2, {chunk: 21}, installed=True, daybreak=True)
        self.assertNotIn(chunk, stocked["make"])
        self.assertNotIn(block, stocked["supply"])
        self.assertNotIn(block, stocked["make"])

    def test_green_glass_and_tier_eight(self):
        stock = {"solarflux:solar_panel_7@0": 4, "solarflux:photovoltaic_cell_5@0": 3}
        part = "enderutilities:enderpart@"
        fresh = self.order(8, 2, stock, installed=True)
        for meta, expected in ((1, 3), (21, 3), (0, 9)):
            self.assertEqual(fresh["make"][part + str(meta)], expected)
        self.assertEqual(fresh["supply"][part + "16"], 2)
        self.assertEqual(fresh["make"]["contenttweaker:industrial_leather@0"], 6)
        stock[part + "1"] = 3
        pair = self.order(8, 2, stock, installed=True)
        self.assertEqual(pair["make"], {"solarflux:solar_panel_8@0": 2,
                         "solarflux:photovoltaic_cell_6@0": 3,
                         "minecraft:stained_glass@13": 8, "minecraft:dye@2": 1})
        self.assertEqual(pair["supply"], {"enderutilities:enderpart@16": 2,
                         "minecraft:cactus@0": 1,
                         "minecraft:glass@0": 8})
        self.assertEqual(pair["remaining"], {"minecraft:stained_glass@13": 5})

    def test_daybreak_compacting(self):
        solids = self.db["plannedBranch"][13:15]
        for row, slot, material in zip(solids, (14, 15), ("minecraft:clay_ball@0", "minecraft:slime_ball@0")):
            self.assertEqual(row["westSlot"], slot)
            self.assertEqual([x for x in row["grid"] if x], [material]*4)
        pair = self.order(7, 2, installed=True)
        self.assertEqual(pair["make"]["minecraft:clay@0"], 4)
        self.assertEqual(pair["make"]["tconstruct:slime_congealed@0"], 2)
        # Clay balls are crafted from slag, so slag is the raw input that has to be on hand.
        self.assertGreaterEqual(pair["make"]["minecraft:clay_ball@0"], 16)
        self.assertNotIn("minecraft:clay_ball@0", pair["supply"])
        self.assertGreaterEqual(pair["supply"]["thermalfoundation:material@864"], 8)
        self.assertGreaterEqual(pair["supply"]["minecraft:slime_ball@0"], 8)

    def test_rice_alternative(self):
        stock = {"solarflux:solar_panel_6@0": 4, "solarflux:photovoltaic_cell_5@0": 3,
                 "minecraft:slime_ball@0": 1}
        plan = self.order(7, 2, stock, installed=True)
        self.assertEqual(plan["supply"]["minecraft:slime_ball@0"], 7)
        self.assertEqual(plan["riceAlternative"], {
            "vanillaSlimeballsNeeded": 7, "fullBatches": 2, "rice": 12,
            "waterBucketFills": 2, "blazePowderToBorrow": 4,
            "blazePowderToReturn": 4, "extraSlimeballs": 1})
        stock["minecraft:slime_ball@0"] = 8
        self.assertNotIn("riceAlternative", self.order(7, 2, stock, installed=True))

    def test_reconstructor(self):
        base = Path(__file__).parent
        line = json.loads((base / "empowerer/reconstructor.json").read_text())
        cells = {tuple(cell[:3]): cell[3] for cell in line["add"]}
        self.assertEqual(len(cells), 5)
        self.assertTrue(set(cells).isdisjoint(map(tuple, line["clear"])))
        self.assertEqual(cells[-1, 2, 0], "actuallyadditions:block_dropper@0")
        self.assertEqual(line["dropper"], "east")
        self.assertEqual(line["interface"], "north")
        self.assertTrue(line["blocking"])
        self.assertEqual(cells[0, 1, 1], "enderio:block_vacuum_chest@0")
        self.assertEqual(cells[0, 2, 1], "enderio:item_item_conduit@0")
        self.assertEqual((line["return"]["down"], line["return"]["west"]), ("extract", "insert"))
        self.assertEqual(line["range"], 2)
        self.assertEqual(line["filter"]["allow"], ["actuallyadditions:item_crystal@" + str(i) for i in (1, 2, 4, 0)] + ["minecraft:prismarine_shard@0", "minecraft:soul_sand@0", "contenttweaker:glod_crystal@0", "contenttweaker:ingot_of_elevation@0"])
        billed = self.order(7, 2, installed=True)["make"]
        self.assertEqual([billed.get(k, 0) for k in line["filter"]["allow"]], [9, 5, 2, 0, 9, 0, 0, 0])
        self.assertEqual([x["output"] for x in line["slots"]], line["filter"]["allow"])
        self.assertEqual([x["after"] - x["before"] for x in line["slots"] if "after" in x], [1, 1, 1, 6, 4, 2, 6, 1])
        pair = line["elevatiumTrial"]
        self.assertEqual(pair["storage"], {"contenttweaker:crystal_bundle@0": 2, "actuallyadditions:item_solidified_experience@0": 8})
        self.assertEqual(pair["pending"], {line["slots"][7]["source"]: 2, line["slots"][7]["output"]: 2})
        self.assertEqual(line["slots"][3]["source"], "minecraft:redstone@0")
        recipes = json.loads((self.folder / "recursive-orders.json").read_text())["recipes"]
        for x in line["slots"]:
            self.assertEqual(recipes[x["output"]], {"yieldPerOperation": 1, "ingredients": {x["source"]: 1}})

    def test_soularium_restock(self):
        line = json.loads((self.folder.parent / "empowerer/reconstructor.json").read_text())
        f = line["filter"]
        self.assertEqual(f["type"], "enderio:item_advanced_item_filter@0")
        self.assertEqual(f["capacity"] - len(set(f["allow"])), 2)
        self.assertTrue(set(f["allow"]).isdisjoint(row["source"] for row in line["slots"]))
        trial = line["soulariumTrial"]
        made = trial["pending"]["minecraft:soul_sand@0"]
        self.assertGreater(made, 0)
        self.assertEqual(made, trial["storage"]["minecraft:sand@0"])
        gold = trial["storage"]["minecraft:gold_ingot@0"]
        self.assertEqual(made + trial["storage"]["minecraft:soul_sand@0"], gold)
        self.assertEqual(trial["pending"]["enderio:item_alloy_ingot@7"], gold)
        self.assertEqual(line["palisRetest"]["pending"], {"actuallyadditions:item_crystal@1": 2})

    def test_solar_quartz_shards(self):
        key = "minecraft:prismarine_shard@0"
        run = self.order(7, 2, {key: 5}, installed=True)
        self.assertEqual(run["make"][key], 4)
        self.assertNotIn(key, run["supply"])
        full = self.order(7, 2, {key: 9}, installed=True)
        self.assertNotIn(key, full["make"])
        self.assertEqual(run["supply"]["minecraft:quartz_ore@0"], 1)
        self.assertEqual(run["make"]["minecraft:quartz@0"], 6)
        self.assertEqual(run["remaining"]["minecraft:quartz@0"], 2)
        self.assertNotIn("minecraft:quartz_ore@0", full["supply"])

    def test_daybreak_stock(self):
        base = "actuallyadditions:item_crystal"
        stock = {"solarflux:solar_panel_6@0": 4, "solarflux:photovoltaic_cell_5@0": 3,
                 base + "_empowered@4": 1}
        simple = self.order(7, 2, stock, installed=True)
        self.assertEqual(simple["make"][base + "_empowered@4"], 1)
        self.assertNotIn(base + "_empowered@4", simple["supply"])
        self.assertEqual(simple["make"][base + "@4"], 1)
        self.assertEqual(simple["supply"]["minecraft:emerald_ore@0"], 1)
        plan = self.order(7, 2, stock, installed=True, daybreak=True)
        self.assertEqual(plan["daybreak"], [])
        self.assertEqual(plan["make"], simple["make"])
        self.assertEqual(plan["supply"]["minecraft:emerald_ore@0"], 1)
        self.assertEqual(plan["make"]["enderio:item_material@13"], 1)
        self.assertEqual(plan["make"][base + "_empowered@4"], 1)
        stock[base + "@4"] = 1
        paid = self.order(7, 2, stock, installed=True, daybreak=True)
        self.assertEqual(paid["daybreak"], [])
        self.assertNotIn("minecraft:emerald@0", paid["supply"])
        stock[base + "_empowered@4"] = 2
        self.assertEqual(self.order(7, 2, stock, upstream=True, daybreak=True)["daybreak"], [])
        with self.assertRaises(ValueError):
            self.order(7, 2, daybreak=True)

    def test_conduit_binder(self):
        supply = self.db["conduitBinder"]
        mix = self.db["plannedBranch"][supply["assemblerSlot"] - 1]
        self.assertEqual(mix["westSlot"], 21)
        self.assertEqual(mix["count"], 4)
        trial = supply["trial"]
        self.assertEqual(trial["pending"], {mix["result"]: 20, "enderio:item_material@4": 20})
        self.assertEqual(trial["storage"], {key: mix["grid"].count(key) * 5 for key in set(mix["grid"])})
        db = json.loads((self.folder / "recursive-orders.json").read_text())
        self.assertEqual(db["recipes"]["enderio:item_material@4"]["ingredients"], {mix["result"]: 1})

    def test_furnace_osmium(self):
        order = self.db["osmiumDustTrial"]
        ingot, dust = "mekanism:ingot@1", "mekanism:dust@2"
        self.assertEqual(order["requested"], ingot)
        self.assertEqual(order["inputs"], {dust: order["delivered"]})
        self.assertEqual(+self.trial_balance(order), {ingot: order["delivered"]})
        self.assertFalse(-self.trial_balance(order))
        self.assertNotIn("mekanism:oreblock@0", order["inputs"])

    def test_reuse_the_array(self):
        record = self.db["upgradeVIII"]
        sixth, seventh, eighth = [s["item"] for s in self.db["tiers"][5:8]]
        self.assertEqual(record["requested"], eighth)
        self.assertEqual(record["delivered"], 2)
        self.assertEqual(record["inputs"][sixth], 4)
        self.assertEqual(record["inputs"][seventh], 2)
        self.assertEqual(record["inputs"]["enderutilities:enderpart@16"], 2)
        self.assertEqual(record["jobs"], {seventh: 2, eighth: 2})
        net = self.trial_balance(record)
        self.assertEqual(+net, {eighth: 2})
        self.assertFalse(-net)
        order = self.order(8, 2, record["inputs"].copy(), installed=True)
        self.assertEqual(order["make"], record["jobs"])
        self.assertFalse(order["supply"])

    def test_large_solar_order(self):
        trial = self.db["largeCpuTrial"]
        self.assertGreater(trial["bytes"], 8192)
        self.assertLessEqual(trial["bytes"], 65536)
        stock = json.loads((self.folder / "example-64k.json").read_text())
        self.assertEqual(trial["inputs"], stock)
        self.assertFalse(any(k.startswith("solarflux:solar_panel_") for k in stock))
        result = self.order(6, 4, stock, installed=True, spare_first=True)
        self.assertFalse(result["supply"])
        self.assertEqual(trial["jobs"], result["make"])
        for tier in range(1, 7):
            self.assertEqual(trial["jobs"][f"solarflux:solar_panel_{tier}@0"], 4 * 2**(6-tier))
        self.assertEqual(sum(trial["jobs"].values()), 2655)

    def test_six_tier_cell_request(self):
        trial = self.db["sixTierCells"]
        net = self.trial_balance(trial)
        for tier in range(1, 7):
            key = f"solarflux:photovoltaic_cell_{tier}@0"
            self.assertNotIn(key, trial["inputs"])
            self.assertEqual(trial["jobs"][key], 3)
            self.assertEqual(net[key], 3 if tier == 6 else 0)
        self.assertEqual(trial["jobs"]["actuallyadditions:item_crystal_empowered@1"], 3)
        self.assertEqual(trial["jobs"]["actuallyadditions:item_crystal@1"], 1)
        self.assertFalse(-net)

    def test_two_cell_orders(self):
        fifth, sixth = self.db["cellTrials"]
        for tier, record, count in [(5, fifth, 6), (6, sixth, 3)]:
            cell = f"solarflux:photovoltaic_cell_{tier}@0"
            self.assertEqual(record["requested"], cell)
            self.assertEqual(record["delivered"], count)
            net = self.trial_balance(record)
            self.assertEqual(net[cell], count)
            self.assertTrue(all(q >= 0 for q in net.values()))
        for tier in range(1, 6):
            self.assertEqual(fifth["jobs"][f"solarflux:photovoltaic_cell_{tier}@0"], 6)
        self.assertEqual(sixth["inputs"][fifth["requested"]], 3)
        self.assertEqual(sixth["inputs"]["contenttweaker:steaming_restonia_crystal@0"], 3)
        self.assertEqual(sixth["jobs"]["enderutilities:enderpart@1"], 3)

    def test_ender_alloy_trial(self):
        trial = self.db["enderAlloyTrial"]
        balance = self.trial_balance(trial)
        from collections import Counter
        self.assertEqual(trial["ropeSlot"], self.db["plannedBranch"][15]["westSlot"])
        self.assertEqual(trial["jobs"]["enderutilities:enderpart@0"], 3)
        self.assertEqual(trial["jobs"]["enderutilities:enderpart@21"], 1)
        self.assertEqual(balance[trial["requested"]], trial["delivered"])
        self.assertEqual(trial["delivered"], 1)
        self.assertEqual(balance, Counter({trial["requested"]: 1,
                                          "thermalfoundation:material@135": 2,
                                          "thermalfoundation:material@134": 1}))

    def test_enhanced_core_trial(self):
        from collections import Counter
        trial = self.db["enhancedCoreTrial"]
        self.assertEqual(trial["inputs"]["enderutilities:enderpart@10"], 1)
        self.assertEqual(trial["inputs"]["enderutilities:enderpart@1"], 1)
        self.assertEqual(trial["jobs"]["enderutilities:enderpart@1"], 3)
        self.assertEqual(trial["jobs"]["enderutilities:enderpart@0"], 9)
        self.assertEqual(self.trial_balance(trial), Counter({"enderutilities:enderpart@11": 1,
                                                           "thermalfoundation:material@135": 1,
                                                           "thermalfoundation:material@134": 1}))

    def test_enhanced_core_from_alloys_and_ore(self):
        trial = self.db["fullEnhancedCoreTrial"]
        self.assertEqual(trial["bytes"], 721)
        self.assertEqual(trial["inputs"]["minecraft:obsidian@0"], 16)
        self.assertEqual(trial["inputs"]["thermalfoundation:material@866"], 2)
        self.assertEqual(trial["inputs"]["thermalfoundation:ore@7"], 2)
        self.assertEqual(trial["inputs"]["thermalfoundation:material@134"], 1)
        self.assertEqual(trial["inputs"]["contenttweaker:industrial_leather@0"], 8)
        self.assertEqual(trial["inputs"]["contenttweaker:steaming_restonia_crystal@0"], 4)
        for suffix, expected in [(0, 16), (1, 4), (10, 1), (11, 1), (21, 4)]:
            self.assertEqual(trial["jobs"][f"enderutilities:enderpart@{suffix}"], expected)
        balance = self.trial_balance(trial)
        self.assertEqual(balance[trial["requested"]], trial["delivered"])
        self.assertEqual(balance["thermalfoundation:material@134"], 2)
        self.assertTrue(all(n >= 0 for n in balance.values()))

    def trial_balance(self, trial):
        data = json.loads((self.folder / "recursive-orders.json").read_text())
        from collections import Counter
        balance = Counter(trial["inputs"])
        jobs = dict(trial["jobs"])
        for group in data["jointProducts"]:
            if jobs.keys() & group["outputs"].keys():
                batches = None
                for product, count in group["outputs"].items():
                    total = jobs.pop(product)
                    runs, extra = divmod(total, count)
                    self.assertEqual(extra, 0)
                    self.assertGreater(runs, 0)
                    if batches is None:
                        batches = runs
                    self.assertEqual(runs, batches)
                    balance[product] += total
                balance.subtract({k: n * batches for k, n in group["inputs"].items()})
        for result, count in jobs.items():
            recipe = data["recipes"][result]
            repeats, extra = divmod(count, recipe["yieldPerOperation"])
            self.assertEqual(extra, 0)
            balance[result] += count
            for ingredient, number in recipe["ingredients"].items():
                balance[ingredient] -= repeats * number
        return balance

    def test_arc_and_biodiesel(self):
        for name, size in (("arcTrial", 5), ("certusTrial", 1)):
            trial = self.db[name]
            self.assertEqual(len(trial["inputs"]), size)
            self.assertEqual(+self.trial_balance(trial), {trial["requested"]: trial["delivered"]})
            self.assertFalse(-self.trial_balance(trial))

    def test_ingot_and_dust_loop(self):
        ingot, dust = "mekanism:ingot@1", "mekanism:dust@2"
        book = json.loads((self.folder / "recursive-orders.json").read_text())["recipes"]
        self.assertEqual((book[ingot]["ingredients"], book[dust]["ingredients"]), ({dust: 1}, {ingot: 1}))
        empty = self.order(8, 2, installed=True)["supply"]
        self.assertGreater(empty[dust], 0)
        self.assertNotIn(ingot, empty)
        stocked = self.order(8, 2, {ingot: 100000}, installed=True)
        self.assertNotIn(dust, stocked["supply"])
        self.assertNotIn(ingot, stocked["supply"])

    def test_solar_consumables(self):
        stock = {"solarflux:solar_panel_7@0": 4}
        fresh = self.order(8, 2, stock, upstream=True)
        for kind in ("imp", "buffalo"):
            self.assertEqual(fresh["industrialLeather"][kind]["wholeHides"], 6)
        self.assertEqual(fresh["steamingRestonia"]["dtFuelRequiredWithRecycling"], 840)
        stock.update({"contenttweaker:industrial_leather@0": 2,
                      "contenttweaker:buffao_hide_scrap@0": 4,
                      "contenttweaker:steaming_restonia_crystal@0": 10})
        partial = self.order(8, 2, stock, upstream=True)
        self.assertEqual(partial["industrialLeather"]["buffalo"]["wholeHides"], 4)
        self.assertEqual(partial["industrialLeather"]["buffalo"]["useStored"], 4)
        self.assertEqual(partial["make"]["contenttweaker:buffao_hide_scrap@0"], 16)
        self.assertEqual(partial["supply"]["totemic:buffalo_items@0"], 4)
        self.assertEqual(partial["supply"]["natura:materials@6"], 6)
        self.assertNotIn("contenttweaker:treated_leather@0", partial["supply"])
        self.assertEqual(partial["make"]["contenttweaker:treated_leather@0"], 20)
        self.assertEqual(partial["supply"]["minecraft:leather@0"], 20)
        self.assertNotIn("contenttweaker:industrial_leather@0", partial["supply"])
        self.assertEqual(partial["industrialLeather"]["imp"]["wholeHides"], 6)
        self.assertEqual(partial["steamingRestonia"]["dtFuelRequiredWithRecycling"], 240)
        stock["enderutilities:enderpart@1"] = 11
        supplied = self.order(8, 2, stock, upstream=True)
        self.assertNotIn("industrialLeather", supplied)
        self.assertNotIn("steamingRestonia", supplied)

    def test_prc_precursors(self):
        stock = {"solarflux:solar_panel_7@0": 4,
                 "contenttweaker:steaming_restonia_crystal@0": 4,
                 "actuallyadditions:item_crystal_empowered@0": 2,
                 "thermalfoundation:material@293": 1,
                 "thermalfoundation:material@165": 16,
                 "minecraft:brick_block@0": 2}
        order = self.order(8, 2, stock, upstream=True)
        self.assertEqual(order["steamingRestonia"]["steamMB"], 7000)
        self.assertEqual(order["steamingRestonia"]["dtFuelRequiredWithRecycling"], 600)
        self.assertEqual(order["make"]["actuallyadditions:item_crystal_empowered@0"], 5)
        self.assertEqual(order["make"]["thermalfoundation:material@293"], 4)
        self.assertNotIn("thermalfoundation:material@165", order["make"])
        self.assertEqual(order["make"]["minecraft:brick@0"], 12)
        self.assertEqual(order["supply"]["roots:infernal_bulb@0"], 5)
        self.assertEqual(order["make"]["contenttweaker:steaming_restonia_crystal@0"], 7)
        self.assertNotIn("contenttweaker:steaming_restonia_crystal@0", order["supply"])
        stock["contenttweaker:steaming_restonia_crystal@0"] = 11
        filled = self.order(8, 2, stock, upstream=True)
        self.assertNotIn("steamingRestonia", filled)
        self.assertNotIn("actuallyadditions:item_crystal_empowered@0", filled["make"])

    def test_obsidian_shortfall(self):
        key, rock = "minecraft:obsidian@0", "minecraft:cobblestone@0"
        stock = {"solarflux:solar_panel_7@0": 4}
        full = self.order(8, 2, stock, upstream=True)
        n = full["make"][key]
        self.assertGreaterEqual(n, 16)
        self.assertNotIn(key, full["supply"])
        ready = self.order(8, 2, {**stock, key: n}, upstream=True)
        other = ready["supply"].get(rock, 0)  # Other parts of the panel use cobblestone too.
        self.assertEqual(full["supply"][rock], other + n)
        some = self.order(8, 2, {**stock, key: n - 3, rock: 1}, upstream=True)
        self.assertEqual(some["supply"][rock], other + 2)
        self.assertEqual(some["obsidianFoundry"],
                         dict(batches=3, cobblestone=3, lavaMB=3000, waterMB=3000))
        self.assertNotIn("obsidianFoundry", ready)

    def test_core_activation(self):
        part = "enderutilities:enderpart@"
        core = part + "16"
        stock = {"solarflux:solar_panel_7@0": 4}
        pair = self.order(8, 2, stock, upstream=True)
        for meta, count in [(0, 41), (21, 11), (1, 11), (10, 2), (11, 2), (16, 2)]:
            self.assertEqual(pair["make"][part + str(meta)], count)
        self.assertEqual(pair["make"]["contenttweaker:industrial_leather@0"], 22)
        self.assertEqual(pair["make"]["wrcbe:material@0"], 16)
        stocked = self.order(8, 2, {**stock, part + "10": 1}, upstream=True)
        self.assertEqual(stocked["make"]["wrcbe:material@0"], 12)
        self.assertEqual(stocked["make"][part + "0"], 37)
        self.assertEqual(pair["make"]["minecraft:obsidian@0"] -
                         stocked["make"]["minecraft:obsidian@0"], 8)
        targets = ["minecraft:end_crystal@0", "contenttweaker:stabilized_end_crystal@0"]
        self.assertEqual(pair["worldActivation"][core], {"items": 2, "useOneOf": targets})
        for target in targets:
            self.assertNotIn(target, pair["supply"])
        half = self.order(8, 2, {core: 1, part + "11": 1}, upstream=True)
        self.assertEqual(half["worldActivation"][core]["items"], 1)
        self.assertNotIn(part + "11", half["make"])
        self.assertNotIn("worldActivation", self.order(8, 2, {core: 2}, upstream=True))
        self.assertNotIn("worldActivation", self.order(8, 2, installed=True))

    def test_upstream_batches(self):
        for tier in range(1, 14):
            plan = self.order(tier, 2, upstream=True)
            self.assertFalse(set(plan["make"]) & set(plan["supply"]))
        quote = self.order(6, 2, upstream=True)
        self.assertEqual(quote["make"]["contenttweaker:rf_powder@0"], 50)
        self.assertEqual(quote["remaining"]["contenttweaker:rf_powder@0"], 1)
        self.assertEqual(quote["supply"]["minecraft:blaze_powder@0"], 50)
        self.assertEqual(quote["make"]["minecraft:stained_glass@3"], 48)
        self.assertEqual(quote["make"]["minecraft:stained_glass@9"], 24)
        self.assertEqual(quote["make"]["minecraft:stained_glass@11"], 16)

    def test_slime_metals(self):
        pair = self.order(6, 2, upstream=True)
        jobs = pair["make"]
        self.assertEqual(jobs["contenttweaker:crystalline_brown_slime_ingot@0"], 4)
        self.assertEqual(jobs["enderio:item_alloy_endergy_ingot@4"], 2)
        self.assertEqual(jobs["industrialforegoing:pink_slime_ingot@0"], 2)
        self.assertEqual(jobs["enderio:item_material@36"], 2)
        # Four crystals per operation. Only two go into the SAG mill.
        self.assertEqual(jobs["enderio:item_material@14"], 4)
        self.assertEqual(pair["remaining"]["enderio:item_material@14"], 2)
        self.assertEqual(jobs["enderio:item_alloy_ingot@5"], 8)
        for key in ("industrialforegoing:fertilizer@0", "industrialforegoing:pink_slime@0"):
            self.assertEqual(pair["supply"][key], 2)
        # Mithril comes from platinum, Mana Dust and a Demonlord Ingot. The bath turns one gold ingot into each Demon Ingot.
        mithril = "thermalfoundation:material@136"
        self.assertNotIn(mithril, pair["supply"])
        self.assertEqual(jobs[mithril], 2)
        self.assertEqual(jobs["contenttweaker:demonlord_ingot@0"], 2)
        self.assertNotIn("extrautils2:ingredients@11", pair["supply"])
        self.assertEqual(jobs["extrautils2:ingredients@11"], 2)

    def test_original_tier_viii_pair(self):
        plan = json.loads((self.folder / "solar-roof.json").read_text())
        live = plan["pair"]
        self.assertEqual(live["tier"], 8)
        self.assertEqual(live["panels"], [[1, 13, -3], [1, 13, -2]])
        self.assertEqual(live["taps"], [plan["conduits"][-1], plan["southRow"]["tap"]])
        self.assertEqual(live["taps"], [[x, y-1, z] for x, y, z in live["panels"]])
        self.assertEqual(live["combinedStorageFE"], 256000000)
        self.assertEqual(live["combinedPeakFEperTick"], 2*self.db["tiers"][7]["peakRFperTick"])
        self.assertEqual(sum(live["observedDaylightFEperTick"]), live["combinedPeakFEperTick"])
        self.assertEqual(live["receiver"], plan["input"])
        self.assertEqual(live["connectionLimitFEperTick"], plan["connectionLimitFEperTick"])

        cycle = live["cycle"]
        self.assertGreaterEqual(cycle["ticks"], 24000)
        self.assertGreaterEqual(cycle["readings"], cycle["skySamples"])
        self.assertGreater(cycle["skySamples"], cycle["nightSamples"])
        self.assertGreater(cycle["nightSamples"], 0)
        self.assertEqual((cycle["low"], cycle["high"]), (14, 14))

    def test_roof(self):
        plan = json.loads((self.folder / "solar-roof.json").read_text())
        panels = plan["panels"]
        self.assertEqual(len(panels), 2)
        route = [[0, 0, 0], *plan["conduits"], *panels]
        self.assertEqual(len(set(map(tuple, route))), 25)
        self.assertEqual(route[1], [0, 0, 1])
        for a, b in zip(route, route[1:]):
            self.assertEqual(sum(abs(x-y) for x,y in zip(a,b)), 1)
        south = plan["southRow"]
        self.assertEqual(south["tier"], 7)
        self.assertEqual(south["panels"], [[1, 13, -2], [0, 13, -2]])
        self.assertEqual(south["tap"], [1, 12, -2])
        def distance(a, b):
            return sum(abs(i - j) for i, j in zip(a, b))
        self.assertEqual(distance(route[-3], south["tap"]), 1)
        self.assertEqual(distance(south["tap"], south["panels"][0]), 1)
        self.assertEqual(distance(*south["panels"]), 1)
        self.assertEqual(len(plan["planned"]), 2)
        self.assertEqual(set(map(tuple, panels + south["panels"] + plan["planned"])),
                         {(x, 13, z) for x in range(-1, 2) for z in (-3, -2)})
        peak = self.db["tiers"][plan["tier"] - 1]["peakRFperTick"]
        self.assertEqual(plan["observedDaylightFEperTick"], [peak, peak])
        power = 2 * (peak + self.db["tiers"][south["tier"] - 1]["peakRFperTick"])
        self.assertEqual(plan["combinedPeakFEperTick"], power)
        self.assertEqual(plan["connectionLimitFEperTick"], power)
        self.assertEqual(plan["combinedStorageFE"], 2 * (plan["capacityFE"] + south["capacityPerPanelFE"]))

    def test_cycle_and_next_upgrade(self):
        obs = json.loads((self.folder / "solar-roof.json").read_text())["observations"]["cycle"]
        self.assertGreaterEqual(obs["elapsedTicks"], 24000)
        self.assertGreaterEqual(obs["readings"], obs["weatherReadings"])
        self.assertLessEqual(obs["maxGapTicks"], 220)
        self.assertEqual((obs["minimumSignal"], obs["maximumSignal"]), (14, 14))
        pair = self.order(7, 2, {"solarflux:solar_panel_6@0": 4}, upstream=True)
        for key, n in (("alchemistry:ingot@3", 3), ("actuallyadditions:item_crystal_empowered@1", 3),
                       ("actuallyadditions:item_crystal_empowered@4", 2)):
            bucket = "make" if "_empowered@" in key else "supply"
            self.assertEqual(pair[bucket][key], n)
        self.assertEqual(sum(2*t["peakRFperTick"] for t in self.db["tiers"][5:7]), 20480)

    def test_overnight_reserve(self):
        obs = json.loads((self.folder / "solar-roof.json").read_text())["observations"]
        night, day = obs["night"], obs["morning"]
        self.assertFalse(night["diesel"] or day["diesel"])
        self.assertEqual(night["bankFE"], day["bankFE"])
        self.assertEqual(day["bankFE"], obs["bankCapacityFE"])
        load = sum(night["dischargeFEperTick"])
        self.assertEqual(sum(night["endPanelFE"]) // (load * 20 * 60), 22)
        self.assertGreater(sum(day["panelFE"]), sum(night["endPanelFE"]))
        self.assertGreater(day["combinedNetFEperTick"], 0)

    def test_diamond_infuser_charge_is_separate_from_the_me_order(self):
        pair = self.order(6, 2, installed=True, diamond_charge=0)
        fuel = pair.pop("diamondInfuser")
        self.assertEqual(pair, self.order(6, 2, installed=True))
        self.assertEqual((fuel["operations"], fuel["chargeUsed"]), (33, 330))
        self.assertEqual((fuel["discsToOrderSeparately"], fuel["chargeAfter"]), (5, 70))
        self.assertEqual(pair["diamondMill"]["guaranteedDiamonds"], 28)
        # Two Mana Dust for the mithril take the last diamond. Its Lunar Dust adds one Refined Obsidian.
        self.assertNotIn("minecraft:diamond@0", pair["remaining"])
        self.assertEqual(fuel["additionalRawDiamondsNeeded"], 5)
        self.assertEqual(fuel["extraOreToGather"], 3)

    def test_osmium_is_a_separate_machine_feed(self):
        ore, ingot = "mekanism:oreblock@0", "mekanism:ingot@1"
        stock = {ore: 3, ingot: 2, "mekanism:ingot@0": 1}
        plan = self.order(6, 2, stock, installed=True, osmium_stock=16)
        extra = plan.pop("osmiumCompressor")
        self.assertEqual(plan, self.order(6, 2, stock, installed=True))
        self.assertEqual(extra, dict(refinedObsidianIngots=32, loadedIngots=16,
                                     ingotsToLoad=16, useRemainingMEIngots=1,
                                     extraIngotsNeeded=15, oreToTriple=5,
                                     extraOreToGather=2, richSlagNeeded=5))
        enough = self.order(6, 2, stock, upstream=True, osmium_stock=32)
        self.assertEqual(enough["osmiumCompressor"]["ingotsToLoad"], 0)

    def test_osmium_does_not_spend_recipe_ingots_twice(self):
        feed = self.order(8, 2, {"mekanism:ingot@1": 6}, installed=True,
                          osmium_stock=56)["osmiumCompressor"]
        self.assertEqual(feed["useRemainingMEIngots"], 0)
        self.assertEqual(feed["extraOreToGather"], 26)
        for invalid in (False, -1, 3.5):
            with self.assertRaises(ValueError):
                self.order(6, 1, installed=True, osmium_stock=invalid)
        with self.assertRaises(ValueError):
            self.order(6, 1, osmium_stock=0)

    def test_extra_diamond_ore(self):
        ore = "minecraft:diamond_ore@0"
        stock = {"minecraft:diamond@0": 26, ore: 2}
        quote = self.order(6, 2, stock, installed=True, diamond_charge=0)
        self.assertEqual(quote["diamondMill"]["oreToProcess"], 1)
        self.assertNotIn(ore, quote["supply"])
        fuel = quote["diamondInfuser"]
        self.assertEqual(fuel["additionalRawDiamondsNeeded"], 5)
        self.assertEqual(fuel["extraOreToProcess"], 3)
        self.assertEqual(fuel["extraOreToGather"], 2)
        stock[ore] += 2
        enough = self.order(6, 2, stock, installed=True, diamond_charge=0)
        self.assertEqual(enough["diamondInfuser"]["extraOreToGather"], 0)

    def test_infuser_rounding_and_stock(self):
        stock = {"mekanism:compresseddiamond@0": 1, "minecraft:diamond@0": 25}
        plan = self.order(6, 2, stock, installed=True, diamond_charge=90)
        self.assertEqual(plan["make"]["actuallyadditions:item_crystal@2"], 3)
        self.assertNotIn("minecraft:diamond@0", plan["supply"])
        self.assertEqual(plan["supply"]["minecraft:diamond_ore@0"], 2)
        self.assertEqual(plan["diamondMill"], {"oreToProcess": 2, "guaranteedDiamonds": 4})
        self.assertEqual(plan["diamondInfuser"]["additionalRawDiamondsNeeded"], 1)
        stock["minecraft:diamond@0"] = 28
        part = self.order(6, 2, stock, installed=True, diamond_charge=90)["diamondInfuser"]
        self.assertEqual(part["storedDiscsToUse"], 1)
        self.assertEqual(part["discsToOrderSeparately"], 2)
        self.assertEqual(part["additionalRawDiamondsNeeded"], 2)
        self.assertEqual(part["chargeAfter"], 0)
        full = self.order(7, 2, {"solarflux:solar_panel_6@0": 4},
                          installed=True, diamond_charge=20)["diamondInfuser"]
        self.assertEqual((full["operations"], full["chargeAfter"]), (0, 20))
        with self.assertRaises(ValueError):
            self.order(6, 2, diamond_charge=0)
        with self.assertRaises(ValueError):
            self.order(6, 2, upstream=True, diamond_charge=-1)

    def test_assembled_lithium_cells(self):
        orders = json.loads((self.folder / "recursive-orders.json").read_text())
        cell = "solarflux:photovoltaic_cell_"
        fourth, fifth = cell + "4@0", cell + "5@0"
        first = next(r for r in orders["receipts"] if r["item"] == fourth and r["bytes"] == 149)
        second = next(r for r in orders["receipts"] if r["item"] == fifth and r["bytes"] == 20)
        for tier in range(1, 5):
            self.assertEqual(first["jobs"][f"{cell}{tier}@0"], 3)
        self.assertEqual(second["withdrawals"], {fourth: 3, "alchemistry:ingot@3": 3,
                                                 "minecraft:stained_glass@5": 3})
        self.assertEqual(second["received"], 3)
