from collections import Counter
from pathlib import Path
import json
import unittest

DIR = Path(__file__).resolve().parent / 'aster-foundry'


class OreReturn(unittest.TestCase):
    def test_ore_filter_samples(self):
        bank = json.loads((DIR / 'equipment.json').read_text())['installed']
        unit, = (m for m in bank if m['position'] == [31, 1, -7])
        mesh = unit['filter']
        recipes = json.loads((DIR / 'ore-recipes.json').read_text())['allow']
        self.assertNotIn('servo', unit)
        self.assertEqual(unit['conduit'], 'enderio:item_item_conduit@0')
        self.assertEqual((unit['south'], unit['east']), ('INPUT', 'OUTPUT'))
        self.assertEqual(mesh['item'], 'enderio:item_big_item_filter@0')
        self.assertEqual(mesh['mode'], 'allowlist')
        self.assertFalse(mesh['matchOreDictionary'])
        self.assertEqual(mesh['redstone'], 'ignored')
        self.assertTrue(mesh['matchMetadata'])
        self.assertEqual(len(mesh['allow']), 15)
        self.assertEqual(set(mesh['allow']), {r['item'] for r in recipes})
        self.assertTrue(set(mesh['allow']).isdisjoint(mesh['rejected']))
        self.assertIn('draconicevolution:draconium_ore@2', mesh['rejected'])
        self.assertIn('draconicevolution:draconium_ore@1', mesh['allow'])
        tin = mesh['tinTrial']
        self.assertIn(tin['ore'], mesh['allow'])
        self.assertNotIn(tin['held'], mesh['allow'])
        self.assertEqual(tin['meIngots'][1] - tin['meIngots'][0], 2 * tin['count'])
        trial = mesh['legacyCopperTrial']
        self.assertIn(trial['held'], mesh['rejected'])
        recipe, = (r for r in recipes if r['item'] == trial['ore'])
        self.assertEqual(trial['meCopperAfter'] - trial['meCopperBefore'],
                         recipe['enrichment']['yield_per_input'] * recipe['smelting']['yield_per_input'])

    def test_gold_feed(self):
        gold = json.loads((DIR / 'gold-feed.json').read_text())
        bank = json.loads((DIR / 'equipment.json').read_text())['installed']
        hopper, = [r for r in bank if r['position'] == gold['path'][0]]
        self.assertNotIn('servo', hopper)
        self.assertEqual(hopper['item'], 'minecraft:hopper@3')
        self.assertEqual(hopper['item'], gold['receiver']['item'])
        self.assertEqual(hopper['facing'], 'south')
        self.assertEqual(gold['receiver']['inputs'], ['east', 'west'])
        self.assertEqual(gold['export']['face'], 'west')
        self.assertEqual(gold['port'], [33, 1, -7])
        self.assertEqual(gold['path'][0], [32, 1, -7])
        self.assertEqual(gold['emitter']['face'], 'down')
        for part in ('export', 'emitter'):
            self.assertEqual(gold[part]['filter'], 'minecraft:gold_ore@0')
            self.assertEqual(gold[part]['mode'], 'HIGH_SIGNAL')
        self.assertEqual(gold['channels']['before'] + 2, gold['channels']['after'])
        self.assertLess(gold['channels']['after'], 8)
        self.assertEqual(gold['removed_facades'], dict(up='chisel:tyrian@15', north='chisel:tyrian@15'))
        run = gold['hopperTrial']
        self.assertEqual(run['restoredTrigger'], gold['emitter']['atLeast'])
        self.assertEqual(run['channels'], gold['channels']['after'])
        self.assertEqual(run['ingots'][1]-run['ingots'][0], 2*(run['ore'][0]-run['ore'][1]))
        self.assertTrue(run['cleared'])
        test = gold['trial']
        raw = test['ore'][0] - test['ore'][1]
        self.assertEqual(test['ingots'][1] - test['ingots'][0], raw * 2)
        self.assertEqual(gold['emitter']['atLeast'] - raw, 16)

    def test_pulverizer(self):
        equipment = json.loads((DIR / 'equipment.json').read_text())['installed']
        routing = json.loads((DIR / 'routing-study.json').read_text())['banks']['ore']['installed']['machines']
        for rows in (equipment, routing):
            mill, = (m for m in rows if m['position'] == [38, 1, -6])
            self.assertEqual(mill['item'], 'thermalexpansion:machine@1')
            self.assertEqual(mill['tier'], 'Hardened')
            self.assertEqual(mill['ratedRFPerTick'], 60)
            self.assertEqual(mill['chargedRF'], 60000)
            self.assertEqual(mill['augment'], 'thermalexpansion:augment@128')
            self.assertEqual(mill['blackQuartzTest'], {'ore': 2, 'crystals': 4})
            trial = mill['quartzTest']
            self.assertEqual(trial['count'], 2)
            self.assertEqual(trial['output'], 'appliedenergistics2:material@3')
            self.assertLess(trial['coilTicks'], trial['hardenedTicks'])
            self.assertLess(trial['coilSeconds'], trial['hardenedSeconds'])
            self.assertLess(trial['hardenedTicks'], trial['basicTicks'])
            self.assertLess(trial['hardenedSeconds'], trial['basicSeconds'])

    def test_induction_augment(self):
        iron = json.loads((DIR / 'iron-feed.json').read_text())
        self.assertEqual(iron['controls']['postPlatinumCheck']['finalRawOre'], iron['controls']['reserve'])
        machine = iron['smelter']
        self.assertEqual(machine['augment'], 'thermalexpansion:augment@128')
        previous = iron['hardened']['withCoil']
        self.assertEqual(previous['ratedRFPerTick'], 60)
        self.assertEqual(previous['chargedRF'], 2 * iron['hardened']['bufferFE'])
        self.assertEqual(machine['tier'], 'Reinforced')
        self.assertEqual(machine['tier'], machine['level'])
        self.assertGreater(machine['ratedRFPerTick'], previous['ratedRFPerTick'])
        self.assertEqual(machine['chargedRF'], 1000 * machine['ratedRFPerTick'])
        self.assertEqual(machine['kit']['pattern'], ['PPP', 'PZP', 'RRR'])
        self.assertTrue(machine['manualTrialBeforeUpgrade']['resumedFeed'])
        self.assertEqual(machine['augmentCount'], 2)
        self.assertEqual(machine['ratedRFPerTick'], 120)
        duct = iron['duct']
        self.assertEqual(duct['servo']['item'], 'thermaldynamics:servo@3')
        self.assertEqual(duct['servo']['pull'], 1)
        self.assertEqual(duct['servo']['mode'], 'HIGH')
        self.assertEqual(duct['servo']['delayTicks'], 10)
        for row in duct['trayTrials']:
            self.assertEqual(row['meanTicks'], sum(row['smeltGaps']) / 4)
            self.assertEqual([row['finishSand'],row['finishOre']], [64,0])
        final = machine['loadedTrial']
        ticks = sum(final['gapTicksByRun'], [])
        self.assertEqual(final['meanTicks'], round(sum(ticks)/len(ticks), 2))
        self.assertEqual(final['finalRawOre'], iron['controls']['reserve'])
        dual = machine['reinforcedServoTrial']
        values = sum(dual['gapTicksByRun'], [])
        self.assertGreaterEqual(len(values), 6)
        self.assertTrue(all(x > 0 for x in values))
        self.assertEqual(dual['meanTicks'], round(sum(values)/len(values),2))
        self.assertEqual(dual['finalRawOre'], iron['controls']['reserve'])
        trial = machine['singleCoil']['loadedTrial']
        gaps = trial['gapTicksByRun']
        self.assertEqual([len(run) for run in gaps], [7, 7, 8])
        self.assertEqual(trial['meanTicks'], round(sum(map(sum, gaps)) / 22, 2))
        self.assertEqual(trial['finalRawOre'], iron['controls']['reserve'])
        equipment = json.loads((DIR / 'equipment.json').read_text())['installed']
        routing = json.loads((DIR / 'routing-study.json').read_text())['banks']['ore']['installed']['machines']
        for rows in (equipment, routing):
            smelter, = (m for m in rows if m['position'] == [36, 1, -6])
            for field in ('tier', 'augment', 'augmentCount', 'ratedRFPerTick', 'chargedRF'):
                self.assertEqual(machine[field], smelter[field])

    def test_parallel_smelting(self):
        bank = json.loads((DIR / 'equipment.json').read_text())
        feed = json.loads((DIR / 'routing-study.json').read_text())['banks']['ore']['installed']
        recipe = json.loads((DIR / 'ore-recipes.json').read_text())
        self.assertEqual([34, 1, -6], json.loads((DIR / 'ore-return.json').read_text())['end']['crate'])
        for x, mode, side in [(32, 1, 'north'), (33, 0, 'west')]:
            factory, = (m for m in bank['installed'] if m['position'] == [x, 1, -6])
            self.assertEqual(factory['name'], recipe['machines'][x - 32])
            self.assertEqual(factory['upgrades'], {'speed': 8, 'energy': 8})
            self.assertIn([x, 0, -6], feed['cable_cells'])
            routed, = (m for m in feed['machines'] if m['position'] == factory['position'])
            for machine in (factory, routed):
                self.assertEqual(machine['item'], 'mekanism:machineblock@5')
                self.assertEqual(machine['recipeType'], mode)
                self.assertEqual(machine['lanes'], 3)
                self.assertEqual(machine['power_from'], 'down')
                self.assertEqual(machine['item_input'], [side])
                self.assertEqual(machine['item_eject'], 'east')
                self.assertTrue(machine['auto_eject'] and machine['sorting'])

    def test_steel_cycles(self):
        bank = json.loads((DIR / 'equipment.json').read_text())
        for x in (32, 33, 34):
            machine, = (m for m in bank['installed'] if m['position'] == [x, 1, 6])
            self.assertEqual(machine['upgrades'], {'speed': 8, 'energy': 8})
            self.assertEqual(machine['cycleTicks'], 20)
            self.assertEqual(machine['item_eject'], 'west')

        carbon = [m for m in bank['installed'] if m['position'] in ([35, 3, 7], [35, 4, 7])]
        self.assertEqual(len(carbon), 2)
        for stage in carbon:
            self.assertEqual(stage['upgrades'], {'speed': 4, 'energy': 4})
            self.assertEqual(stage['cycleTicks'], 63)
            self.assertEqual(stage['output'], 'down')
            self.assertTrue(stage['autoEject'])
            self.assertLess(2 * stage['cycleTicks'], 8 * machine['cycleTicks'])
        trial = bank['batchTests']['matchedSteel']
        self.assertEqual(len(trial['completionSeconds']), 8)
        self.assertLessEqual(trial['completionSeconds'][-1], trial['elapsedSeconds'])
        self.assertLess(trial['elapsedSeconds'], bank['batchTests']['balancedSteel']['elapsedSeconds'])

    def test_compactor(self):
        bank = json.loads((DIR / 'equipment.json').read_text())
        machine, = (m for m in bank['installed'] if m['position'] == [35, 1, -6])
        self.assertEqual(machine['die'], 'GEAR')
        self.assertEqual(machine['augment'], 'thermalexpansion:augment@337')
        self.assertEqual(machine['tier'], 'Hardened')
        basic, hardened = machine['gearRuns']
        self.assertEqual(hardened['rated'], machine['ratedRFPerTick'])
        self.assertLess(hardened['ticks'], basic['ticks'])
        for trial in [basic, hardened]:
            self.assertEqual(trial['gears'] * 4, trial['tin'])
            self.assertGreaterEqual(trial['ticks'] * trial['rated'], trial['gears'] * 4000)

    def test_obsidian_order(self):
        plan = json.loads((DIR / 'obsidian.json').read_text())
        changes = {tuple(r['position']): r for r in plan['changes']}
        me = changes[37, 1, 7]
        self.assertEqual(me['item'], 'appliedenergistics2:interface@0')
        self.assertEqual(me['processing']['slot'], 1)
        trial = plan['service']['meTrial']
        # The first live order ran with Netherrack. The pattern takes Cobblestone now.
        self.assertEqual(trial['storage'], {'minecraft:netherrack@0': 1})
        self.assertEqual(me['processing']['inputs'], {'minecraft:cobblestone@0': 1})
        self.assertEqual(trial['pending'], me['processing']['outputs'])
        self.assertGreater(trial['bytesUsed'], 0)
        line = changes[38, 1, 7]['itemConduit']
        self.assertEqual(line['north'], 'extract only, ignore redstone')
        self.assertEqual(line['west'], 'insert only')
        prev = plan['cableSource']
        for step in [[36,5,7]] + [[37,y,7] for y in range(5, 0, -1)]:
            self.assertEqual(sum(abs(a-b) for a,b in zip(prev,step)), 1)
            if step[1] > 1:
                self.assertEqual(changes[tuple(step)]['item'], 'appliedenergistics2:part@56')
            prev = step
        self.assertEqual(prev, me['position'])

    def test_obsidian_pair(self):
        plan = json.loads((DIR / 'obsidian.json').read_text())
        changes = {tuple(r['position']): r for r in plan['changes']}
        self.assertEqual(len(changes), 13)
        self.assertEqual(len(changes), len(plan['changes']))
        self.assertFalse(set(map(tuple, plan['keepClear'])) & changes.keys())
        self.assertNotIn((36, 1, 7), changes)
        for x in (37, 38):
            self.assertEqual(changes[x, 0, 6]['item'], 'mekanism:transmitter@0')
            self.assertEqual(changes[x, 1, 6]['access'], [x, 1, 4])
            self.assertIn([x, 1, 8], plan['keepClear'])
            self.assertTrue(all(changes[x, y, 6]['installed'] for y in (0, 1)))
        self.assertEqual(changes[37, 1, 6]['augment'], 'thermalexpansion:augment@352')
        self.assertEqual(changes[37, 1, 6]['sides'], [0, 0, 0, 1, 0, 2])
        self.assertEqual(changes[38, 1, 6]['selected'], 'minecraft:obsidian@0')
        self.assertEqual(changes[38, 1, 6]['sides'], [0, 0, 0, 4, 1, 0])
        self.assertEqual(changes[37, 1, 6]['fluid']['east'], 'lava out')
        self.assertEqual(changes[38, 1, 6]['fluid'], {'west': 'lava in', 'south': 'water in'})
        water = changes[38, 1, 7]
        self.assertEqual(water['item'], 'enderio:block_conduit_bundle@0')
        self.assertNotIn('servo', water)
        line = water['conduit']
        self.assertEqual(line['item'], 'enderio:item_liquid_conduit@1')
        self.assertEqual(line['up'], 'extract water, ignore redstone')
        self.assertEqual(line['north'], 'insert only')
        for q in line['access'].values():
            self.assertIn(q, plan['keepClear'])
        run = plan['service']['commissioning']
        self.assertEqual((run['netherrack'], run['obsidian'], run['waterAfterRun_mB']), (1, 1, 4000))
        self.assertEqual(changes[38, 2, 7]['item'], 'roots:unending_bowl@0')

        self.assertTrue(all(row['installed'] for row in changes.values()))
        self.assertEqual([s['position'] for s in plan['signs']], [[37, 2, 5], [38, 2, 5]])
        for sign in plan['signs']:
            self.assertEqual(len(sign['lines']), 4)
            self.assertTrue(all(len(line) <= 15 for line in sign['lines']))
        self.assertEqual([(t['netherrack'], t['obsidian']) for t in plan['trials']], [(1, 1), (16, 16)])
        self.assertEqual(plan['service']['waterAfterRun_mB'], 4000)

    def test_clearance(self):
        p = json.loads((DIR / 'ore-return.json').read_text())
        path = [tuple(q) for q in [p['source'], *p['route']]]
        self.assertEqual(path[0], (28, -1, 4))
        self.assertEqual(len(set(path)), 20)
        self.assertEqual(len(path), p['count'] + 1)
        for a, b in zip(path, path[1:]):
            self.assertEqual(sum(abs(x-y) for x, y in zip(a, b)), 1)
        self.assertFalse(set(path) & {tuple(q[:3]) for q in p['preserve'] + p['keep_clear']})
        self.assertEqual(p['end']['face'], 'south')
        x, h, z = path[-1]
        self.assertEqual([x, h, z+1], p['end']['crate'])
        self.assertEqual(p['end']['part'], 'appliedenergistics2:part@240')
        self.assertEqual(p['remove'], [[34, 0, -7, 'chisel:tyrian@13']])
        self.assertEqual(p['preserve'], [[x, 0, -6, 'mekanism:transmitter@0'] for x in range(32, 39)])

    def test_steel_branch(self):
        plan = json.loads((DIR / 'ore-return.json').read_text())
        bank = json.loads((DIR / 'equipment.json').read_text())
        branch = plan['steelBranch']
        self.assertIn(branch['source'], plan['route'])
        path = [branch['source'], *branch['route']]
        self.assertEqual(len(set(map(tuple, path))), len(path))
        for a, b in zip(path, path[1:]):
            self.assertEqual(sum(abs(x-y) for x, y in zip(a, b)), 1)
        self.assertEqual([p for p in path if p[1] == 0], branch['floorReplacements'])
        self.assertFalse(set(map(tuple, path[1:])) & set(map(tuple, plan['route'])))
        bus = branch['end']
        self.assertEqual(bus['at'], path[-1])
        self.assertEqual(bus['part'], plan['end']['part'])
        self.assertEqual(bus['face'], 'up')
        x, h, z = path[-1]
        self.assertEqual(bus['drawer'], [x, h+1, z])
        drawer, = (m for m in bank['installed'] if m['position'] == bus['drawer'])
        self.assertTrue(drawer['item_locked'])
        self.assertEqual(bus['filter'], [drawer['reserved_for']])

    def test_removed_covers(self):
        p = json.loads((DIR / 'ore-return.json').read_text())
        covers = {tuple(q[:3]): q[3] for q in p['removed_covers']}
        self.assertEqual(list(covers), list(map(tuple, p['route'])))
        counts = Counter(k for row in covers.values() for k in row.values())
        self.assertEqual(dict(counts), p['removed_textures'])
        self.assertEqual(counts, {'chisel:tyrian@13': 49, 'chisel:tyrian@15': 5})
        self.assertEqual(set(covers[34, 1, -7]), {'west', 'east', 'up', 'north'})
        self.assertEqual(covers[34, -1, 4]['down'], 'chisel:tyrian@15')
        self.assertEqual(len(p['service_light']), 18)
        self.assertGreaterEqual(min(q[-1] for q in p['service_light']), 8)

    def test_stair(self):
        p = json.loads((DIR / 'lantern-stair.json').read_text())
        placed = {(x, h, s): c for x, h, s, c, _ in p['blocks']}
        self.assertEqual(len(placed), len(p['blocks']))
        self.assertEqual(Counter(placed.values()), dict(N=10, E=14, L=4))
        for x in (43, 44):
            for s in range(4, 9):
                self.assertEqual(placed[x, 4-s, s], 'N')
                for j in range(1, 4):
                    self.assertIn([x, 4-s+j, s], p['keep_clear'])
        self.assertFalse(set(placed) & set(map(tuple, p['keep_clear'])))
        self.assertEqual(len(p['walk']), 10)
        self.assertGreaterEqual(min(q[-1] for q in p['walk']), 8)
        self.assertEqual([placed[45, h, 4] for h in (1, 2, 3)], list('LEL'))

    def test_lantern_frame(self):
        p = json.loads((DIR / 'lantern-inlay.json').read_text())
        stair = json.loads((DIR / 'lantern-stair.json').read_text())
        frame = {tuple(q[:3]): q[3] for q in p['blocks']}
        steps = {tuple(q[:3]): q[3] for q in stair['blocks']}
        self.assertEqual(len(frame), 8)
        self.assertEqual(Counter(frame.values()), dict(S=4, E=3, L=1))
        self.assertFalse(set(frame) & (set(steps) | set(map(tuple, stair['keep_clear']))))
        self.assertEqual(set(map(tuple, p['keep_clear'])), {(x,h,4) for h in (1,2,3) for x in (43,44)})
        self.assertEqual(steps[tuple(p['existing_panel'][:3])], 'L')
        for panel in p['inlays']:
            self.assertEqual((frame | steps)[tuple(panel['at'])], panel['base'])

    def test_lantern_faces(self):
        p = json.loads((DIR / 'lantern-inlay.json').read_text())
        faces = {f['at'][0]: f for f in p['inlays']}
        self.assertEqual(list(faces), [45,44,43,42])
        for x, f in faces.items():
            self.assertEqual((f['face'], f['depth']), ('north', 0))
            self.assertEqual(len(f['rows']), 16)
            self.assertTrue(all(len(r)==16 for r in f['rows']))
            self.assertEqual(Counter(''.join(f['rows'])), {f['base']:208, f['inlay']:48})
            self.assertEqual(f['rows'], [r[::-1] for r in faces[87-x]['rows']])
        for a, b in p['exchange_pairs']:
            self.assertEqual((faces[a]['base'], faces[b]['base']), ('E','L'))
            self.assertEqual((faces[a]['inlay'], faces[b]['inlay']), ('L','E'))

    def test_manual_separator(self):
        bank = json.loads((DIR / 'equipment.json').read_text())
        overlay = json.loads((DIR / 'separator.json').read_text())
        cable, unit = overlay['changes']
        self.assertEqual(cable['position'], [39, 0, -6])
        self.assertEqual(cable['connect'], ['west', 'up'])
        self.assertEqual(unit['position'], [39, 1, -6])
        machine, = (m for m in bank['installed'] if m['position'] == unit['position'])
        self.assertEqual(machine['power'], cable['position'])
        self.assertEqual(machine['item'], 'thermalexpansion:machine@10')
        self.assertEqual(machine['sides'][4], 0)
        self.assertFalse(machine['autoInput'] or machine['autoOutput'])
        self.assertEqual([r['magmaCream'] for r in machine['trials']], [1, 11])
        for run in machine['trials']:
            n = run['magmaCream']
            self.assertEqual(run['outputs'], {'minecraft:slime_ball@0': n, 'minecraft:blaze_powder@0': n})
