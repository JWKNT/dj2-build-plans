import json
from pathlib import Path
import unittest
from xml.etree import ElementTree

class BatchAlloy(unittest.TestCase):
    def setUp(self):
        root = Path(__file__).parent / 'ore-hall'
        self.layout = json.loads((root/'layout.json').read_text())
        self.bay = self.layout['batchAlloy']
        self.parts = {tag: (x, y, z) for x, y, z, block, tag in self.bay['parts']}
        self.deck = {tuple(row[:3]): row[3] for row in json.loads((root/'deck.json').read_text())['blocks']}
        self.wires = {tuple(row[:3]): row[3] for row in self.layout['conduits']}
        self.plan = ElementTree.parse(root/'plan.svg')

    def test_facing_and_switch(self):
        self.assertEqual(self.bay['front'], 'north')
        self.assertEqual(self.bay['rest'], 'off')
        self.assertEqual(self.bay['mode'], 'ALLOY')
        self.assertEqual(self.parts['support'], (14, -4, 39))
        self.assertEqual(self.parts['switch'], (14, -5, 39))
        for pos in self.parts.values():
            self.assertNotIn(pos, self.deck)
            self.assertNotIn(pos, self.wires)
            self.assertNotIn(pos[2], [40,41])
        for x,y,z,face,*lines in self.bay['signs']:
            self.assertIn(x,(12,14))
            self.assertEqual((y,z,face),(-4,37,'north'))
            self.assertEqual(self.deck[x,y,38], 'E')
            self.assertEqual(len(lines),4)
            self.assertTrue(all(len(t)<=15 for t in lines))
        self.assertEqual(self.deck[13,-4,38], 'L')

    def test_shared_bundle(self):
        self.assertEqual(len(self.wires),35)
        self.assertEqual(self.bay['ports'], [
            [14,-6,39,'north','INPUT','ON',None,'cyan'],
            [13,-6,39,'north','IN_OUT','IGNORE','cyan','silver'],
            [12,-6,39,'north','OUTPUT','NEVER','silver',None]])
        for name, row in zip(('input','smelter','output'), self.bay['ports']):
            x,y,z = row[:3]
            self.assertEqual(self.parts[name],(x,y,z-1))
            self.assertEqual(self.wires[x,y,z],'item + energy')
        colors = {r[3] for r in self.layout['ports']}
        colors.update(c for row in self.layout['eastBay']['ports'] for c in row[-2:] if c)
        self.assertFalse(colors & {'cyan','silver'})

    def test_trials(self):
        a,b = self.bay['trials']
        self.assertEqual(a['inputs'],{'minecraft:redstone@0':4,'minecraft:gold_ingot@0':4,'minecraft:glowstone_dust@0':4})
        self.assertEqual((a['output'], a['count']), ('enderio:item_alloy_ingot@1',4))
        self.assertEqual(b['inputs'], {a['output']:2,'minecraft:ender_pearl@0':2})
        self.assertEqual((b['output'], b['count']), ('enderio:item_alloy_ingot@2',2))
        for trial in (a,b):
            self.assertEqual(trial['mode'],'ALLOY')
            self.assertEqual(trial['idleFE'],500000)

    def test_map(self):
        positions = {(t.attrib['x'],t.attrib['y']): t.text for t in self.plan.iter('{http://www.w3.org/2000/svg}text')}
        for x,z,key in [(12,38,'OUT'),(13,38,'A'),(14,38,'IN'),(14,39,'L'),(12,42,'L'),(12,43,'IN'),(13,43,'M2'),(14,43,'OUT'),(7,44,'G'),(9,43,'Q')]:
            self.assertEqual(positions[str(110+34*x),str(132+34*(z-35))],key)
