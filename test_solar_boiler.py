import json
import unittest
from pathlib import Path
from collections import Counter
from test_solar_court import cells, parts, plant

plan = json.loads((Path(__file__).parent/'solar-court/boiler.json').read_text())
body = {(x,y,z): k for x,y,z,k in plan['parts']}
service = {(x,y,z): k for x,y,z,k in plan['service']}


class TestSolarBoiler(unittest.TestCase):
    def test_structure(self):
        self.assertEqual(plan['hubOffset'],plant['hubOffset'])
        self.assertEqual(Counter(body.values()),dict(C=24,G=8,H=1,P=1,W=1,S=1))
        for y, layer in enumerate(plan['layers'],1):
            for z,row in enumerate(layer,3):
                for x,key in enumerate(row,7):
                    self.assertEqual(key,body[x,y,z])
                    self.assertEqual(key=='C',sum([x!=8,y in (1,4),z!=4])>=2)
        self.assertEqual([body[8,y,4] for y in (2,3)],['H','P'])
        self.assertEqual([body[8,y,5] for y in (2,3)],['W','S'])
        self.assertEqual(service,{(8,2,6):'T',(8,3,6):'T',(9,1,6):'F'})
        self.assertEqual(body[9,1,5],'C')
        self.assertNotRegex(str(plan),'facade|cover|thermaldynamics')

    def test_access(self):
        water = {tuple(p['at']) for p in plant['waterPass']['parts']}
        added = body.keys() | service.keys()
        self.assertEqual(len(added),39)
        self.assertFalse(added & (cells.keys() | parts.keys() | water))
        blocked = {(x,z) for x,y,z in added | cells.keys() | parts.keys() | water if y>0}
        free = {(x,z) for x,y,z in cells if y==0} - blocked
        self.assertTrue(all((x,z) in free for x in range(16) for z in (1,2)))
        self.assertTrue(all((x,8) in free for x in range(6,16)))
        self.assertTrue(all((x,7) in free for x in range(7,11)))
        self.assertTrue(all(tuple(q) in free for q in plan['keepSky']))
        reached={(0,1)}
        for _ in range(len(free)):
            reached.update({(x+i,z+j) for x,z in reached for i,j in [(1,0),(-1,0),(0,1),(0,-1)]} & free)
        self.assertEqual(reached,free)

    def test_isotope_bench(self):
        bench = plant['isotopes']
        build = {tuple(p['at']):p for p in bench['parts']}
        self.assertEqual(set(build),{(4,1,4),(5,1,4),(5,2,4)})
        self.assertEqual(build[4,1,4]['face'],'east')
        self.assertEqual(build[4,1,4]['output'],build[5,1,4]['west'])
        self.assertEqual(build[5,1,4]['face'],'north')
        self.assertEqual(build[5,2,4]['powerTo'],'down')
        auto = {tuple(p['at']) for p in bench['automatic']}
        self.assertEqual(auto,{(4,2,4)})
        water = {tuple(p['at']) for p in plant['waterPass']['parts']}
        occupied = body.keys() | service.keys() | cells.keys() | parts.keys() | water
        self.assertFalse((build.keys() | auto) & occupied)
        occupied |= build.keys() | auto
        for x,z in bench['walkways']:
            self.assertIn((x,0,z),cells)
            self.assertFalse({(x,1,z),(x,2,z)} & occupied)
        self.assertEqual(bench['openSkyFrom'],[[x,3,z] for x,z in plan['keepSky']])
        for x,y,z in bench['openSkyFrom']:
            self.assertFalse(any(i==x and k==z and j>=y for i,j,k in occupied))
        self.assertNotRegex(str(bench),'facade|cover|thermaldynamics')

    def test_boiler_diagram(self):
        from xml.etree import ElementTree
        svg = ElementTree.parse(Path(__file__).parent/'solar-court/boiler.svg')
        tiles = [e for e in svg.iter() if 'data-pos' in e.attrib]
        self.assertEqual(len(tiles),39)
        self.assertEqual({tuple(map(int,e.attrib['data-pos'].split())):e.attrib['data-part']
                          for e in tiles},{**body,**service})
