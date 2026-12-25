import gzip
import json
import unittest
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

site = Path(__file__).parent / 'solar-court'
deck = json.loads((site / 'deck.json').read_text())
plant = json.loads((site / 'equipment.json').read_text())
cells = {(x,y,z): k for x,y,z,k,_ in deck['blocks']}
parts = {(x,y,z): k for x,y,z,k in plant['parts']}


class TestSolarCourt(unittest.TestCase):
    def test_exports(self):
        ElementTree.parse(site / 'plan.svg')
        self.assertEqual(len(cells), len(deck['blocks']))
        self.assertEqual(Counter(cells.values()), deck['counts'])
        self.assertFalse(parts.keys() & cells.keys())
        self.assertEqual(deck['hubOffset'], plant['hubOffset'])
        data = gzip.decompress((site / 'deck.nbt').read_bytes())
        self.assertEqual(data.count(b'\x00\x03pos'), len(cells))
        self.assertNotRegex(str([deck,plant]), 'facade|cover|thermaldynamics')
        self.assertEqual(len([p for p in cells if p[1]==0]),164)

    def test_open_plant(self):
        self.assertEqual(len(plant['parts']),40)
        self.assertEqual(Counter(parts.values()),dict(B=37,C=1,I=1,V=1))
        self.assertEqual([parts[13,2,3], parts[13,2,6], parts[14,2,6]],['C','I','V'])
        for x in range(12,16):
            for z in range(3,7):
                self.assertIn((x,0,z),cells)
                self.assertEqual(parts[x,1,z],'B')
                for y in (2,3):
                    self.assertEqual((x,y,z) in parts,x in (12,15) or z in (3,6))

    def test_aisles(self):
        floor = {(x,z) for x,y,z in cells if y==0}
        guard = {(x,z) for x,y,z in cells if y==1}
        future = {(x,4) for x in range(4,9)} | {(13,7),(14,7)}
        walking = floor - guard - future - {(x,z) for x,_,z in parts}
        self.assertEqual(len(walking),99)
        self.assertTrue(all((x,z) in walking for x in range(16) for z in (1,2)))
        self.assertTrue(all((x,8) in walking for x in range(6,16)))
        self.assertEqual(plant['openings'],[[-1,1,1],[-1,1,2]])
        connected = {(0,1)}
        for _ in range(len(walking)):
            around = {(x+a,z+b) for x,z in connected for a,b in ((1,0),(-1,0),(0,1),(0,-1))}
            self.assertLessEqual(around - floor,{(-1,1),(-1,2)})
            if around & walking <= connected:
                break
            connected.update(around & walking)
        self.assertEqual(walking,connected)

    def test_water_pass(self):
        batch = plant['waterPass']
        fittings = {tuple(item['at']):item for item in batch['parts']}
        self.assertEqual(set(fittings), {(13,1,7),(13,2,7),(14,2,7)})
        self.assertFalse(set(fittings) & (cells.keys() | parts.keys()))
        self.assertIn((13,0,7),cells)
        self.assertEqual(batch['otherFaces'],'NONE')
        self.assertEqual(fittings[13,2,7]['down'],'PULL')
        for x,mode in ((13,'PUSH'),(14,'PULL')):
            t = fittings[x,2,7]
            self.assertEqual(t['north'],mode)
            self.assertEqual(t['void'],'NEVER')
            self.assertEqual(t['item'],'enderio:block_tank@1')
            self.assertEqual(t['capacityMb'],32000)
        self.assertLessEqual(batch['initialWaterMb'],fittings[13,1,7]['capacityMb'])
        self.assertLessEqual(batch['initialWaterMb']//10,fittings[14,2,7]['capacityMb'])

    def test_lithium_pass(self):
        run = plant['lithiumPass']
        bay = {tuple(item['at']): item for item in run['parts']}
        self.assertEqual(set(bay), {(x,y,7) for x in (13,14) for y in (1,2)})
        self.assertFalse(set(bay) & (cells.keys() | parts.keys()))
        for x in (13,14):
            self.assertIn((x,0,7),cells)
            self.assertEqual(bay[x,1,7]['item'],'extrautils2:drum@2')
        self.assertEqual(bay[13,2,7]['facing'],'south')
        tank = bay[14,2,7]
        self.assertEqual(tank['void'],'NEVER')
        self.assertLessEqual(run['brineMb'],tank['capacityMb'])
        self.assertLessEqual(run['liquidLithiumMb'],10000)
        self.assertLessEqual(abs(run['brineMb']-10*run['liquidLithiumMb']),1)
        self.assertEqual([(s['north'],s['down']) for s in run['outletStages']],
                         [('PULL','NONE'),('PUSH','NONE'),('PULL','NONE'),('NONE','NONE'),('NONE','PUSH')])

    def test_second_batch(self):
        run = plant['lithiumPass']
        sample = run['secondRun']
        tank, = (p for p in run['parts'] if p['at']==[14,2,7])
        self.assertTrue(sample['emptyOutletRequired'])
        self.assertEqual(sample['initialWaterMb'],10*sample['brineMb'])
        self.assertEqual(sample['brineMb'],10*sample['liquidLithiumMb'])
        self.assertEqual(tank['capacityMb']-sample['brineMb'],240)
        self.assertLess(sample['liquidLithiumMb'],10000)
