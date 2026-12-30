from collections import Counter
import json
import re
from pathlib import Path
import unittest


class RecursiveOrders(unittest.TestCase):
    def test_receipts_balance(self):
        root = Path(__file__).parent / "aster-drive-bank"
        bay = json.loads((root / "autocrafting.json").read_text())
        records = json.loads((root / "recursive-orders.json").read_text())
        rules = records["recipes"]
        for row in bay["patterns"] + bay["north"]["patterns"]:
            if row["result"] in rules:
                rule = rules[row["result"]]
                self.assertEqual(row["count"], rule["yieldPerOperation"])
                inputs = Counter(x for x in row["grid"] if x)
                self.assertEqual(inputs, rule["ingredients"])
        self.assertEqual(sorted(r["bytes"] for r in records["receipts"]), [10, 10, 10, 10, 10, 11, 11, 13, 13, 17, 20, 20, 20, 20, 21, 21, 21, 26, 34, 35, 39, 40, 40, 42, 42, 50, 54, 54, 56, 63, 65, 69, 76, 88, 92, 101, 101, 106, 113, 115, 123, 126, 129, 133, 135, 138, 147, 149, 152, 172, 173, 189, 189, 209, 215, 220, 227, 231, 231, 236, 255, 257, 257, 257, 257, 266, 295, 296, 324, 339, 356, 385, 406, 406, 406, 406, 408, 432, 465, 471, 476, 486, 494, 502, 514, 514, 523, 611, 629, 687, 744, 780, 812, 1019, 1037, 1091, 1136, 1182, 1207, 1350, 1389, 1486, 1676, 1862, 2781, 3335, 4524, 5070])
        west = json.loads((root.parent / "me-hub/southwest-workshop/west-feed.json").read_text())
        for receipt in records["receipts"]:
            if receipt["item"] == "enderio:block_sag_mill@0":
                self.assertGreater(receipt["bytes"], bay["cpuBytes"])
                self.assertLessEqual(receipt["bytes"], west["cpu"]["bytes"])
                self.assertEqual(len(receipt["jobs"]), 25)
                self.assertEqual(receipt["jobs"]["enderio:block_simple_sag_mill@0"], 1)
                self.assertEqual(receipt["withdrawals"]["enderio:block_simple_sag_mill@0"], 1)
                self.assertEqual(receipt["jobs"]["thermalfoundation:material@160"], 34)
            elif receipt["item"] == "appliedenergistics2:interface@0" and receipt["bytes"] == 1182:
                self.assertGreater(receipt["bytes"], bay["cpuBytes"])
                self.assertLessEqual(receipt["bytes"], west["cpu"]["bytes"])
                self.assertEqual(len(receipt["jobs"]), 41)
                self.assertEqual(receipt["jobs"]["thermalfoundation:material@160"], 16)
                self.assertEqual(receipt["jobs"]["thermalexpansion:frame@0"], 1)
                self.assertEqual(receipt["withdrawals"]["thermalfoundation:material@802"], 8)
            elif receipt["item"] == "appliedenergistics2:interface@0" and receipt["bytes"] == 1136:
                self.assertGreater(receipt["bytes"], bay["cpuBytes"])
                self.assertLessEqual(receipt["bytes"], west["cpu"]["bytes"])
                self.assertEqual(len(receipt["jobs"]), 38)
                for kind in ("atomicalloy", "reinforcedalloy", "enrichedalloy"):
                    self.assertEqual(receipt["jobs"]["mekanism:" + kind + "@0"], 2)
                self.assertEqual(receipt["jobs"]["thermalexpansion:frame@0"], 1)
                self.assertEqual(receipt["jobs"]["mekanism:ingot@0"], 2)
            elif receipt["item"] == "appliedenergistics2:material@58" and receipt["bytes"] == 1389:
                self.assertGreater(receipt["bytes"], bay["cpuBytes"])
                self.assertLessEqual(receipt["bytes"], west["cpu"]["bytes"])
                jobs = receipt["jobs"]
                self.assertEqual(len(jobs), 46)
                for product in ("appliedenergistics2:interface@0", "appliedenergistics2:material@25",
                                "appliedenergistics2:material@28", "thermalexpansion:frame@0"):
                    self.assertEqual(jobs[product], 1)
                self.assertEqual(receipt["withdrawals"]["appliedenergistics2:material@52"], 2)
                self.assertEqual(jobs["thermalfoundation:material@160"], 26)
            elif receipt["item"] == "appliedenergistics2:material@58" and receipt["bytes"] == 1862:
                self.assertGreater(receipt["bytes"], bay["cpuBytes"])
                self.assertLessEqual(receipt["bytes"], west["cpu"]["bytes"])
                self.assertEqual(len(receipt["jobs"]), 51)
                self.assertEqual(receipt["jobs"]["appliedenergistics2:material@52"], 2)
                self.assertEqual(receipt["jobs"]["appliedenergistics2:interface@0"], 1)
            elif receipt["item"] == "appliedenergistics2:material@58" and receipt["bytes"] == 1486:
                self.assertGreater(receipt["bytes"], bay["cpuBytes"])
                self.assertLessEqual(receipt["bytes"], west["cpu"]["bytes"])
                self.assertEqual(receipt["withdrawals"]["appliedenergistics2:material@52"], 1)
                self.assertEqual(receipt["withdrawals"]["appliedenergistics2:material@2"], 5)
                for product in ("appliedenergistics2:material@52", "appliedenergistics2:interface@0", "thermalexpansion:frame@0"):
                    self.assertEqual(receipt["jobs"][product], 1)
            elif receipt["item"] == "appliedenergistics2:material@58":
                self.assertGreater(receipt["bytes"], bay["cpuBytes"])
                self.assertLessEqual(receipt["bytes"], west["cpu"]["bytes"])
                self.assertEqual(receipt["bytes"], 1676)
                jobs = receipt["jobs"]
                self.assertEqual(len(jobs), 44)
                self.assertEqual(jobs["appliedenergistics2:interface@0"], 1)
                self.assertEqual(jobs["appliedenergistics2:material@52"], 2)
                self.assertEqual(jobs["thermalexpansion:frame@0"], 1)
                self.assertEqual(jobs["thermalfoundation:material@160"], 30)
                self.assertEqual(jobs["contenttweaker:rf_powder@0"], 2)
                self.assertEqual(receipt["withdrawals"]["appliedenergistics2:material@28"], 1)
                self.assertEqual(receipt["remainder"], {
                    "contenttweaker:rf_powder@0": 1, "minecraft:quartz@0": 2, "appliedenergistics2:material@0": 1,
                })
            elif receipt["item"] == "appliedenergistics2:material@52" and receipt["bytes"] == 1037:
                self.assertGreater(receipt["bytes"], bay["cpuBytes"])
                self.assertLessEqual(receipt["bytes"], west["cpu"]["bytes"])
                self.assertEqual(receipt["received"], 4)
                self.assertEqual(receipt["jobs"]["appliedenergistics2:material@2"], 20)
                self.assertEqual(receipt["withdrawals"]["appliedenergistics2:quartz_ore@0"], 5)
                self.assertEqual(receipt["remainder"], {"thermalfoundation:material@160": 1})
            elif receipt["item"] == "solarflux:solar_panel_1@0" and receipt["bytes"] == 220:
                self.assertEqual(receipt["received"], 8)
                self.assertEqual(receipt["withdrawals"]["thermalfoundation:material@1028"], 4)
                self.assertEqual(receipt["jobs"]["solarflux:mirror@0"], 12)
                self.assertEqual(receipt["jobs"]["enderio:item_alloy_ingot@0"], 4)
                self.assertEqual(receipt["jobs"]["minecraft:planks@2"], 12)
            elif receipt["item"] == "thermalfoundation:material@1028" and receipt["bytes"] == 1207:
                self.assertLessEqual(receipt["bytes"], west["cpu"]["bytes"])
                self.assertEqual(receipt["jobs"]["contenttweaker:rf_powder@0"], 10)
                self.assertEqual(receipt["jobs"]["contenttweaker:gp_powder@0"], 5)
                self.assertEqual(receipt["received"], 24)
            elif receipt["item"] == "solarflux:solar_panel_7@0":
                self.assertLessEqual(receipt["bytes"], west["cpu"]["bytes"])
                self.assertEqual(receipt["withdrawals"]["solarflux:photovoltaic_cell_5@0"], 3)
                for tier, count in enumerate([32, 16, 8, 4, 2, 2, 2], 1):
                    self.assertEqual(receipt["jobs"][f"solarflux:solar_panel_{tier}@0"], count)
                self.assertEqual(receipt["received"], 2)
            elif receipt["item"] == "solarflux:solar_panel_6@0" and receipt["bytes"] == 5070:
                self.assertGreater(receipt["bytes"], 4096)
                self.assertLessEqual(receipt["bytes"], west["cpu"]["bytes"])
                self.assertNotIn("thermalfoundation:material@1028", receipt["withdrawals"])
                self.assertEqual(receipt["jobs"]["thermalfoundation:material@1028"], 24)
                self.assertEqual(receipt["withdrawals"]["solarflux:solar_panel_5@0"], 2)
                self.assertEqual(receipt["jobs"]["solarflux:mirror@0"], 72)
                self.assertEqual(receipt["jobs"]["solarflux:solar_panel_1@0"], 32)
                self.assertEqual(receipt["received"], 2)
            elif receipt["item"] == "solarflux:solar_panel_6@0" and receipt["bytes"] == 3335:
                self.assertLessEqual(receipt["bytes"], west["cpu"]["bytes"])
                self.assertEqual(receipt["withdrawals"]["thermalfoundation:material@1028"], 24)
                self.assertEqual(receipt["withdrawals"]["solarflux:solar_panel_5@0"], 2)
                self.assertEqual(receipt["jobs"]["solarflux:mirror@0"], 72)
                self.assertEqual(receipt["jobs"]["solarflux:solar_panel_1@0"], 32)
                self.assertEqual(receipt["received"], 2)
            elif receipt["item"] == "solarflux:solar_panel_5@0" and receipt["bytes"] == 1091:
                self.assertGreater(receipt["bytes"], bay["cpuBytes"])
                self.assertLessEqual(receipt["bytes"], west["cpu"]["bytes"])
                self.assertEqual(receipt["jobs"]["solarflux:solar_panel_1@0"], 16)
                self.assertEqual(receipt["jobs"]["solarflux:solar_panel_4@0"], 2)
                self.assertEqual(receipt["withdrawals"]["solarflux:solar_panel_4@0"], 2)
                self.assertEqual(receipt["jobs"]["solarflux:mirror@0"], 36)
                self.assertEqual(receipt["jobs"]["thermalfoundation:material@1028"], 3)
            elif receipt["item"] == "solarflux:solar_panel_3@0" and receipt["bytes"] == 356:
                self.assertEqual(receipt["received"], 4)
                self.assertNotIn("solarflux:solar_panel_1@0", receipt["withdrawals"])
                self.assertEqual(receipt["withdrawals"]["thermalfoundation:material@290"], 4)
                self.assertEqual(receipt["withdrawals"]["solarflux:solar_panel_2@0"], 4)
                self.assertEqual(receipt["jobs"]["solarflux:solar_panel_1@0"], 8)
                self.assertEqual(receipt["jobs"]["solarflux:solar_panel_2@0"], 4)
                self.assertEqual(receipt["jobs"]["solarflux:mirror@0"], 18)
                self.assertEqual(receipt["jobs"]["solarflux:photovoltaic_cell_1@0"], 6)
            elif receipt["item"] == "enderio:block_alloy_smelter@0":
                self.assertGreater(receipt["bytes"], bay["cpuBytes"])
                self.assertLessEqual(receipt["bytes"], west["cpu"]["bytes"])
                self.assertEqual(receipt["withdrawals"]["minecraft:furnace@0"], 6)
                self.assertEqual(len(receipt["jobs"]), 30)
                self.assertEqual(receipt["jobs"]["enderio:block_simple_alloy_smelter@0"], 2)
                self.assertEqual(receipt["jobs"]["thermalexpansion:frame@0"], 3)
                self.assertEqual(receipt["jobs"]["thermalfoundation:material@160"], 70)
                self.assertEqual(receipt["jobs"]["thermalfoundation:material@352"], 21)
                self.assertEqual(receipt["jobs"]["minecraft:stick@0"], 96)
            else:
                self.assertLessEqual(receipt["bytes"], bay["cpuBytes"])
            self.assertEqual(receipt["count"], receipt["received"])
            required = Counter({receipt["item"]: receipt["received"]})
            jobs = receipt["jobs"]
            coproducts = set()
            for group in records["jointProducts"]:
                output = group["outputs"]
                if not jobs.keys() & output.keys():
                    continue
                main = next(iter(output))
                batches, spare = divmod(jobs[main], output[main])
                self.assertEqual(spare, 0)
                for k, n in output.items():
                    self.assertEqual(jobs[k], batches * n)
                    self.assertEqual(rules[k]["ingredients"], group["inputs"])
                coproducts.update(set(output) - {main})
            for product, units in jobs.items():
                if product in coproducts:
                    continue
                if product == "appliedenergistics2:quartz_glass@0" and receipt.get("patternVersion") == "previousGlassPattern":
                    recipe = records["previousGlassRecipe"]
                elif product in records["previousDyeRecipes"] and "minecraft:egg@0" in receipt["withdrawals"]:
                    recipe = records["previousDyeRecipes"][product]
                else:
                    recipe = rules[product]
                runs, spare = divmod(units, recipe["yieldPerOperation"])
                self.assertEqual(spare, 0)
                self.assertGreater(runs, 0)
                for material, n in recipe["ingredients"].items():
                    required[material] += n * runs
            supplied = Counter(receipt["withdrawals"]) + Counter(jobs)
            self.assertEqual(supplied, required + Counter(receipt["remainder"]))
            for material, n in receipt["remainder"].items():
                self.assertIn(material, jobs)
                self.assertGreater(n, 0)
                if material in coproducts:
                    self.assertLessEqual(n, jobs[material])
                else:
                    self.assertLess(n, rules[material]["yieldPerOperation"])
            if receipt["item"] == "enderio:block_alloy_smelter@0":
                self.assertEqual(receipt["remainder"], {
                    "minecraft:stick@0": 2, "minecraft:planks@2": 4, "minecraft:quartz@0": 3,
                })
            if receipt["bytes"] == 1350:
                self.assertEqual(receipt["remainder"], {"minecraft:stick@0": 2})
            if receipt["bytes"] == 476:
                self.assertEqual(jobs["minecraft:quartz@0"], 12)
                self.assertEqual(receipt["remainder"], {"minecraft:quartz@0": 5})
            if receipt["item"] == "minecraft:furnace@0" and receipt["bytes"] == 231:
                self.assertEqual(jobs["immersiveengineering:material@1"], 5)
                self.assertEqual(jobs["minecraft:stone_slab@3"], 6)
                self.assertEqual(receipt["remainder"], {"minecraft:stone_slab@3": 1})

    def test_piston_chain(self):
        root = Path(__file__).parent / "aster-drive-bank"
        bay = json.loads((root / "autocrafting.json").read_text())
        recipes = json.loads((root / "recursive-orders.json").read_text())["recipes"]
        slab, piston = bay["patterns"][32:34]
        self.assertEqual((slab["result"], slab["count"]), ("minecraft:wooden_slab@2", 6))
        self.assertEqual(slab["grid"], ["minecraft:planks@2"] * 3 + [None] * 6)
        self.assertEqual((piston["result"], piston["count"]), ("minecraft:piston@0", 1))
        plate = "thermalfoundation:material@32"
        self.assertEqual(piston["grid"], [slab["result"]] * 3 + [
            "minecraft:redstone@0", "immersiveengineering:material@1", "minecraft:redstone@0",
            "minecraft:stone@0", plate, "minecraft:stone@0"])
        self.assertEqual(recipes[plate], {"yieldPerOperation": 1, "ingredients": {"minecraft:iron_ingot@0": 1}})

        result, = [r for r in json.loads((root / "recursive-orders.json").read_text())["receipts"]
                   if r["item"] == piston["result"] and r["bytes"] == 92]
        self.assertEqual(result["received"], 2)
        self.assertEqual(result["jobs"][plate], 2)
        self.assertEqual(result["jobs"][slab["result"]], 6)
        self.assertEqual(result["jobs"]["immersiveengineering:material@1"], 2)
        self.assertEqual(result["jobs"]["minecraft:planks@2"], 6)
        self.assertEqual(result["remainder"], {"minecraft:planks@2": 4})

    def test_card_orders(self):
        root = Path(__file__).parent / "aster-drive-bank"
        data = json.loads((root / "recursive-orders.json").read_text())
        m = "appliedenergistics2:material@"
        for slot, cost in ((27, 123), (28, 115)):
            r, = [r for r in data["receipts"] if r["item"] == m + str(slot) and r["bytes"] == cost]
            self.assertEqual(r["jobs"][m + "25"], 1)
            self.assertEqual(r["withdrawals"][m + "23"], 1)
            self.assertEqual(r["jobs"]["thermalfoundation:material@160"], 6)
            if slot == 27:
                self.assertEqual(r["jobs"]["minecraft:chest@0"], 1)
                self.assertEqual(r["jobs"][m + "0"], 4)
                used = r["withdrawals"]
                self.assertEqual(9 * used["minecraft:iron_ingot@0"] + used["minecraft:iron_nugget@0"], 37)
            else:
                self.assertEqual(r["jobs"]["mekanism:enrichedalloy@0"], 2)
                self.assertEqual(r["jobs"]["mekanism:reinforcedalloy@0"], 1)

    def test_glass_change(self):
        root = Path(__file__).parent / "aster-drive-bank"
        bay = json.loads((root / "autocrafting.json").read_text())
        records = json.loads((root / "recursive-orders.json").read_text())
        dust = "appliedenergistics2:material@2"
        nether = "appliedenergistics2:material@3"
        crystal = "appliedenergistics2:material@0"
        quartz_glass = "appliedenergistics2:quartz_glass@0"
        previous = bay["previousGlassPattern"]
        current = bay["patterns"][5]
        self.assertEqual(current["result"], quartz_glass)
        self.assertEqual(current["grid"], [dust if x == nether else x for x in previous["grid"]])
        self.assertEqual(current["grid"].count(dust), 5)
        self.assertEqual(bay["patterns"][4]["grid"].count(nether), 4)
        self.assertEqual(Counter(previous["grid"]), records["previousGlassRecipe"]["ingredients"])
        runs = [r for r in records["receipts"] if quartz_glass in r["jobs"]]
        new = [r for r in runs if "patternVersion" not in r]
        self.assertLess(len(new), len(runs))
        self.assertTrue(any(r["withdrawals"].get(dust) == 10 for r in new))
        self.assertTrue(any(dust in r["jobs"] and crystal in r["jobs"]
                            and "appliedenergistics2:quartz_ore@0" in r["withdrawals"] for r in new))
        dye = bay["patterns"][4]
        for r in new:
            jobs = r["jobs"]
            # Glass uses only Certus. Count the dye separately on mixed machine orders.
            available = Counter(r["withdrawals"]) + Counter(jobs) - Counter(r["remainder"])
            self.assertEqual(available[nether], 4 * jobs.get(dye["result"], 0) // dye["count"])
            self.assertEqual(available[dust], 5 * jobs[quartz_glass] // current["count"])
        self.assertTrue(any(nether in r["jobs"] and dye["result"] in r["jobs"] for r in new))

    def test_fourth_row(self):
        root = Path(__file__).parent / "aster-drive-bank"
        bay = json.loads((root / "autocrafting.json").read_text())
        basic, advanced, expansion, capacity, chest = bay["patterns"][27:32]
        self.assertEqual([p["result"] for p in (basic, advanced, expansion, capacity)],
                         [f"appliedenergistics2:material@{i}" for i in (25, 28, 58, 27)])
        self.assertEqual(expansion["grid"], bay["patternExpansion"]["grid"])
        self.assertEqual(advanced["grid"][4], basic["result"])
        self.assertEqual(capacity["grid"][4], basic["result"])
        self.assertEqual(capacity["grid"][3], chest["result"])
        self.assertEqual(chest["result"], "minecraft:chest@0")
        log, plank = "minecraft:log@2", "minecraft:planks@2"
        self.assertEqual(chest["grid"], [log, plank, log, plank, "minecraft:iron_nugget@0",
                                         plank, log, plank, log])
        receipts = json.loads((root / "recursive-orders.json").read_text())["receipts"]
        order, = [r for r in receipts if r["bytes"] == 1019]
        self.assertEqual(order["received"], 4)
        self.assertEqual(order["withdrawals"]["appliedenergistics2:quartz_ore@0"], 5)
        self.assertEqual(order["remainder"], {"appliedenergistics2:material@0": 3,
                                               "thermalfoundation:material@160": 1})

    def test_furnace_lots(self):
        root = Path(__file__).parent / "aster-drive-bank"
        data = json.loads((root / "recursive-orders.json").read_text())
        runs = [r for r in data["receipts"] if r["item"] == "minecraft:furnace@0"]
        self.assertEqual([(r["received"], r["bytes"]) for r in runs], [(1, 35), (5, 231)])
        for row in runs:
            n = row["received"]
            self.assertEqual(row["withdrawals"]["minecraft:coal@0"], 9 * n)
            self.assertEqual(row["withdrawals"]["extrautils2:compressedcobblestone@0"], 4 * n)
            self.assertEqual(row["jobs"]["minecraft:coal_block@0"], n)

    def test_deep_interface(self):
        root = Path(__file__).parent / 'aster-drive-bank'
        data = json.loads((root / 'recursive-orders.json').read_text())
        run = next(r for r in data['receipts'] if r['bytes'] == 687)
        self.assertEqual(len(run['jobs']), 24)
        self.assertEqual(run['item'], 'appliedenergistics2:interface@0')
        for key in ('thermalexpansion:frame@0','extrautils2:machine@0','mekanism:basicblock@8',
                    'enderio:item_material@0','enderio:item_material@1'):
            self.assertNotIn(key, run['withdrawals'])
            self.assertEqual(run['jobs'][key], 1)
        self.assertEqual(run['jobs']['minecraft:dye@2'], 3)
        self.assertEqual(run['withdrawals']['minecraft:dye@2'], 1)
        self.assertEqual(run['withdrawals']['minecraft:cactus@0'], 3)
        self.assertEqual(run['jobs']['thermalfoundation:material@352'], 4)

    def test_second_cpu(self):
        root = Path(__file__).parent
        west = json.loads((root / 'me-hub/southwest-workshop/west-feed.json').read_text())
        cpu = west['cpu']
        def touches(p):
            return sum(abs(i-j) for i,j in zip(cpu['at'],p)) == 1
        self.assertEqual([p for p in west['path'] if touches(p)], [cpu['tap']])
        self.assertNotIn(cpu['at'], west['path'])
        self.assertEqual(cpu['mount'], [cpu['at'][0],cpu['at'][1]+1,cpu['at'][2]])
        self.assertEqual((cpu['channels'],cpu['extraCable'],cpu['bytes']),(1,0,8192))
        self.assertEqual(cpu['bytes'], 2 * cpu['bytesPerBlock'])
        extra = cpu['extension']
        self.assertEqual(extra['item'], cpu['item'])
        self.assertTrue(touches(extra['at']))
        self.assertEqual(extra['at'], [-5,-1,3])
        self.assertEqual(extra['mount'], [-5,0,3])
        self.assertFalse(any(sum(abs(a-b) for a,b in zip(pos,extra['at'])) < 2 for pos in west['path']))
        data = json.loads((root / 'aster-drive-bank/autocrafting.json').read_text())
        part, unit, storage, polished = data['patterns'][12:16]
        self.assertEqual(cpu['item'], 'appliedenergistics2:crafting_storage_4k@0')
        self.assertEqual(storage['result'], cpu['previousItem'])
        self.assertEqual(cpu['upgrade']['ingredients'][storage['result']], 1)
        self.assertEqual(cpu['upgrade']['component'][part['result']], 4)
        self.assertEqual(sum(cpu['upgrade']['component'].values()), 9)
        self.assertEqual(sum(cpu['upgrade']['ingredients'].values()), 9)
        for component in (unit,part):
            self.assertEqual(storage['grid'].count(component['result']), 1)
        self.assertEqual(part['grid'].count('appliedenergistics2:material@10'), 4)
        self.assertEqual(polished['grid'][4], 'contenttweaker:gp_powder@0')
        self.assertEqual(polished['grid'].count('minecraft:stone@0'), 8)
        self.assertEqual(polished['count'],4)

    def test_sag_inputs(self):
        bay = json.loads((Path(__file__).parent / 'aster-drive-bank' / 'autocrafting.json').read_text())
        simple_chassis = bay['patterns'][8]['result']
        gear, dark, mill = bay['patterns'][18:21]
        self.assertEqual(dark['grid'], [None, 'enderio:item_alloy_ingot@6', None,
                                      'enderio:item_alloy_ingot@6', gear['result'], 'enderio:item_alloy_ingot@6',
                                      None, 'enderio:item_alloy_ingot@6', None])
        forged = 'betternether:cincinnasite_forged@0'
        self.assertEqual(mill['grid'], ['thermalfoundation:material@352'] * 3 +
                         [forged, simple_chassis, forged, gear['result'], 'minecraft:piston@0', gear['result']])
        self.assertEqual(mill['result'], 'enderio:block_simple_sag_mill@0')

        final = bay['patterns'][21]
        steel = 'thermalfoundation:material@352'
        self.assertEqual(final['result'], 'enderio:block_sag_mill@0')
        self.assertEqual(final['grid'], [steel, steel, steel, mill['result'], bay['patterns'][3]['result'],
                                         mill['result'], dark['result'], 'enderio:item_alloy_ingot@0', dark['result']])

    def test_furnace_slab(self):
        bay = json.loads((Path(__file__).parent / 'aster-drive-bank' / 'autocrafting.json').read_text())
        slab = bay['patterns'][22]
        self.assertEqual((slab['result'], slab['count']), ('minecraft:stone_slab@3', 6))
        self.assertEqual(slab['grid'], ['minecraft:cobblestone@0'] * 3 + [None] * 6)

    def test_seeded_powder(self):
        root = Path(__file__).parent / 'aster-drive-bank'
        bay = json.loads((root / 'autocrafting.json').read_text())
        self.assertEqual(len(bay['patterns']), bay['patternExpansion']['enabled'])
        stone, gear = bay['patterns'][17:19]
        self.assertEqual(stone['grid'][4], None)
        self.assertEqual(stone['grid'].count('minecraft:stick@0'), 4)
        self.assertEqual(stone['grid'].count('minecraft:cobblestone@0'), 4)
        self.assertEqual(gear['grid'].count(stone['result']), 4)
        self.assertEqual(gear['grid'].count('thermalfoundation:material@160'), 4)
        self.assertEqual(gear['grid'][4], 'enderio:item_material@20')
        grout, powder = bay['patterns'][16], bay['inactivePowderTrial']
        self.assertCountEqual([k for k in grout['grid'] if k],
                              ['minecraft:gravel@0', 'minecraft:clay_ball@0', 'minecraft:sand@0'])
        self.assertEqual(grout['count'], 2)
        self.assertEqual(powder['output'], 'contenttweaker:gp_powder@0')
        self.assertEqual(powder['grid'].count(powder['output']), 1)
        self.assertEqual(powder['count'] - powder['grid'].count(powder['output']), 1)
        self.assertCountEqual([k for k in powder['grid'] if k and k != powder['output']],
                              ['minecraft:redstone@0','mekanism:otherdust@0',
                               'actuallyadditions:item_dust@7','minecraft:glowstone_dust@0'])

    def test_gear_delivery(self):
        from collections import Counter
        bay = json.loads((Path(__file__).parent / 'aster-drive-bank' / 'autocrafting.json').read_text())
        stone, gear = bay['patterns'][17:19]
        job = bay['gearOrder']
        self.assertEqual(job['received'], job['pending'][gear['result']])
        self.assertLessEqual(job['bytes'], bay['cpuBytes'])
        raw = Counter(gear['grid'])
        raw.update({k:n * raw[stone['result']] for k,n in Counter(stone['grid']).items() if k})
        self.assertEqual(raw.pop(stone['result']), job['pending'][stone['result']])
        steel = raw.pop('thermalfoundation:material@160')
        self.assertEqual(steel, job['pending']['thermalfoundation:material@160'])
        self.assertEqual(steel, 2 * job['pending']['immersiveengineering:material@17'])
        raw.update({'minecraft:iron_ingot@0':steel//2,'thermalfoundation:material@802':steel//2})
        self.assertEqual(dict(raw), job['storage'])

    def test_expansion(self):
        root = Path(__file__).parent / "aster-drive-bank"
        bay = json.loads((root / "autocrafting.json").read_text())
        card = bay["patternExpansion"]
        self.assertEqual((card["slots"], card["enabled"], card["extraChannels"]), ([0,1,2], 36, 0))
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

    def test_eighth_assembler(self):
        self.bay_table("Eighth", "**What still needs")

    def test_ninth_assembler(self):
        self.bay_table("Ninth", "An order for one Basic Gas Tank")

    def test_tenth_assembler(self):
        self.bay_table("Tenth", "All grids were checked")

    def test_fourteenth_assembler(self):
        self.bay_table("Fourteenth", "ME makes the Iron and Steel")

    def test_thirteenth_assembler(self):
        self.bay_table("Thirteenth", "ME only has a stock of")

    def test_twelfth_assembler(self):
        self.bay_table("Twelfth", "These recipes also draw on")

    def test_eleventh_assembler(self):
        self.bay_table("Eleventh", "Wooden recipes use Birch")

    def bay_table(self, bay, end):
        """The bay's table, the names and the recipe ledger describe the same 36 patterns."""
        root = Path(__file__).parent / "aster-drive-bank"
        recipes = json.loads((root / "recursive-orders.json").read_text())["recipes"]
        names = json.loads((root / "names.json").read_text())
        text = (root / "patterns.md").read_text()
        table = text.split(f"## {bay} assembler")[1].split(end)[0]
        rows = [r.split("|")[1:4] for r in table.splitlines() if re.match(r"\| \d+ \|", r)]
        self.assertEqual([int(r[0]) for r in rows], list(range(1, 37)))
        # Two tiers can share a display name, so compare by name and yield and accept any matching recipe.
        made = {}
        for key, recipe in recipes.items():
            made.setdefault((names[key], recipe["yieldPerOperation"]), []).append(recipe["ingredients"])
        words = {"three": 3}
        for _, output, grid in rows:
            count, name = re.match(r"\s*(?:(\d+) )?(.*?)\s*$", output).groups()
            self.assertIn((name, int(count or 1)), made)
            want = {}
            for part in re.sub(r"(Top|Middle|Bottom) row ", "", grid.strip().rstrip(".")).split(". "):
                for cell in part.split(", "):
                    n = 1
                    if cell.startswith("three "):
                        n, cell = words["three"], cell[6:]
                    elif cell.startswith("One "):
                        cell = cell[4:]
                    if cell == "empty":
                        continue
                    want[cell] = want.get(cell, 0) + n
            plural = {n + "s": n for n in ("Tin Plate", "Steel Plate", "Iron Plate", "Conduit Binder", "Dark Steel Ingot", "Stick",
                                          "Osgloglas Ingot", "Refined Obsidian Ingot", "Redstone Alloy Ingot", "Electrical Steel Ingot",
                                          "Vibrant Alloy Ingot", "Conductive Iron Ingot", "Memory Card", "Osmiridium Ingot",
                                          "Compressed Obsidian Block", "Empowered Emeradic Crystal", "Book", "Iron Ingot", "Blaze Rod",
                                          "Steel Ingot", "Oak Wood Slab", "Quartz Slab", "Open Ingot", "Open Block",
                                          "MV Wire Coil", "Lead Plate", "Dark Steel Block", "Diamond", "Glass Pane",
                                          "Crystalline Brown Slime Ingot", "Crafting Table", "Compressed Crafting Table",
                                          "Double Compressed Crafting Table", "Black Iron Slate", "Constantan Plate",
                                          "Iron Sheetmetal", "Redstone Conductance Coil", "Obsidian")}
            merged = {}
            for k, v in want.items():
                merged[plural.get(k, k)] = merged.get(plural.get(k, k), 0) + v
            options = [{names[i]: c for i, c in ing.items()} for ing in made[(name, int(count or 1))]]
            self.assertIn(merged, options, name)
