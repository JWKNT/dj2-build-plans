import json
from pathlib import Path
import unittest


class SouthWorks(unittest.TestCase):
    def test_alloy_return(self):
        root = Path(__file__).parent / "aster-drive-bank"
        shop = json.loads((root / "south-works.json").read_text())
        port = shop["alloyReturn"]
        self.assertTrue(port["blocking"])
        self.assertEqual(port["bottom"], "NONE")
        self.assertEqual(port["channel"], "GREEN")
        self.assertTrue(port["extract"]["sharesPower"])
        for machine, role, block, mode, signal in [
            ("machine", "extract", "enderio:block_enhanced_alloy_smelter@0", "INPUT", "IGNORE"),
            ("interface", "insert", "appliedenergistics2:interface@0", "OUTPUT", "NEVER")
        ]:
            x, y, z = port[machine]
            self.assertIn([[x, y, z], block], shop["positions"])
            end = port[role]
            self.assertEqual(end["at"], [x, y, z + 1])
            self.assertEqual((end["face"], end["mode"], end["signal"]), ("north", mode, signal))
        x, y, z = port["extract"]["at"]
        self.assertEqual(port["insert"]["at"], [x, y - 1, z])
        x, y, z = port["machine"]
        self.assertIn([[x, y + 1, z], "enderio:block_enhanced_alloy_smelter_top@0"], shop["positions"])
        trial = port["trial"]
        self.assertEqual(trial["pending"]["enderio:item_alloy_ingot@0"], 6)
        self.assertEqual(trial["pending"]["thermalfoundation:material@160"], 6)
        self.assertTrue(trial["storage"].keys().isdisjoint(trial["pending"]))

    def test_menril_return(self):
        root = Path(__file__).parent / "aster-drive-bank"
        shop = json.loads((root / "south-works.json").read_text())
        rules = json.loads((root / "recursive-orders.json").read_text())["recipes"]
        station = shop["menril"]
        x, y, z = station["interface"]
        self.assertEqual(station["transposer"], [x, y+1, z])
        self.assertEqual(station["basin"], [x+1, y+1, z])
        self.assertIsNone(station["cast"])
        self.assertEqual(station["hopper"], [x+1, y, z])
        self.assertEqual(station["hopperFacing"], "west")
        self.assertEqual(station["output"], "east")
        self.assertEqual(station["interfaceOutput"], "up")
        run = [station["feed"]] + station["energyConduit"] + [station["transposer"]]
        for a, b in zip(run, run[1:]):
            self.assertEqual(sum(abs(i-j) for i, j in zip(a, b)), 1)
        net = station["network"]
        line = [net["tap"]] + net["glassCable"] + [station["interface"]]
        self.assertEqual(len(set(map(tuple, line))), 11)
        self.assertNotIn(net["transportToAvoid"], line)
        self.assertEqual(net["anchor"], {"at": line[-2], "face": "west"})
        for a, b in zip(line, line[1:]):
            self.assertEqual(sum(abs(i-j) for i, j in zip(a, b)), 1)
        result = station["result"]
        self.assertEqual(rules[result], {"ingredients": station["ingredients"], "yieldPerOperation": 1})
        self.assertEqual(rules["integrateddynamics:crystalized_menril_chunk@0"],
                         {"ingredients": {result: 1}, "yieldPerOperation": 9})

    def test_template(self):
        root = Path(__file__).parent / 'aster-drive-bank'
        data = json.loads((root / 'south-works.json').read_text())
        gp = data['circuit']
        self.assertEqual(gp['gross'] - gp['limit'], gp['net'])
        self.assertEqual(gp['seed'], gp['output'])
        self.assertNotIn(gp['output'], gp['inputs'])
        self.assertCountEqual([k for k in gp['template'] if k], gp['inputs'] + [gp['seed']])
        self.assertEqual(len(set(gp['inputs'])), 4)
        self.assertTrue(set(map(tuple, gp['sharedWithPower'])) <= set(map(tuple, gp['behind'])))
        placements = [point for point, item in data['positions']]
        self.assertEqual(len(placements), len(set(map(tuple, placements))))
        self.assertNotIn([16, -4, 16], placements + gp['cable'])
        self.assertIn(gp['interface'], placements)
        rf = data['rf']
        self.assertIn(rf['crafter'], placements)
        self.assertNotIn(rf['crafter'], gp['cable'])
        self.assertEqual(rf['interface'], gp['interface'])
        self.assertEqual(rf['crafter'][1], gp['interface'][1]+1)
        self.assertEqual(rf['rear'][2], rf['crafter'][2]+1)
        self.assertIn(gp['output'], rf['inputs'])
        self.assertEqual(len(rf['inputs']), 3)
        self.assertTrue(rf['selfFeed'])
        trial = rf['trial']
        cycles = trial['GP'][0]-trial['GP'][1]
        self.assertEqual(cycles, trial['wear'][1]-trial['wear'][0])
        self.assertEqual(cycles * rf['count'], sum(trial['requests']))
        self.assertEqual(cycles * rf['count'], trial['RF'][1]-trial['RF'][0])
        for run in [gp['behind'], gp['cable'] + [gp['interface']]]:
            for a, b in zip(run, run[1:]):
                self.assertEqual(sum(abs(u-v) for u, v in zip(a,b)), 1)

        buffer, crafter, outlet = gp['connections']
        self.assertEqual(buffer['insert'], crafter['extract'])
        self.assertEqual(buffer['extract'], crafter['insert'])
        self.assertEqual(buffer['extract'], outlet['insert'])
        self.assertNotEqual(buffer['insert'], buffer['extract'])
        self.assertIsNone(outlet['extract'])
        self.assertGreater(crafter['priority'], outlet['priority'])
        self.assertEqual(crafter['count'], gp['limit'])
        self.assertEqual(crafter['allowed'], gp['seed'])
        self.assertEqual(crafter['filter'], gp['filter'])
        self.assertTrue(buffer['always'] and crafter['always'])
        self.assertEqual(len(gp['cable']), 3)
        self.assertTrue(set(map(tuple, gp['cable'])).isdisjoint(map(tuple, placements)))

        jobs = gp['orders']
        self.assertEqual([job['request'] for job in jobs], [1, 4, 1])
        for job in jobs:
            self.assertEqual(job['after'] - job['before'], job['request'])
        self.assertEqual(set(jobs[-1]['made']) | set(jobs[-1]['storage']),
                         set(gp['inputs']) | {gp['output'], 'minecraft:diamond@0', 'actuallyadditions:item_misc@5'})

    def test_redstone_infuser(self):
        root = Path(__file__).parent / 'aster-drive-bank'
        shop = json.loads((root / 'south-works.json').read_text())
        book = json.loads((root / 'recursive-orders.json').read_text())
        stations = shop['infusers']
        self.assertEqual([u['at'] for u in stations], [[12,-5,16],[13,-6,16],[14,-5,16]])
        self.assertEqual([(u['energy'],u['speed'],u['ticks']) for u in stations],
                         [(4,0,200),(8,8,20),(4,1,149)])
        for u in stations:
            self.assertIn([u['at'],'mekanism:machineblock@8'], shop['positions'])
        red = shop['redstoneInfuser']
        self.assertEqual(red['interface'], [12,-4,16])
        self.assertIn([red['interface'],'appliedenergistics2:interface@0'], shop['positions'])
        self.assertEqual((red['stockSlot'],red['stock'],red['perDisc']),
                         (1,'mekanism:compressedredstone@0',8))
        self.assertEqual([p['slot'] for p in red['patterns']], [1,2])
        for row in red['patterns']:
            self.assertEqual(book['recipes'][row['output']],
                             dict(yieldPerOperation=1,ingredients={row['input']:1}))
        circuit = red['patterns'][1]
        self.assertEqual(circuit['output'], 'mekanism:controlcircuit@0')
        self.assertEqual(circuit['input'], 'mekanism:ingot@1')
        orders = [r for r in book['receipts'] if r['item']==circuit['output']]
        self.assertEqual([r['count'] for r in orders], [1,2])
        for r in orders:
            self.assertEqual(r['withdrawals'], {circuit['input']:r['count']})
            self.assertEqual(r['received'], r['count'])
