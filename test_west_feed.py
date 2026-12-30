import json
import unittest
from pathlib import Path

folder = Path(__file__).resolve().parent / "me-hub" / "southwest-workshop"


class WestFeed(unittest.TestCase):
    def test_dedicated_run(self):
        d = json.loads((folder / "west-feed.json").read_text())
        self.assertEqual(d["controller"], [-2, 3, 2])
        self.assertEqual(d["face"], "west")
        self.assertEqual(d["cable"], "appliedenergistics2:part@16")
        self.assertEqual(d["path"], [[-3, y, 2] for y in range(3, -2, -1)]
                         + [[x, -1, 1] for x in range(-3, -14, -1)]
                         + [[-13, -1, z] for z in range(2, 8)])
        self.assertEqual(d["interface"]["at"], [-13, 0, 7])
        self.assertEqual(d["interface"]["item"], "appliedenergistics2:interface@0")
        self.assertEqual(d["covers"] + d["facades"], [])
        chain = [d["controller"]] + d["path"] + [d["interface"]["at"]]
        for i, a in enumerate(chain):
            for j, b in enumerate(chain[:i]):
                distance = sum(abs(x-y) for x, y in zip(a, b))
                self.assertGreaterEqual(distance, 1)
                self.assertEqual(distance == 1, i-j == 1)

    def test_independent_cpu(self):
        d = json.loads((folder / 'west-feed.json').read_text())
        unit = d["independentCPU"]
        self.assertTrue(unit["formed"] and unit["powered"] and unit["active"])
        self.assertEqual(unit["bytes"], 64 * 1024)
        x, y, z = unit["at"]
        self.assertIn(unit["tap"], d["path"])
        self.assertEqual(unit["tap"], [x, y, z+1])
        self.assertEqual(unit["mount"], [x, y+1, z])
        for q in (d["cpu"]["at"], d["cpu"]["extension"]["at"]):
            self.assertGreater(sum(abs(u-v) for u, v in zip(q, unit["at"])), 1)

    def test_interface_and_chest(self):
        d = json.loads((folder / "west-feed.json").read_text())
        chest = json.loads((folder / "rear-feed.json").read_text())["containers"][0]
        self.assertEqual(d["chest"], chest["position"])
        x, y, z = d["interface"]["at"]
        self.assertEqual([x, y+1, z], d["chest"])
        self.assertEqual(d["replaced"], [[-3, 0, 2], [x, y, z]])
        trial = d["test"]
        self.assertEqual(d["recovered"][trial["input"]], len(d["replaced"]))
        self.assertEqual(trial["storedAfter"]-trial["storedBefore"], trial["count"])
        self.assertEqual(trial["count"], 1)

    def test_filtered_return(self):
        d = json.loads((folder / 'west-feed.json').read_text())
        run = json.loads((folder / 'rear-feed.json').read_text())
        tray = run['containers'][1]
        self.assertEqual((tray['extract'],tray['insert']),('green','blue'))
        self.assertEqual(tray['filter']['slot'],'extract')
        parts = [row['output'] for row in run['mixed_trial']]
        extra = ['appliedenergistics2:material@'+str(i) for i in (22,23,24)]
        extra += ['contenttweaker:printed_methodolgy_circuit@0','contenttweaker:methodology_processor@0','contenttweaker:operation_processor@0']
        self.assertEqual(tray['filter']['item'],'enderio:item_advanced_item_filter@0')
        self.assertEqual(tray['filter']['allow'],parts+extra)
        self.assertTrue(tray['filter']['matchNBT'])
        self.assertEqual(tray['filter']['trial'],dict(units=4,item=parts[0],received=4))
        self.assertTrue(tray['filter']['matchMetadata'])
        self.assertFalse(tray['filter']['oreDictionary'])
        route=d['return']
        self.assertEqual(route['west'],dict(insert='green',extract=False))
        x,y,z=route['conduit']
        self.assertEqual([x-1,y,z],d['interface']['at'])
        self.assertEqual([x,y+1,z],run['line'][0]['position'])
        self.assertEqual(route['lever'],[-9,2,7])
        self.assertEqual(route['mount'],[-9,2,6])
        self.assertEqual(route['sign'],[-9,4,7])
        self.assertTrue(all(len(line)<=15 for line in route['label']))
        recipes=d['interface']['patterns']
        self.assertEqual(len(recipes),6)
        for index,(pattern,trial) in enumerate(zip(recipes,run['mixed_trial']),1):
            self.assertEqual(pattern['slot'],index)
            self.assertEqual(pattern['inputs'],{trial['input']:1})
            self.assertEqual(pattern['outputs'],{trial['output']:1})
            self.assertEqual(len(pattern['orders']),2)
            for job in pattern['orders']:
                self.assertEqual(job['bytes'],10*job['units'])
                self.assertEqual(job['units'],job['received'])
                self.assertGreater(job['received'],0)
        order=d['interface']['patterns'][0]
        silicon=run['mixed_trial'][0]
        self.assertEqual(order['inputs'],{silicon['input']:1})
        self.assertEqual(order['outputs'],{silicon['output']:1})
        self.assertEqual([o['units'] for o in order['orders']],[1,3])
        for o in order['orders']:
            self.assertGreater(o['bytes'],0)
            self.assertEqual(o['received'],o['units'])

    def test_assembly_spur(self):
        d = json.loads((folder / 'assembly-feed.json').read_text())
        w = json.loads((folder / d['returnVia']).read_text())
        self.assertEqual(d['tap'], w['path'][-1])
        chain = [d['tap'], *d['path'], d['interface']['at'], d['intake']['at'], d['extract']['at']]
        self.assertEqual(chain, [[x, -1, 7] for x in range(-13, -7)])
        self.assertEqual(d['interface']['item'], w['interface']['item'])
        self.assertEqual(d['cable'], 'appliedenergistics2:part@56')
        self.assertEqual(d['intake']['item'], 'immersiveengineering:wooden_device0@0')
        self.assertEqual(d['extract'], dict(at=[-8, -1, 7], face='west', color='green', signal='always'))
        self.assertEqual((d['wall'], d['floor']), (True, False))
        self.assertFalse(d['covers'] or d['facades'])
        printed = [next(iter(p['outputs'])) for p in w['interface']['patterns']]
        finished = ['appliedenergistics2:material@' + str(i) for i in range(22, 25)]
        finished.append('contenttweaker:methodology_processor@0')
        finished.append('contenttweaker:operation_processor@0')
        for i, key in enumerate(finished, 1):
            self.assertEqual(d['patterns'][i-1], dict(slot=i, inputs={
                printed[0]: 1, printed[i]: 1, 'minecraft:redstone@0': 1}, outputs={key: 1}))
        self.assertEqual(set(r['item'] for r in d['orders']), set(finished))
        for r in d['orders']:
            n = r['received']
            self.assertEqual(n, r['count'])
            self.assertEqual(n, r['jobs'][r['item']])
            for ingredient in d['patterns'][finished.index(r['item'])]['inputs']:
                self.assertEqual(r['jobs'].get(ingredient, 0) + r['withdrawals'].get(ingredient, 0), n)
        self.assertTrue(any(r['jobs'].get(printed[0]) == r['jobs'].get(printed[1]) == r['count']
                            for r in d['orders'] if r['item'] == finished[0]))

    def test_steel_orders(self):
        drive = folder.parents[1] / 'aster-drive-bank' / 'autocrafting.json'
        orders = json.loads(drive.read_text())['steelBatches']
        self.assertEqual([r['bytes'] for r in orders], [155, 441])
        for r, count in zip(orders, (2, 9)):
            self.assertEqual(r['withdrawals']['minecraft:iron_ingot@0'], count)
            self.assertEqual(r['withdrawals']['immersiveengineering:material@17'], count)
            self.assertEqual(r['jobs']['thermalfoundation:material@160'], count * 2)
            self.assertEqual(r['jobs']['enderio:item_alloy_ingot@0'], count * 2)
            self.assertEqual(r['received'], r['jobs'][r['item']])

    def test_methodology_connections(self):
        rear = json.loads((folder / 'rear-feed.json').read_text())
        west = json.loads((folder / 'west-feed.json').read_text())
        lower = json.loads((folder / 'assembly-feed.json').read_text())
        cell = rear['methodology']
        x, y, z = cell['machine']['at']
        self.assertEqual([x, y, z], [-11, 0, 7])
        self.assertEqual([x, y-1, z], cell['power']['at'])
        self.assertEqual(cell['power']['at'], lower['path'][-1])
        self.assertEqual(cell['power']['item'], lower['cable'])
        self.assertEqual(cell['power']['additionalChannels'], 0)
        port = cell['itemPort']
        self.assertEqual(port['at'], [x-1, y, z])
        self.assertEqual(port['at'], west['return']['conduit'])
        self.assertEqual([port[k] for k in ('face', 'insert', 'extract')], ['east', 'red', 'blue'])
        self.assertEqual(port['filter']['allow'], ['plustic:osmiridiumingot@0'])
        self.assertEqual(cell['above'], dict(at=[x, y+1, z], face='down', mode='INPUT', signal='NEVER'))
        self.assertEqual(cell['above']['at'], rear['line'][1]['position'])
        self.assertIn(cell['circuit'], rear['assembly']['line']['ports'][1]['filter']['allow'])
        self.assertIn(cell['circuit'], rear['containers'][1]['filter']['allow'])
        self.assertEqual(cell['access']['at'], [x, y-2, z+1])
        self.assertEqual(cell['access']['connectorAt'], [x-1, y-2, z+1])


    def test_operation_station(self):
        rear = json.loads((folder / 'rear-feed.json').read_text())
        west = json.loads((folder / 'west-feed.json').read_text())
        lower = json.loads((folder / 'assembly-feed.json').read_text())
        cell = rear['operation']
        x, y, z = cell['machine']['at']
        self.assertEqual(cell['itemPort']['at'], [x, y, z+1])
        self.assertIn([x, y-1, z+1], [c['position'] for c in rear['line']])
        self.assertEqual(cell['additionalChannels'], 0)
        part, proc = cell['circuit'], 'contenttweaker:operation_processor@0'
        self.assertEqual(west['interface']['patterns'][5]['inputs'], {cell['itemPort']['filter']['allow'][0]: 1})
        self.assertEqual(west['interface']['patterns'][5]['outputs'], {part: 1})
        self.assertIn(part, rear['assembly']['line']['ports'][1]['filter']['allow'])
        allow = rear['containers'][1]['filter']['allow']
        self.assertIn(proc, allow)
        self.assertEqual(len(allow), len(set(allow)))
        self.assertLessEqual(len(allow), 10)
        fresh = [r for r in lower['orders'] if r['item'] == proc and r['jobs'].get(part)]
        self.assertEqual([r['withdrawals']['thermalfoundation:material@136'] for r in fresh], [1])

    def test_methodology_orders(self):
        west = json.loads((folder / 'west-feed.json').read_text())
        lower = json.loads((folder / 'assembly-feed.json').read_text())
        part = 'contenttweaker:printed_methodolgy_circuit@0'
        ingot = 'plustic:osmiridiumingot@0'
        proc = 'contenttweaker:methodology_processor@0'
        self.assertEqual(west['interface']['patterns'][4],
                         dict(slot=5, inputs={ingot: 1}, outputs={part: 1}, testedIn='assembly-feed.json'))
        orders = [r for r in lower['orders'] if r['item'] == proc]
        self.assertEqual([r['received'] for r in orders], [1, 3])
        for r in orders:
            n = r['received']
            self.assertEqual(r['jobs'], {proc: n, part: n, 'appliedenergistics2:material@20': n})
            self.assertEqual(r['withdrawals'], {ingot: n, 'appliedenergistics2:material@5': n,
                                                'minecraft:redstone@0': n})
            self.assertGreater(r['bytes'], 0)
