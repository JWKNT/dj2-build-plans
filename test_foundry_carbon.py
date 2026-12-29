import json
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent / 'aster-foundry'


def read(name):
    return json.loads((HERE / (name + '.json')).read_text())


class FoundryTests(unittest.TestCase):
    def setUp(self):
        self.routes = read('routing-study')['banks']
        self.shell = {tuple(r[:3]) for r in read('plan')['blocks']}
        equipment = read('equipment')
        self.at = {tuple(r['position']): r for r in equipment['installed']}
        self.trim = {tuple(r['position']): r for r in equipment['trim']}
        self.assertEqual(len(self.at), len(equipment['installed']))
        self.assertEqual(len(self.trim), len(equipment['trim']))

    def test_power_and_access(self):
        # The E39 installation replaces two graphite tiles from the original shell.
        changes = read('separator')['changes']
        self.assertEqual([row['position'] for row in changes], [[39, 0, -6], [39, 1, -6]])
        original = read('plan')
        cells = {tuple(v[:3]): v[3] for v in original['blocks']}
        for row in changes:
            q = tuple(row['position'])
            block = original['palette'][cells[q]]
            self.assertEqual(row['replace'], f"{block['id']}@{block['meta']}")
            self.shell.remove(q)
        occupied = self.shell | set(self.at) | set(self.trim)
        self.assertEqual(len(occupied), len(self.shell) + len(self.at) + len(self.trim))
        for bank in self.routes.values():
            for p in map(tuple, bank['installed']['cable_cells']):
                self.assertNotIn(p, occupied)
                occupied.add(p)
        for r in self.at.values():
            for field in ['access', 'keep_clear']:
                if field in r:
                    self.assertNotIn(tuple(r[field]), occupied)
        for x in range(32, 40):
            self.assertIn([x, 0, -6], self.routes['ore']['installed']['cable_cells'])
        for x in range(35, 40):
            self.assertEqual(self.at[x, 1, -6]['power'], [x, 0, -6])
        self.assertIn((40, 0, -6), self.shell)
        self.assertNotIn((40, 1, -6), occupied)
        self.assertIn((39, 2, -6), self.shell)

    def test_carbon_route(self):
        bank = self.routes['steel']
        path = bank['installed']['item_flow']['carbon_route']
        self.assertEqual(path, [[36, 1, 6], *bank['item_conduit'], [34, 2, 7]])
        for a, b in zip(path, path[1:]):
            self.assertEqual(sum(abs(i - j) for i, j in zip(a, b)), 1)
        for pos in path[1:-1]:
            self.assertEqual(self.at[tuple(pos)]['name'], 'Item Conduit')
        servo = self.at[36, 1, 7]['extract']
        self.assertEqual(servo['filter'], 'enderio:item_basic_item_filter@0')
        self.assertEqual(servo['face'], 'north')
        self.assertEqual(servo['allow'], ['mekanism:compressedcarbon@0'])
        self.assertEqual(servo['redstone'], 'ignored')
        for x in (33, 34):
            self.assertEqual(self.at[x, 1, 7]['name'], 'Item Conduit')
            self.assertEqual(self.at[x, 1, 7]['destination'], [x, 1, 6])
            self.assertEqual(self.at[x, 1, 6]['infusion_input'], 'south')
        for x in (32, 33, 34):
            self.assertEqual(self.at[x, 1, 6]['item_eject'], 'west')
        self.assertTrue(self.at[31, 1, 6]['item_locked'])

    def test_automatic_birch(self):
        overlay = read('carbon-feed')
        network = overlay['network']
        control = network['control']
        self.assertEqual(control['material'], 'minecraft:log@2')
        self.assertEqual(control['atLeast'], 1025)
        self.assertEqual(control['bus'], 'down')
        self.assertEqual(control['trigger'], 'HIGH_SIGNAL')
        self.assertEqual(control['busMode'], control['trigger'])
        self.assertEqual(control['card'], 'appliedenergistics2:material@26')
        self.assertEqual(network['exportBusAt'], [35, 5, 7])
        self.assertEqual(network['glassCable'][-1], network['exportBusAt'])
        chamber = self.at[35, 3, 7]
        self.assertEqual(chamber['item'], 'mekanism:machineblock@0')
        self.assertEqual((chamber['input'], chamber['output']), ('up', 'down'))
        self.assertTrue(chamber['autoEject'])
        paths = overlay['paths']
        self.assertEqual(len(paths), 2)
        for x, path in zip((33, 34), paths):
            self.assertEqual(path[:2], [[35, 3, 7], [35, 2, 7]])
            self.assertEqual(path[-2:], [[x, 1, 7], [x, 1, 6]])
            for q in path[1:-1]:
                self.assertEqual(self.at[tuple(q)]['name'], 'Item Conduit')
            cap = self.at[x, 1, 7]['filter']
            self.assertEqual((cap['face'], cap['stock']), ('north', 4))
            self.assertEqual(cap['item'], 'enderio:item_limited_item_filter@0')
        kiln = self.at[35, 4, 7]
        self.assertEqual(kiln['item'], 'mekanism:machineblock@10')
        self.assertEqual((kiln['input'], kiln['output'], kiln['autoEject']), ('up','down',True))
        self.assertTrue(overlay['birchTrial']['automatic'])
        self.assertTrue(overlay['birchTrial']['cutoffTest'])
        self.assertEqual(overlay['conversion'], ['minecraft:log@2','minecraft:coal@1','mekanism:compressedcarbon@0'])
        self.assertEqual(self.routes['steel']['installed']['birch_control'], network)
        power = overlay['power']
        self.assertEqual(power['cables'][-1], kiln['power'])
        self.assertIn(power['start'], [r['position'] for r in read('obsidian')['changes']])
        self.assertEqual(power['cables'][-2], chamber['power'])
        self.assertEqual(power['cables'][0], power['replaceFloor'])
        self.assertEqual(len(power['cables']), 6)
        occupied = (self.shell - {tuple(power['replaceFloor'])}) | set(self.at) | set(self.trim)
        self.assertEqual(power['sharedWithItems'], [[36,1,7],[36,2,7]])
        self.assertEqual(power['materials'], ['mekanism:transmitter@0']*2+['enderio:item_power_conduit@0']*4)
        self.assertEqual(overlay['commissioning']['afterSecondWithdrawal'], [4,4])
        self.assertEqual(overlay['keepClearCells'], [[33,2,7],[35,1,7]])
        self.assertEqual(power['secondFloor'], [36,0,7])
        self.assertEqual(power['cables'][1], power['secondFloor'])
        occupied.discard(tuple(power['secondFloor']))
        obs = {tuple(r['position']): r['item'] for r in read('obsidian')['changes']}
        self.assertEqual(obs[36,0,7], power['materials'][1])
        self.assertEqual(overlay['adjacentSmartCable'], [[37,h,7] for h in range(2,5)])
        for q in overlay['adjacentSmartCable']:
            self.assertEqual(obs[tuple(q)], 'appliedenergistics2:part@56')
            self.assertNotIn(q, power['cables'])
        for q in overlay['keepClearCells']:
            self.assertNotIn(tuple(q), occupied)
        for q in power['cables'] + network['glassCable']:
            if q in power['sharedWithItems']:
                self.assertEqual(self.at[tuple(q)]['sharedWith'], 'enderio:item_power_conduit@0')
                self.assertEqual(self.at[tuple(q)]['item'], 'enderio:item_item_conduit@0')
                continue
            self.assertNotIn(tuple(q), occupied)
            occupied.add(tuple(q))
        for path in [*paths, overlay['manualEntry'],
                     [power['start'], *power['cables'][:-1], chamber['position']],
                     [power['start'], *power['cables'], kiln['position']],
                     [network['existing'], *network['glassCable'], kiln['position'], chamber['position']]]:
            self.assertEqual(len(path), len(set(map(tuple, path))))
            for a, b in zip(path, path[1:]):
                self.assertEqual(sum(abs(x-y) for x, y in zip(a, b)), 1)

    def test_front_test(self):
        t = self.at[36, 1, 6]['load_test']
        self.assertEqual(t['steel_returned'], 8)
        self.assertEqual(t['iron_before'] - t['iron_after'], t['steel_returned'])
        self.assertEqual(t['enriched_before'], t['enriched_after'])
        self.assertEqual(t['carbon_before'], t['carbon_after'])
        self.assertEqual(t['mekanism:compressedcarbon@0'], 2)

    def test_signs_and_panels(self):
        for x in (37, 38):
            self.assertEqual(self.trim[x, 1, 6]['item'], 'chisel:tyrian@11')
        for x in (31, 35, 36):
            self.assertEqual(self.trim[x, 2, 5]['item'], 'minecraft:wall_sign@2')
        for (x, h, z), row in self.trim.items():
            if 'text' in row:
                self.assertEqual(len(row['text']), 4)
                self.assertIn((x, h, z + (1 if z > 0 else -1)), self.shell)

    def test_drawings(self):
        for f in HERE.glob('*.svg'):
            ET.parse(f)
        for f in ('north-bank.svg', 'steel-bank.svg', 'cutaway.svg'):
            text = (HERE / f).read_text()
            self.assertNotIn('>Spare<', text)
            self.assertNotIn('Future refill', text)
