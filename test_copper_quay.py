import unittest
from pathlib import Path
from collections import Counter
import json
import xml.etree.ElementTree as ET
from test_tower_windows import structure

class CopperQuay(unittest.TestCase):
    def setUp(self):
        self.base = Path(__file__).parent / 'hub-service-walk/excavator'
        self.p = json.loads((self.base / 'copper.json').read_text())

    def test_surface(self):
        model = structure(self.base / 'copper-deck.nbt')
        self.assertEqual(model['size'], [10, 2, 10])
        self.assertEqual(len(model['blocks']), 97)
        self.assertEqual(len({tuple(v['pos']) for v in model['blocks']}), 97)
        low = self.p['bounds'][0]
        actual = {tuple(x + y for x, y in zip(row['pos'], low)): model['palette'][row['state']] for row in model['blocks']}
        self.assertEqual(Counter(r[3] for r in self.p['blocks']), Counter(A=46, L=10, C=11, B=27, T=3))
        for x, y, z, k, stage in self.p['blocks']:
            b = actual[x, y, z]
            name, meta = self.p['palette'][k].split('@')
            if k == 'T':
                self.assertEqual(b['Properties']['facing'], 'south')
                self.assertEqual(b['Properties']['type'], 'black_granite')
            else:
                self.assertEqual(b['Name'], name)
                if name.startswith('chisel:'):
                    self.assertEqual(b['Properties']['variation'], meta)
            self.assertEqual(y, -4 if stage == 'deck' else -3)
        ET.parse(self.base / 'copper.svg')

    def test_connections(self):
        drive = json.loads((self.base / self.p['drive']).read_text())
        full = {tuple(cell[:3]) for cell in drive['cells']}
        platform = {tuple(cell[:3]) for cell in self.p['blocks']}
        self.assertEqual(len(full), 80)
        self.assertFalse(full & platform)
        self.assertEqual(self.p['ducts'], [[-i, 1, -5] for i in range(22)])
        self.assertFalse(full.intersection(map(tuple, self.p['ducts'])))
        self.assertEqual(self.p['fromMagnetite'], [21, 0, 0])
        self.assertEqual(len(set(self.p['returnSlots'])), 4)
        self.assertEqual(self.p['drawer'], [0, 0, -5])
        for span, limit in zip(self.p['supply'], [16, 32]):
            length = sum((x-y)**2 for x,y in zip(span['start'],span['end']))**0.5
            self.assertEqual(round(length, 2), span['length'])
            self.assertLessEqual(length, limit)

    def test_control_and_drive(self):
        drive = json.loads((self.base / self.p['drive']).read_text())
        panel = self.p['console']
        body = {tuple(x[:3]) for x in drive['cells'] if x[3] != 'd'}
        console = {tuple(x[:3]) for x in panel['blocks'] + self.p['cutoff']}
        self.assertEqual((len(body), len(console)), (68, 24))
        self.assertFalse(body & console)
        self.assertEqual(self.p['drawer'], drive['hammer']['clearFirst'])
        self.assertEqual(drive['operator'], [5, -2, -4])
        self.assertEqual(self.p['supply'][1]['end'], self.p['cutoff'][-1][:3])
        self.assertEqual(panel['ticks'], 840)
        test = self.p['cutoffTest']
        self.assertFalse(test['motorConnected'])
        self.assertTrue(test['locked'])
        for sample, name in [('start', 'running'), ('stop', 'idle')]:
            state = panel[name]
            self.assertEqual(test[sample], [state['control'], state['latch']])
        self.assertGreaterEqual(test['stopObservedSeconds'], 40)
        self.assertLess(test['stopObservedSeconds'], 54)

    def test_shared_return(self):
        p = self.p
        source, destination = p['sourceSlots'], p['returnSlots']
        self.assertIsNone(source[3])
        self.assertEqual(source[:3], [destination[i] for i in (2, 1, 3)])
        self.assertEqual(p['transfer']['allowed'], source[:3])
        self.assertEqual(p['transfer']['side'], 'down')
        t=p['transfer']
        self.assertEqual(t['item'],'enderio:item_item_conduit@0')
        self.assertEqual(t['filter'],'enderio:item_basic_item_filter@0')
        self.assertTrue(t['matchMetadata'])
        self.assertFalse(t['oreDictionary'])
        self.assertEqual([t['extract'],t['insert']],[p['ducts'][0],p['ducts'][-1]])
        self.assertEqual(t['insertFace'],'down')
        self.assertEqual(t['intermediatePorts'],[])
        trial=p['conduitTrial']
        self.assertEqual(trial['drawerOrder'],destination)
        self.assertEqual([n-m for n,m in zip(trial['after'],trial['before'])],[0,4,2,0])
        self.assertFalse(any(trial['sourceAfter']))
        self.assertTrue(trial['manualStop'])
        self.assertTrue(p['transfer']['locked'])
        self.assertFalse(p['transfer']['void'])
        self.assertEqual(p['drawerCapacityPerSlot'], 1024)
        self.assertEqual(p['ducts'][0], [0, 1, -5])
        self.assertEqual(p['ducts'][-1], [-21, 1, -5])
        self.assertEqual(p['liveTest']['concurrency'], 1)
        self.assertTrue(p['liveTest']['automaticStop'])
        self.assertGreaterEqual(p['liveTest']['startSignal'], 12)
        self.assertTrue(40 <= p['liveTest']['observedSeconds'] <= 54)
