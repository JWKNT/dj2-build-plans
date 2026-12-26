import json
import unittest
from pathlib import Path

root = Path(__file__).parent / 'hub-service-walk' / 'farming'
counter = json.loads((root / 'farm-counter.json').read_text())
compost = json.loads((root / 'compost.json').read_text())['return']
slime = json.loads((root / 'slime-collector.json').read_text())['return']


class FarmCounter(unittest.TestCase):
    def test_receivers(self):
        drawers = counter['drawers']
        self.assertEqual(len(set(d['lock'] for d in drawers)), 7)
        for d, product in zip(drawers, (compost, slime)):
            self.assertEqual(d['at'], product['drawer'])
            self.assertEqual(d['lock'], product['whitelist'][0])
            self.assertEqual(d['facing'], product['front'])
            self.assertFalse(d['void'])

    def test_pearl_receiver(self):
        receiver, = [d for d in counter['drawers'] if d['lock'] == 'minecraft:ender_pearl@0']
        self.assertEqual(receiver['at'], [40, -5, -4])
        self.assertEqual(receiver['block'], 'storagedrawers:basicdrawers@1')
        self.assertEqual((receiver['wood'], receiver['facing']), ('birch', 'east'))
        self.assertEqual(receiver['slots']['top'], counter['drawers'][0]['lock'])
        self.assertEqual(receiver['slots']['bottom'], 'minecraft:ender_pearl@0')
        self.assertEqual(receiver['slots']['bottom'], receiver['lock'])
        self.assertFalse(receiver['void'])

    def test_egg_return(self):
        egg, = [d for d in counter['drawers'] if d['lock'] == 'minecraft:egg@0']
        self.assertEqual(egg['at'], [38, -5, -4])
        self.assertEqual((egg['wood'], egg['facing'], egg['void']), ('spruce', 'south', False))
        route = json.loads((root / 'ranch-lines.json').read_text())
        line, = [s for s in route['paths'] if s['product'] == 'eggs']
        house = json.loads((root / 'egg-house.json').read_text())
        x,y,z = house['configure']['drawer']
        self.assertEqual(line['start'], [x,y-1,z])
        self.assertEqual(line['count'], 67)
        port, = [p for p in route['ports'] if p['at'] == line['start']]
        self.assertEqual((port['face'], port['extract'], port['redstone']), ('up', 'white', 'IGNORE'))
        self.assertIn(line['end'], [p['at'] for p in counter['inlets'] if p['face']=='down'])

    def test_feet(self):
        base = {tuple(p) for p in counter['foot']}
        self.assertEqual(len(base), 8)
        for d in counter['drawers']:
            x,y,z = d['at']
            self.assertIn((x,y-1,z), base)

    def test_exposed_inlets(self):
        self.assertEqual(counter['covers'], [])
        self.assertEqual(counter['facades'], [])
        ports = counter['inlets']
        self.assertEqual(len(ports), 3)
        directions = {'down': (0,-1,0), 'east': (1,0,0), 'north': (0,0,-1)}
        for inlet in ports:
            offset = directions[inlet['face']]
            self.assertEqual(inlet['target'], [a+b for a,b in zip(inlet['at'], offset)])
            self.assertEqual(inlet['type'], 'enderio:item_item_conduit@0')
            self.assertEqual(inlet['insert'], 'white')
            self.assertFalse(inlet['extract'])
            self.assertEqual(sum(abs(a-b) for a,b in zip(inlet['at'], counter['junction'])), 1)
        self.assertEqual({p['face']:p['target'] for p in ports},
                         {'east': slime['drawer'], 'north': [39,-5,-7], 'down': [39,-5,-5]})
        for name in ('terrace-returns', 'ranch-lines'):
            lines = json.loads((root / (name+'.json')).read_text())
            outlets = {(tuple(p['at']),p['face']) for p in lines['ports']
                       if p.get('mode') == 'OUTPUT' or p.get('insert') == 'white'}
            self.assertEqual(outlets, {(tuple(p['at']),p['face']) for p in ports})

    def test_relay_and_clearance(self):
        relay = json.loads((root / 'aubergine-cutoff.json').read_text())['output']
        self.assertEqual(counter['signal'], relay['conduit'])
        above = {(x,y+1,z) for x,y,z in (r['at'] for r in counter['drawers'])}
        clear = set(map(tuple,counter['clearAbove']))
        self.assertEqual(clear, above - {tuple(counter['signal'])})
        self.assertEqual(len(clear), 6)
        self.assertFalse(above & {tuple(p['at']) for p in counter['inlets']})
