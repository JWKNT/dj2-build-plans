from pathlib import Path
import json
import unittest
from xml.etree import ElementTree as ET


class Capacity(unittest.TestCase):
    def test_expansion(self):
        root = Path(__file__).parent / 'aster-drive-bank'
        net = json.loads((root / 'network.json').read_text())
        lower, upper = net['drives']
        self.assertEqual(lower['at'], net['drive'])
        self.assertEqual(lower['slots'],net['cells']['slots'])
        self.assertEqual(lower['slots'], list(range(10)))
        self.assertEqual(upper['slots'], list(range(10)))
        small = "appliedenergistics2:storage_cell_1k@0"
        large = "appliedenergistics2:storage_cell_4k@0"
        self.assertEqual(upper['cells'], [small]*10)
        self.assertEqual(lower['cells'], [small]*7 + [large, large, small])
        self.assertEqual(net['cells']['itemBySlot'], lower['cells'])
        self.assertEqual(net['lit_slots'], {'Expansion': 10, 'Original': 10})
        s = net['storageCheck']
        self.assertEqual(s['emptyBays'], 0)
        self.assertEqual(s['before'], dict(cells=17, typesUsed=1015, typesTotal=1071,
                                           bytesUsed=15123, bytesTotal=17408))
        capacities = {small: 1024, large: 4096}
        items = lower['cells'] + upper['cells']
        self.assertEqual(s['after']['cells'], len(items))
        self.assertEqual(s['after']['bytesTotal'], sum(capacities[i] for i in items))
        self.assertEqual(s['after']['typesTotal'], 63*len(items))
        self.assertEqual(s['after']['typesTotal'] - s['before']['typesTotal'], 189)
        self.assertEqual(s['after']['bytesTotal'] - s['before']['bytesTotal'], 9216)
        for key in ('bytes', 'types'):
            self.assertLess(s['after'][key+'Used'], s['after'][key+'Total'])
            self.assertGreater(s['after'][key+'Used'], 0)
        chart = ET.parse(root / 'capacity.svg')
        labels = [v.text for v in chart.findall('.//{*}text')]
        for phase in ('before', 'after'):
            m = s[phase]
            for unit in ('bytes', 'types'):
                self.assertIn(f"{m[unit+'Used']:,} / {m[unit+'Total']:,}", labels)
        for item in ('progress.json', 'plan.json'):
            self.assertEqual(json.loads((root / item).read_text())['revision'], net['revision'])

    def test_reserved_pair(self):
        net = json.loads((Path(__file__).parent / 'aster-drive-bank/network.json').read_text())
        pair = net['futurePair']
        self.assertEqual(pair['status'], 'reserved')
        self.assertEqual(pair['front'], net['direction'])
        self.assertEqual(pair['tap'], net['path'][-2])
        x, y, z = pair['tap']
        self.assertEqual(pair['positions'], [[x-1, y, z], [x-1, y+1, z]])
        for q in pair['positions']:
            self.assertIn(q, net['blank_panels'])
            self.assertNotIn(q, [d['at'] for d in net['drives']])
        route = [net['controller'], *net['path'], net['drive']]
        for a, b in zip(route, route[1:]):
            self.assertEqual(sum(abs(i-j) for i, j in zip(a, b)), 1)
        self.assertEqual(pair['channelsByPath'], [3]*15+[2]*4)
        self.assertEqual(pair['secondaryPorts'], [[net['path'][14], 'west', 1]])
        self.assertEqual(pair['branchLimit']-max(pair['channelsByPath'])-len(pair['additionalLoads']), pair['onCurrentBranch'])
        self.assertEqual(pair['onCurrentBranch'], 1)
        self.assertIn('secondDrive', pair)

    def test_first_crafting_bay(self):
        root = Path(__file__).parent / 'aster-drive-bank'
        net = json.loads((root / 'network.json').read_text())
        bay = json.loads((root / net['autocrafting']).read_text())
        self.assertEqual(bay['branchLoadsBefore'], net['futurePair']['channelsByPath'])
        self.assertEqual(bay['requestedChannels'], 4)
        self.assertEqual(bay['terminal']['at'], [6,2,-5])
        self.assertEqual(bay['terminal']['channels'], 1)
        self.assertEqual(bay['patterns'][0]['result'], 'appliedenergistics2:interface@0')
        self.assertEqual((bay['cpuBytes'], bay['cards']), (1024, 2))
        self.assertEqual({row[4]:row[:4] for row in bay['blocks']}, {
            'interface':[7,1,-6,'I'], 'storage':[7,1,-5,'C'], 'assembler':[7,2,-6,'A'],
            'north interface':[7,2,-7,'I'], 'north assembler':[7,1,-7,'A']})
        self.assertEqual(bay['north']['secondAssemblerAt'], [7,1,-7])
        self.assertEqual(bay['north']['upgrades'], [dict(socket=i,item='appliedenergistics2:material@58') for i in (1,2,3)])
        self.assertEqual([r['slot'] for r in bay['north']['patterns']], list(range(29)))
        formulaic, assembler = bay['north']['patterns'][8:10]
        self.assertEqual(formulaic['grid'].count('projectred-core:resource_item@103'), 4)
        self.assertEqual(formulaic['grid'].count('minecraft:crafting_table@0'), 2)
        self.assertEqual(assembler['grid'][4], formulaic['result'])
        self.assertEqual(assembler['result'], 'appliedenergistics2:molecular_assembler@0')
        for tier, row in enumerate(bay['north']['patterns'][10:12], 1):
            metal = 'enderio:item_alloy_ingot@' + str(tier)
            self.assertEqual(row['grid'][4], 'enderio:item_material@' + str(10+tier))
            self.assertEqual(row['grid'][1::2], [metal]*4)
            self.assertEqual(row['result'], 'enderio:item_material@' + str(11+tier))
        for x,y,z,k,name in bay['blocks']:
            if name in ('interface','storage'):
                self.assertIn([x-1,y,z],net['path'])
        for index, alloy, center, item in [(12, 5, 2, 14), (13, 2, 4, 15)]:
            crystal = bay['north']['patterns'][index]
            ring = [f'enderio:item_alloy_ingot@{alloy}'] * 4
            self.assertEqual(crystal['grid'], ring + [f'actuallyadditions:item_crystal@{center}'] + ring)
            self.assertEqual(crystal['result'], f'enderio:item_material@{item}')
            self.assertEqual(crystal['count'], 4)
            self.assertFalse(crystal['substitute'])
        slab, rough, steel, case = bay['north']['patterns'][14:18]
        self.assertEqual(slab["count"], 6)
        self.assertEqual(slab["grid"], ["minecraft:stone@0"] * 3 + [None] * 6)
        self.assertEqual([i for i, v in enumerate(rough["grid"]) if v == slab["result"]], [0, 3])
        self.assertEqual(steel["grid"], ["thermalfoundation:material@160"] * 9)
        self.assertEqual(case["grid"][4], steel["result"])
        self.assertEqual(case["grid"][1::2], ["enderio:item_material@68"] * 4)
        self.assertEqual([case["grid"][i] for i in (0,2,6,8)], ["chisel:stonebrick2@9"] * 4)
        tiers = bay['north']['patterns'][18:20]
        for level, row in enumerate(tiers):
            self.assertEqual(row["result"], f"enderio:item_basic_capacitor@{level}")
            high = ["contenttweaker:energized_dark_ingot@0", "enderio:item_alloy_ingot@1", "enderio:item_alloy_ingot@2"][level]
            edge = ["enderio:item_material@20", "thermalfoundation:material@769", "mekanism:ingot@3"][level]
            low = tiers[level-1]["result"] if level else "immersiveengineering:material@2"
            self.assertEqual(row["grid"], [None,high,None,edge,high,edge,low,None,low])
        mirror, panel = bay['north']['patterns'][20:22]
        self.assertEqual(mirror["grid"], ["minecraft:glass@0"] * 3 + [None, "thermalfoundation:material@1028"] + [None] * 4)
        self.assertEqual(mirror["count"], 3)
        self.assertEqual(panel["grid"][:3], [mirror["result"]] * 3)
        self.assertEqual(panel["count"], 2)
        self.assertEqual(panel["grid"][7], "enderio:item_alloy_ingot@0")
        second, photovoltaic = bay['north']['patterns'][22:24]
        self.assertEqual(second['grid'], [panel['result']] * 4 + ['minecraft:piston@0'] + [panel['result']] * 4)
        self.assertEqual(second['count'], 4)
        self.assertEqual(photovoltaic['count'], 3)
        self.assertEqual(photovoltaic['grid'], ['minecraft:stained_glass@3'] * 3 + ['enderio:item_alloy_ingot@4'] * 3 + [mirror['result']] * 3)
        north = bay['north']
        self.assertEqual(north['at'], [7,2,-7])
        self.assertEqual(north['sharesAssemblerAt'], [7,2,-6])
        self.assertEqual(north['enabled'], 36)
        self.assertNotIn([7,2,-5], [r[:3] for r in bay['blocks']])
        first = north['patterns'][0]
        self.assertEqual((first['slot'], first['count'], first['result']), (0,6,'appliedenergistics2:part@16'))
        pure = 'appliedenergistics2:material@12'
        self.assertEqual(first['grid'], [pure]*3 + ['appliedenergistics2:part@140']*3 + [pure]*3)
        self.assertEqual(max(bay['branchLoadsBefore'])+bay['requestedChannels'], 7)

    def test_interface_order_with_empty_subassemblies(self):
        from collections import Counter
        root = Path(__file__).parent / 'aster-drive-bank'
        bay = json.loads((root / 'autocrafting.json').read_text())
        stock = self.verify_order(bay, 'patternOrder')
        pair = self.verify_order(bay, 'patternBatch')
        self.assertEqual(pair, {k: 2 * n for k, n in stock.items()})
        self.assertEqual(stock, {
            'minecraft:glass@0': 4,
            'minecraft:glowstone_dust@0': 4,
            'appliedenergistics2:material@3': 5,
            'enderio:item_alloy_ingot@0': 6,
            'contenttweaker:methodology_processor@0': 1,
        })
        stock = self.verify_order(bay, 'order')
        self.assertEqual(stock['appliedenergistics2:material@3'], 8)
        self.assertEqual(stock['enderio:item_material@48'], 4)
        self.assertEqual(stock['enderio:item_material@50'], 2)
        self.assertEqual(stock['contenttweaker:methodology_processor@0'], 2)
        self.assertEqual(len(stock), 13)

    def verify_order(self, bay, which):
        from collections import Counter
        order = bay[which]
        patterns = {p['result']: p for p in bay['patterns']}
        self.assertEqual([p['slot'] for p in patterns.values()], list(range(36)))
        coal = patterns['minecraft:coal_block@0']
        furnace = patterns['minecraft:furnace@0']
        self.assertEqual([coal['count'], furnace['count']], [1, 1])
        self.assertEqual(coal['grid'], ['minecraft:coal@0'] * 9)
        cobble = 'extrautils2:compressedcobblestone@0'
        rod = 'immersiveengineering:material@1'
        slab = 'minecraft:stone_slab@3'
        self.assertEqual(furnace['grid'], [
            cobble, slab, cobble,
            rod, coal['result'], rod,
            cobble, slab, cobble,
        ])
        if order.get('patternVersion') == 'previousGlassPattern':
            previous = bay['previousGlassPattern']
            self.assertEqual(previous['slot'], 5)
            patterns[previous['result']] = previous
        if which == 'chassisOrder':
            self.assertEqual(order['availablePatterns'], 9)
            patterns = {k:v for k,v in patterns.items() if v['slot'] < 9}
        if which == 'order':
            self.assertEqual(order['availablePatterns'], 8)
            patterns = {k:v for k,v in patterns.items() if v['slot'] < 8}
        self.assertGreater(order['bytes'], 0)
        self.assertLessEqual(order['bytes'], bay['cpuBytes'])
        built, stock = Counter(), Counter()
        def need(item, n, parents=()):
            self.assertNotIn(item, parents)
            if item not in patterns:
                stock[item] += n
                return
            p = patterns[item]
            self.assertTrue(p['crafting'])
            self.assertFalse(p['substitute'])
            self.assertEqual(len(p['grid']), 9)
            runs, excess = divmod(n, p['count'])
            self.assertEqual(excess, 0)
            built[item] += runs * p['count']
            for sub, count in Counter(x for x in p['grid'] if x).items():
                need(sub, runs * count, (*parents, item))
        need(order['item'], order['count'])
        self.assertEqual(built, order['jobs'])
        self.assertEqual(stock, order['withdrawals'])
        return stock

    def test_ninth_slot(self):
        folder = Path(__file__).parent / 'aster-drive-bank'
        bay = json.loads((folder / 'autocrafting.json').read_text())
        order = bay['chassisOrder']
        self.assertEqual(order['received'], 1)
        self.assertEqual(order['item'], 'enderio:item_material@0')
        self.assertEqual(order['bytes'], 18)
        ingot = 'contenttweaker:energized_dark_ingot@0'
        grain = 'enderio:item_material@20'
        frame = 'thermalexpansion:frame@0'
        self.assertEqual(bay['patterns'][8]['grid'], [ingot,grain,ingot,grain,frame,grain,ingot,grain,ingot])
        self.assertEqual(self.verify_order(bay,'chassisOrder'), {ingot:4,grain:4,frame:1})
        job = bay['processorBatch']
        processor = 'contenttweaker:methodology_processor@0'
        self.assertEqual(job['received'], 2)
        self.assertEqual(job['jobs'][processor] + job['withdrawals'][processor], 2)
        self.assertEqual(job['jobs']['contenttweaker:printed_methodolgy_circuit@0'], 1)
        self.assertEqual(job['jobs']['appliedenergistics2:material@20'], 1)
        self.assertEqual(job['jobs']['appliedenergistics2:material@52'], 2)
        self.assertEqual(job['withdrawals']['appliedenergistics2:material@5'], 13)
        self.assertEqual(job['withdrawals']['plustic:osmiridiumingot@0'], 1)

    def test_blank_orders_with_alloy_smelter(self):
        from collections import Counter
        root = Path(__file__).parent / 'aster-drive-bank'
        bay = json.loads((root / 'autocrafting.json').read_text())
        base = bay['patternOrder']
        electrical = 'enderio:item_alloy_ingot@0'
        self.assertEqual([job['count'] for job in bay['alloyBatches']], [4,3])
        for order in bay['alloyBatches']:
            n = order['count']
            made = order['jobs'][electrical]
            pending = {key: n*count for key,count in base['jobs'].items()}
            pending[electrical] = made
            self.assertEqual(pending, order['jobs'])
            bill = Counter({key: n*count for key,count in base['withdrawals'].items()})
            bill[electrical] -= made
            self.assertGreaterEqual(bill[electrical],0)
            bill['thermalfoundation:material@160'] += made
            bill['appliedenergistics2:material@5'] += made
            self.assertEqual(dict(+bill), order['withdrawals'])
            self.assertEqual(order['bytes'], base['bytes'] * n + 10 * made)
            self.assertLessEqual(order['bytes'], bay['cpuBytes'])

    def test_tower_routes(self):
        root = Path(__file__).parent / 'aster-drive-bank'
        d = json.loads((root / 'tower-module.json').read_text())
        loc = {tuple(row[:3]): row[3:] for row in d['blocks']}
        self.assertEqual(len(loc),64)
        for j,tap in enumerate(d['smartTaps'],1):
            wing={q:k for q,(k,g) in loc.items() if g=='wing-'+str(j)}
            self.assertEqual(sorted(wing.values()),sorted('IA'*8))
            def near(a,b):
                return sum(abs(i-j) for i,j in zip(a,b))==1
            self.assertTrue(near(tap,d['denseFeed']))
            self.assertEqual(sum(near(q,tap) for q in wing),1)
            for q,k in wing.items():
                around=[v for v in loc if near(q,v)]
                self.assertGreaterEqual(len(around),3)
                self.assertTrue(all(v in wing and wing[v]!=k for v in around))
        centers=[x for x,y,z in d['centers']]
        self.assertEqual(centers,[-10,0,10])
        self.assertEqual(d['footprint'],[[-14,-1,-4],[14,5,4]])
