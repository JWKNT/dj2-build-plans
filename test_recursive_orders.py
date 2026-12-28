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
        self.assertEqual(sorted(r["bytes"] for r in records["receipts"]), [11, 13, 17, 20, 35, 40, 76, 133, 231, 255, 295, 339, 385, 406, 408, 476, 486, 494, 502, 629, 687, 744, 1350])
        west = json.loads((root.parent / "me-hub/southwest-workshop/west-feed.json").read_text())
        for receipt in records["receipts"]:
            if receipt["item"] == "enderio:block_sag_mill@0":
                self.assertGreater(receipt["bytes"], bay["cpuBytes"])
                self.assertLessEqual(receipt["bytes"], west["cpu"]["bytes"])
                self.assertEqual(len(receipt["jobs"]), 25)
                self.assertEqual(receipt["jobs"]["enderio:block_simple_sag_mill@0"], 1)
                self.assertEqual(receipt["withdrawals"]["enderio:block_simple_sag_mill@0"], 1)
                self.assertEqual(receipt["jobs"]["thermalfoundation:material@160"], 34)
            else:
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
            expected = {"thermalfoundation:material@160": 1} if receipt["bytes"] in (133, 255, 295, 406, 486, 494, 629, 687, 744) else {}
            if receipt["bytes"] == 1350:
                expected["minecraft:stick@0"] = 2
            if receipt["bytes"] == 744:
                expected["minecraft:quartz@0"] = 1
            if receipt["bytes"] == 476:
                self.assertEqual(jobs["minecraft:quartz@0"], 12)
                expected["minecraft:quartz@0"] = 5
            if receipt["bytes"] == 231:
                self.assertEqual(jobs["immersiveengineering:material@1"], 5)
                self.assertEqual(jobs["minecraft:stone_slab@3"], 6)
                expected["minecraft:stone_slab@3"] = 1
            self.assertEqual(receipt["remainder"], expected)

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
        self.assertEqual((cpu['channels'],cpu['extraCable'],cpu['bytes']),(1,0,4096))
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
        self.assertEqual(len(bay['patterns'])+2, bay['patternExpansion']['enabled'])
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
        self.assertEqual((card["slots"], card["enabled"], card["extraChannels"]), ([0,1], 27, 0))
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
