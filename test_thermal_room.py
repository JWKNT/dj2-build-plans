import json
import unittest
from collections import Counter
from pathlib import Path


class ThermalRoom(unittest.TestCase):
    root = Path(__file__).parent / 'hub-service-walk'
    plan = json.loads((root / 'thermal/layout.json').read_text())

    def test_deck_and_guard(self):
        floor, rail = (self.plan[name] for name in ('floor', 'rail'))
        footprint = {(x, z) for x in range(8, 19) for z in range(6, 19)}
        self.assertEqual(len(floor), len(footprint))
        self.assertEqual({(x, z) for x, h, z, _ in floor if h == -7}, footprint)
        edge = {(x, -6, z) for x, z in footprint if x in (8, 18) or z in (6, 18)}
        guard = {tuple(row[:3]) for row in rail}
        steps = set(map(tuple, self.plan['stairsWest']))
        self.assertEqual(guard | steps, edge)
        self.assertFalse(guard & steps)
        self.assertEqual(len(rail), 41)
        self.assertEqual(self.plan['footing'], [7, -7, 16, 'E'])
        pieces = floor + rail + [self.plan['footing']]
        self.assertEqual(Counter(r[3] for r in pieces), dict(E=83, S=49, B=36, L=17))
        self.assertEqual(self.plan['structure']['placed'], len(pieces) + len(steps))

    def test_entrance(self):
        walk = json.loads((self.root / 'twin-lights/plan.json').read_text())
        original = {tuple(r[:3]): r[3] for r in walk['blocks']}
        self.assertEqual(self.plan['stairs']['facing'], 'west')
        self.assertEqual(self.plan['stairsWest'], [[8, -6, z] for z in range(11, 14)])
        self.assertEqual(self.plan['removeLast'], [[7, -5, z] for z in range(11, 14)])
        for z in range(11, 14):
            self.assertEqual(original[7, -5, z], 'R')
            self.assertEqual(original[7, -6, z], 'R')
        self.assertEqual(self.plan['inspection']['relayAbove'], [7, -3, 12])
        self.assertGreaterEqual(self.plan['inspection']['blockLightRange'][0], 8)

    def test_reserved_routes(self):
        stations = {tuple(s['at']) for s in self.plan['stations']}
        self.assertEqual(stations, {(x, -6, z) for x in range(9, 17) for z in (8, 16)})
        services = set()
        for lane in self.plan['services']:
            x, h, z = lane['fromXYZ']
            self.assertEqual(lane['toXYZ'], [16, h, z])
            self.assertLess(h, -7)
            services.update((i, h, z) for i in range(x, 17))
        self.assertEqual(len(services), 40)
        self.assertIn((12, -9, 6), services)
        self.assertNotIn((12, -8, 6), services)

    def test_south_machines(self):
        row = {s['at'][0]: s for s in self.plan['stations'] if s['at'][2] == 16}
        for x, suffix in [(10, 'alloy_smelter'), (14, 'sag_mill')]:
            self.assertTrue(row[x]['installed'])
            self.assertEqual(row[x]['front'], 'north')
            self.assertEqual(row[x]['block'], f'enderio:block_{suffix}@0')
            self.assertEqual(row[x]['capacitor'], 'enderio:item_basic_capacitor@2')
            self.assertTrue(row[x]['previousTrial']['role'].startswith('Simple '))
            trial = row[x]['doubleLayerTrial']
            self.assertEqual(trial['capacitor'], 'enderio:item_basic_capacitor@1')
            unit = 'energyRF' if x == 10 else 'energyFE'
            self.assertGreater(row[x][unit], trial[unit])
            start, end = row[x]['reportedSecondsRange']
            self.assertGreater(start, 0)
            self.assertLessEqual(start, end)
        self.assertLess(row[10]['doubleLayerTrial']['reportedSeconds'], row[10]['basicTrial']['reportedSeconds'])
        wear = row[14]['doubleLayerTrial']['trialBall']
        self.assertEqual(wear['startingPermille'], row[14]['basicTrial']['trialBall']['remainingPermille'])
        self.assertLess(wear['remainingPermille'], wear['startingPermille'])
        self.assertEqual(row[13]['upgrades'], dict(speed=8, energy=8))
        trial = row[13]['alloyTrial']
        self.assertEqual(trial['iron'], trial['enrichedAlloy'])
        self.assertEqual(trial['iron'], 8 * trial['compressedRedstone'])
        self.assertEqual((trial['ticks'], trial['sixTicks'], trial['intermediateTicks'], trial['oldTicks']),
                         (20, 35, 63, 112))
        self.assertLess(trial['sixSeconds'], trial['intermediateSeconds'])
        self.assertGreaterEqual(trial['seconds'], trial['ticks'] * trial['iron'] / 20)
        self.assertLess(trial['seconds'], trial['intermediateSeconds'])
        self.assertLess(trial['intermediateSeconds'], min(trial['oldSeconds']))
        self.assertLess(trial['seconds'], min(trial['oldSeconds']))
        self.assertEqual(row[13]['infusion'], 'Diamond')

    def test_parallel_alloy(self):
        row = {s['at'][0]: s for s in self.plan['stations'] if s['at'][2] == 16}
        self.assertEqual(row[9]['block'], row[10]['block'])
        self.assertEqual(row[9]['testedOutput'], row[10]['doubleLayerTrial']['testedOutput'])
        self.assertEqual(row[9]['capacitor'], row[10]['capacitor'])
        self.assertEqual(row[9]['energyRF'], row[10]['energyRF'])
        earlier = row[9]['doubleLayerTrial']
        self.assertEqual(earlier['capacitor'], 'enderio:item_basic_capacitor@1')
        self.assertEqual(earlier['testedInput'], row[9]['testedInput'])
        self.assertLess(row[9]['reportedSeconds'], earlier['reportedSeconds'])
        vibrant = row[10]['vibrantTrial']
        self.assertEqual(vibrant['energeticAlloy'], vibrant['enderPearls'])
        self.assertEqual(vibrant['vibrantAlloy'], vibrant['enderPearls'])
        self.assertGreater(vibrant['seconds'], 0)
        self.assertEqual(row[9]['basicTrial']['capacitor'], 'enderio:item_basic_capacitor@0')
        self.assertGreater(row[9]['energyRF'], row[9]['basicTrial']['energyRF'])
        self.assertLess(row[9]['reportedSeconds'], row[9]['basicTrial']['reportedSeconds'])
        self.assertEqual(row[15]['block'], 'thermalexpansion:machine@1')
        self.assertEqual(row[16]['front'], 'west')
        self.assertEqual(row[16]['chest']['at'], [16, -5, 16])
        power = self.plan['southPower']
        stops = [power[k] for k in ('connector', 'ceilingRelay', 'junction', 'entrance')]
        self.assertEqual(len(power['spans']), 3)
        for span, start, end in zip(power['spans'], stops, stops[1:]):
            self.assertEqual((span['start'], span['end']), (start, end))
            for pos, pt in ((start, span['path'][0]), (end, span['path'][-1])):
                self.assertTrue(all(i <= j < i + 1 for i, j in zip(pos, pt)))
        cable = set(map(tuple, power['trunk']['at']))
        conduit = set(map(tuple, power['conduits']['at']))
        self.assertTrue(cable.isdisjoint(conduit))
        self.assertEqual(power['conduits']['item'], 'enderio:item_power_conduit@0')
        reached = {tuple(power['connector'])}
        remaining = cable | conduit
        while remaining:
            found = {q for q in remaining if any(sum(abs(a-b) for a,b in zip(q,p)) == 1 for p in reached)}
            self.assertTrue(found, remaining)
            reached |= found
            remaining -= found
        self.assertFalse({(x,-5,16) for x in range(9,16)} & reached)
        self.assertEqual(power['replaceFloor'], [[15,-7,16]])
        self.assertEqual(len(power['machineInputs']), 9)
        for m in power['machineInputs']:
            x,y,z = m['at']
            extend = (x,y-1,z) if m['face']=='down' else (x,y,z+1)
            self.assertIn(extend, reached)

    def test_north_row(self):
        from xml.etree import ElementTree
        image = ElementTree.parse(self.root / 'thermal/room.svg')
        symbols = {int(t.attrib['x']): (t.text, t.attrib['fill'])
                   for t in image.iter('{http://www.w3.org/2000/svg}text')
                   if t.attrib.get('y') == '300'}
        ids = [None, 1, 6, 7, 7, 8, 3, None]
        for i, label in enumerate(['IN', 'P', 'C', '1', '2', 'T', 'IS', 'OUT']):
            station = self.plan['stations'][i]
            self.assertEqual(station['at'], [9 + i, -6, 8])
            self.assertEqual(station['front'], 'south')
            if ids[i]:
                self.assertEqual(station['block'], f'thermalexpansion:machine@{ids[i]}')
            color = '#6de4dd' if station['installed'] else '#ffbd5a'
            self.assertEqual(symbols[130 + i * 44], (label, color))

    def test_coal_and_dark_metal(self):
        pulverizer, crucible, first, second, smelter, transposer = self.plan['recipes']
        self.assertEqual(crucible['inputs'], [pulverizer['result']])
        self.assertEqual(pulverizer['inputs'], ['minecraft:coal@0'])
        self.assertIn(first['secondary']['item'], smelter['inputs'])
        self.assertEqual(first['secondary']['chance'], .75)
        self.assertEqual(transposer['inputs'], [smelter['result'], 'refined_fuel 100 mB'])
        self.assertEqual(transposer['result'], 'contenttweaker:energized_dark_ingot')
        for src, n, dst, m in [(crucible, 6, first, 3), (first, 3, second, 2), (second, 2, transposer, 2)]:
            out, amount, unit = src['result'].split()
            feed, need, measure = dst['inputs'][-1].split()
            self.assertEqual((out, n * int(amount), unit), (feed, m * int(need), measure))

    def test_configured_machine_ports(self):
        expected = {10: (1, 3, 2), 11: (1, 0, 2), 12: (1, 3, 2), 13: (1, 3, 2),
                    14: (1, 2, 1), 15: (2, 1, 2)}
        for x, (west, north, east) in expected.items():
            row = self.plan['stations'][x - 9]
            self.assertTrue(row['installed'])
            self.assertTrue(row['autoOutput'])
            self.assertEqual(row['autoInput'], x == 10)
            self.assertEqual(row['sides'], dict(down=0, up=0, north=north, south=0, west=west, east=east))

    def test_power(self):
        power = self.plan['power']
        bars = power['cables']
        self.assertEqual([r['at'] for r in bars], self.plan['returnLine']['path'][1:])
        self.assertEqual([r['machineRF'] for r in bars], [20000, 40000] + [20000] * 4 + [None, 20000])
        self.assertEqual(power['connector'], [12, -5, 7])
        for i, bar in enumerate(bars):
            self.assertEqual(bar['block'], 'enderio:block_conduit_bundle@0')
            self.assertEqual(bar['conduit'], 'enderio:item_power_conduit@0')
            self.assertEqual('south' in bar['ports'], i != 6)
            self.assertEqual('up' in bar['ports'], i == 2)
            if i:
                self.assertEqual(sum(abs(a-b) for a, b in zip(bars[i-1]['at'], bar['at'])), 1)
        self.assertEqual(power['existingRelay'], self.plan['inspection']['relayAbove'])
        points = [power[k] for k in ('connector', 'ceilingRelay', 'existingRelay')]
        self.assertEqual(len(power['spans']), 2)
        for wire, a, b in zip(power['spans'], points, points[1:]):
            self.assertEqual((wire['start'], wire['end']), (a, b))
            self.assertGreater(len(wire['path']), 2)
            for point, block in [(wire['path'][0], a), (wire['path'][-1], b)]:
                self.assertTrue(all(i <= j < i + 1 for i, j in zip(block, point)))
            for x, y, z in wire['path']:
                if x < 9 and z >= 11:
                    self.assertGreaterEqual(y, -3)

    def test_shared_item_conduits(self):
        line = self.plan['returnLine']
        self.assertEqual(line['path'], [[x, -6, 7] for x in range(9, 17)] + [[16, -5, 7]])
        self.assertEqual(line['conduit'], 'enderio:item_item_conduit@0')
        self.assertEqual(line['chestFilter']['at'], line['path'][0])
        self.assertEqual(line['chestFilter']['allow'], [self.plan['recipes'][4]['inputs'][1]])
        self.assertEqual(line['smelterFilter']['allow'], line['chestFilter']['allow'] + line['output']['slots'][1:])
        self.assertEqual(line['ingotReserve']['filter']['allow'], line['ingotReserve']['slots'])
        self.assertEqual(line['disabled'], [dict(at=[11,-6,7], face='south')])
        routes = {r['color']: r for r in line['networks']}
        self.assertEqual(set(routes), {'green','yellow','blue'})
        for color, sources, targets in [
            ('green', [0,3], [(6,'south',1),(7,'south',0)]),
            ('yellow',[1,4], [(0,'up',0)]),
            ('blue', [5], [(5,'up',1),(8,'south',0)])]:
            r = routes[color]
            self.assertEqual(r['extract'], [dict(at=line['path'][n],face='south',redstone='IGNORE') for n in sources])
            self.assertEqual(r['insert'], [dict(at=line['path'][n],face=f,priority=p) for n,f,p in targets])
        run = line['commissioning']
        self.assertEqual(run['bitumen'], run['endIngots']-run['startIngots']+run['dustProduced'])
        self.assertEqual(run['coal'], 3*run['bitumen'])
        self.assertFalse(run['manualFeed'])
        self.assertEqual(line['byproducts']['at'], [9, -5, 7])
        self.assertEqual(line['byproducts']['slots'], [self.plan['recipes'][3]['secondary']['item'], None])
        self.assertTrue(line['byproducts']['locked'] and line['output']['locked'])
        self.assertEqual(line['output']['at'], self.plan['stations'][7]['at'])
        self.assertEqual(line['output']['slots'], ['contenttweaker:energized_dark_dust@0', 'thermalfoundation:material@833'])

    def test_sulfur_overflow(self):
        line = self.plan['returnLine']
        drawer = line['byproducts']
        self.assertEqual(drawer['slots'], ['thermalfoundation:material@771', None])
        self.assertTrue(drawer['locked'])
        self.assertEqual(drawer['upgrade'], 'storagedrawers:upgrade_void@0')
        self.assertEqual(drawer['sulfurReserve'], 16 * 64)
        yellow, = [n for n in line['networks'] if n['color']=='yellow']
        x, y, z = drawer['at']
        self.assertEqual(yellow['insert'], [dict(at=[x,y-1,z], face='up', priority=0)])

    def test_ingot_reserve(self):
        line = self.plan['returnLine']
        reserve = line['ingotReserve']
        valve = reserve['filter']
        self.assertIn(valve['at'], line['path'])
        x, h, z = valve['at']
        self.assertEqual(reserve['at'], [x, h + 1, z])
        self.assertTrue(reserve['locked'])
        self.assertEqual(reserve['front'], 'north')
        self.assertEqual(valve['face'], 'up')
        self.assertEqual(valve['maxPerItem'], 8)
        mill = self.plan['finishingMill']
        self.assertEqual(reserve['slots'], [mill['recipe']['inputs'][0] + '@0'])
        trial = reserve['trial']
        self.assertEqual(trial['end'], valve['maxPerItem'])
        self.assertEqual(trial['end'] - trial['start'] + trial['toMill'], trial['bitumen'])
        self.assertEqual(trial['coal'], trial['bitumen'] * 3)
        self.assertEqual(trial['toMill'], 1)
        self.assertEqual(trial['restored'], mill['redstone'])
        auto = reserve['automaticTest']
        self.assertFalse(auto['manualFeed'])
        self.assertEqual(auto['dustReadings'][-1], auto['dustBeforeWithdrawal'])
        self.assertEqual(auto['endIngots'], valve['maxPerItem'])
        self.assertEqual(auto['bitumenBefore'] - auto['bitumenAfter'],
                         auto['dustTaken'] + auto['endIngots'] - auto['startIngots'])

    def test_aisle_signs(self):
        row = self.plan['signboard']
        backing = row['backing']
        signs = row['signs']
        roof = json.loads((self.root / 'thermal/canopy.json').read_text())
        supports = {tuple(r[:3]) for r in roof['blocks']}
        self.assertEqual([b['at'] for b in backing], [[x, -2, 8] for x in range(11, 16)])
        for panel in backing:
            x, h, z = panel['at']
            self.assertIn((x, h + 1, z), supports)
            self.assertEqual(panel['block'], self.plan['colors']['B' if x % 2 else 'S'])
        self.assertEqual([s['at'] for s in signs], [[x, -2, 9] for x in (11, 13, 15)])
        for sign in signs:
            self.assertEqual(sign['face'], 'south')
            self.assertEqual(len(sign['lines']), 4)
            self.assertTrue(all(len(line) <= 15 for line in sign['lines']))
        self.assertEqual(signs[0]['lines'][::2], ['AUTO FEED', 'Coal + Bitumen'])
        self.assertEqual(signs[1]['lines'][-2:], ['Restocks below', '64 dust'])
        self.assertEqual(signs[2]['lines'][0], 'ME PICKUP')
        self.assertEqual(signs[2]['lines'][-2:], ['Energized', 'Dark Dust'])


    def test_finishing_mill(self):
        mill = self.plan['finishingMill']
        rear = self.plan['returnLine']
        self.assertEqual(mill['sides'], dict(down=2, up=0, north=1, south=0, west=0, east=0))
        self.assertEqual(mill['recipe']['inputs'], [self.plan['recipes'][-1]['result']])
        self.assertEqual(mill['recipe']['result'] + '@0', rear['output']['slots'][0])
        x, h, z = mill['at']
        self.assertEqual([x, h-1, z], rear['output']['at'])
        self.assertEqual([x, h, z-1], rear['path'][-1])
        self.assertEqual([x, h-1, z-1], rear['path'][-2])
        self.assertEqual([x, h, z-1], self.plan['power']['cables'][-1]['at'])
        self.assertEqual(mill['powerFrom'], rear['path'][-1])
        self.assertEqual(rear['smelterFilter']['at'], rear['path'][-3])
        self.assertEqual(rear['smelterFilter']['maxPerItem'], 16)
        self.assertTrue(mill['autoOutput'])
        self.assertEqual(mill['machineRF'], 20000)

    def test_powder_bundle(self):
        d = json.loads((self.root / 'thermal/powder.json').read_text())
        path = [q[:3] for q in d['installed'] if q[3] == 'xp']
        self.assertEqual(path, [[x,-11,17] for x in range(10,17)])
        self.assertEqual(d['materials']['xp'], 'enderio:block_conduit_bundle@0')
        water = d['snow']['conduit']
        self.assertEqual(water['at'], [10, -9, 17])
        self.assertEqual(water['item'], 'enderio:item_liquid_conduit@0')
        self.assertEqual(water['up'], 'extract water, ignore redstone')
        self.assertEqual(water['north'], 'insert only')
        self.assertEqual(d['materials']['water'], d['materials']['xp'])
        self.assertIn([*water['at'], 'water'], d['installed'])
        self.assertNotIn([10, -10, 17], [q[:3] for q in d['installed']])
        self.assertNotIn('servo', d['snow'])
        supply = d['xpSupply']
        self.assertEqual(supply['extract'],dict(at=path[-1],face='east',mode='INPUT',signal='IGNORE'))
        self.assertEqual(supply['energyConduit'], 'enderio:item_power_conduit@0')
        self.assertEqual(supply['fluidConduit'], 'enderio:item_liquid_conduit@0')
        self.assertEqual(supply['outputs'],[dict(at=q,face='north',mode='OUTPUT') for q in path[::2]])
        self.assertEqual(supply['powerFeeds'],[dict(at=path[i],face='up') for i in (1,5)])
        for port in supply['powerFeeds']:
            x,y,z = port['at']
            self.assertIn([x,y+1,z,'power'],d['installed'])

    def test_basalz_order(self):
        d = json.loads((self.root / 'thermal/powder.json').read_text())
        b = d['basalzOrder']
        x, y, z = b['interface']['at']
        self.assertEqual(b['transposer']['at'], [x+1, y, z])
        self.assertEqual(b['closedNeighborFace'], {'at': [x-1, y, z], 'face': 'east'})
        self.assertIn(b['transposer']['at'] + ['transposer'], d['installed'])
        line = [b['interface']['at'], *b['conduits']['at'], b['conduits']['joins']]
        for a, c in zip(line, line[1:]):
            self.assertEqual(sum(abs(i-j) for i, j in zip(a, c)), 1)
        book = json.loads((self.root.parent / 'aster-drive-bank/recursive-orders.json').read_text())
        powder, = b['pattern']['outputs']
        self.assertEqual(book['recipes'][powder], {'yieldPerOperation': 1, 'ingredients': b['pattern']['inputs']})
        self.assertIn(powder, book['fallbackRecipes'])
        self.assertGreater(b['interface']['priority'], 0)

    def test_bottle_order(self):
        d = json.loads((self.root / 'thermal/powder.json').read_text())
        b, z = d['bottleOrder'], d['basalzOrder']
        self.assertEqual(b['interface'], z['interface']['at'])
        self.assertEqual(b['transposer'], z['transposer']['at'])
        book = json.loads((self.root.parent / 'aster-drive-bank/recursive-orders.json').read_text())
        bottle, = b['pattern']['outputs']
        self.assertEqual(book['recipes'][bottle], {'yieldPerOperation': 1, 'ingredients': b['pattern']['inputs']})

    def test_shared_melted_xp(self):
        d = json.loads((self.root / 'thermal/powder.json').read_text())
        x = d['sharedXP']
        self.assertEqual(x['crucible'], d['blazeXP']['crucible'])
        e, u, s = x['crucible']
        self.assertEqual(x['extract'], {'at': [e, u-1, s], 'face': 'up'})
        line = [*x['path'], x['joins']]
        self.assertEqual(line[0], x['extract']['at'])
        for a, b in zip(line, line[1:]):
            self.assertEqual(sum(abs(i-j) for i, j in zip(a, b)), 1)
        # The crucible replaces the farm at the same pipe end, so the two fluids never meet.
        old = d['xpSupply']['extract']
        self.assertEqual(x['disabledExtract'], {'at': old['at'], 'face': old['face']})
        self.assertEqual(x['joins'], old['at'])
        self.assertEqual(-(-190 * d['basalzOrder']['fluidMBPerPowder'] // x['mBPerItem']), 238)

    def test_local_blaze_xp(self):
        d = json.loads((self.root / 'thermal/powder.json').read_text())
        x = d['blazeXP']
        self.assertTrue(x['locked'])
        self.assertFalse(x['void'])
        self.assertEqual(x['extract']['signal'], 'IGNORE')
        self.assertEqual(x['extract']['channel'], x['insert']['channel'])
        self.assertNotEqual(x['insert']['channel'], d['sulfurFeed']['channel'])
        self.assertEqual(x['insert']['at'], d['sulfurFeed']['insert']['at'])
        self.assertEqual(x['extract']['at'], x['insert']['at'])
        east, y, south = x['insert']['at']
        self.assertEqual(x['source'], [east+1, y, south])
        self.assertEqual(x['crucible'], [east, y-1, south])
        self.assertEqual(x['destination'], [east-1, y-1, south])
        self.assertIn(x['destination'] + ['transposer'], d['installed'])

    def test_blaze_supply(self):
        d = json.loads((self.root / 'thermal/powder.json').read_text())
        s = d['sulfurFeed']
        points = s['sharedPathCorners']
        self.assertEqual(points[0], s['extract']['at'])
        self.assertEqual(points[-1], s['insert']['at'])
        self.assertEqual(s['channel'], 'orange')
        for p, port in [(s['source'], s['extract']), (s['destination'], s['insert'])]:
            self.assertEqual(port['face'], 'west')
            self.assertEqual(port['at'], [p[0]+1, *p[1:]])
        self.assertIn(s['destination']+['input'], d['installed'])
        self.assertEqual(d['drawers']['overrides']['16']['inputCapacity'], 64)
        self.assertEqual(d['drawers']['overrides']['16']['outputCapacity'], 256)
        n = 1
        for a, b in zip(points, points[1:]):
            strides = [abs(x-y) for x,y in zip(a,b) if x != y]
            self.assertEqual(len(strides), 1)
            n += strides[0]
        self.assertEqual(n, s['positions'])
        self.assertEqual(n, 22)
