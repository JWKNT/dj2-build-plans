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
        extra += ['contenttweaker:printed_methodolgy_circuit@0','contenttweaker:methodology_processor@0']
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
        self.assertEqual(len(recipes),4)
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
