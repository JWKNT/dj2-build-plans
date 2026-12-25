import json
import unittest
from pathlib import Path

class TestQuarryBay(unittest.TestCase):
    def test_rear_feed_and_clearance(self):
        d=Path(__file__).parent/'ore-hall'
        layout=json.loads((d/'layout.json').read_text())
        bay=json.loads((d/'quarry-bay.json').read_text())
        self.assertEqual(bay['axes'],layout['axes'])
        self.assertEqual(bay['anchor'],layout['anchor'])
        pts=[a['at'] for a in bay['parts']]
        self.assertEqual(len(set(map(tuple,pts))),4)
        for p in pts:
            self.assertIn(p+['south'],layout['slots'])
            self.assertNotIn(p,layout['equipment'].values())
        self.assertIn(bay['existingFeed']+['item + energy'],layout['conduits'])
        x,y,z=bay['existingFeed']
        self.assertEqual(pts,[[x,y,z+1],[x,y+1,z+1],[x+1,y,z+1],[x+1,y+1,z+1]])
        self.assertEqual(bay['parts'][2]['north'],'disabled')
        self.assertFalse(bay['parts'][1]['powered'])

    def test_stopped_receiver(self):
        bay=json.loads((Path(__file__).parent/'ore-hall/quarry-bay.json').read_text())
        cell,lever,link,crate=bay['parts']
        self.assertEqual((cell['east'],link['west']),('output','energy input'))
        self.assertEqual((cell['redstone'],cell['maxFEPerTick']),('HIGH',1000))
        self.assertEqual(link['up'],'item output')
        self.assertEqual(link['autoEject'],['item'])
        self.assertIsNone(link['frequency'])
        self.assertEqual(bay['otherPorts'],'disabled')
        x,y,z=crate['at']
        sign=bay['sign']
        self.assertEqual(sign['at'],[x+1,y+1,z+1])
        self.assertEqual(sign['support'],[x+1,y+1,z])
        self.assertEqual(len(sign['lines']),4)
        self.assertTrue(all(len(line)<=15 for line in sign['lines']))
