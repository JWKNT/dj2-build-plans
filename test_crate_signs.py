"""Crate counts, grid orientation and access across both sides of the south gate."""
import json
import unittest
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

root = Path(__file__).parent
hub = root/'me-hub'

class CrateSigns(unittest.TestCase):
    def setUp(self):
        self.p = json.loads((hub/'crate-signs.json').read_text())
        self.wall = json.loads((root/'aster-south-landing'/'storage.json').read_text())
        self.fit = json.loads((hub/'fit-out.json').read_text())

    def test_stock_and_alignment(self):
        self.assertEqual(self.p['anchor'], self.wall['anchor'])
        self.assertEqual(self.p['anchor'], self.fit['anchor'])
        self.assertEqual(self.p['crate'], self.wall['block'])
        ports = self.fit['zones']['Early crates']['ports']
        existing = [s[k] for s in self.wall['stacks'] for k in ('lower','upper') if k in s]
        moves = self.p['relocate']
        self.assertCountEqual([m['source'] for m in moves],[s['inlay'] for s in self.wall['stacks'] if 'inlay' in s])
        self.assertCountEqual([m['target'] for m in moves], ports.values())
        self.assertEqual(len(set(map(tuple,existing+list(ports.values())))),8)
        self.assertEqual(self.p['crate_slots'],117)
        self.assertEqual(ports,{'parts':[6,1,11],'blocks':[7,1,11]})

    def test_panels(self):
        recovered = Counter()
        placed = Counter()
        tiles = set()
        for panel in self.p['panels']:
            x,h,z = panel['at']
            self.assertEqual(h,2)
            self.assertEqual((panel['face'],panel['depth']), ('north',0) if z==11 else ('south',15))
            self.assertEqual(len(panel['rows']),16)
            self.assertTrue(all(len(r)==16 for r in panel['rows']))
            self.assertEqual(Counter(''.join(panel['rows'])), {panel['blank']:192,panel['ink']:64})
            recovered[panel['blank']] += 64
            placed[panel['ink']] += 64
            tiles.add((x,z))
        self.assertEqual(tiles,{(2,20),(5,20),(6,11),(7,11)})
        self.assertEqual(recovered,placed)
        self.assertEqual(placed,{'L':128,'E':128})
        svg = ElementTree.parse(hub/'crate-signs.svg')
        self.assertEqual(len(list(svg.iter('{http://www.w3.org/2000/svg}rect'))),1025)

    def test_crafting_access(self):
        path = self.p['verified']['walk']
        self.assertEqual({(x,h,z)for x,h,z,l in path},{(x,1,z)for x in range(4,12)for z in [7,8,9,10]})
        self.assertGreaterEqual(min(r[-1] for r in path),8)

    def test_counter_and_rear_aisle(self):
        frame = json.loads((hub/'project-counter.json').read_text())
        bench = json.loads((hub/'workbench.json').read_text())
        cells = {tuple(row[:3]):row[3] for row in frame['blocks']}
        ports = self.fit['zones']['Early crates']['ports']
        self.assertEqual(ports,frame['manual_crates'])
        self.assertEqual(Counter(cells.values()),{'E':6,'C':2,'S':2})
        self.assertEqual(len(cells),len(frame['blocks']))
        self.assertEqual(set(cells) | set(map(tuple,ports.values())),
                         {(x,h,11)for x in range(5,9)for h in (1,2,3)})
        self.assertEqual({x for x,h,z in ports.values()}, {x for x,h,z in bench['crafting_tables']})
        self.assertEqual(bench['aisles'],[7,8,9,10])
        self.assertEqual(frame['keep_light'],[6,0,10])
        rear = self.p['verified']['rear']
        self.assertEqual({(x,h,z)for x,h,z,l in rear},{(x,1,z)for x in range(5,9)for z in range(12,15)})
        self.assertGreaterEqual(min(r[3]for r in rear),8)
        for item in self.fit['zones'].values():
            (a,b,c),(d,e,f) = item['allowance']
            for x,h,z,l in rear + self.p['verified']['walk']:
                self.assertFalse(a<=x<=d and c<=z<=f and b<=2 and e>=1)
        self.assertTrue((hub/'project-counter.nbt').is_file())

    def test_counter_labels_and_access(self):
        layout = json.loads((hub/'gear-counter.json').read_text())
        frame = json.loads((hub/layout['frame']).read_text())
        self.assertEqual(layout['anchor'], frame['anchor'])
        self.assertEqual(layout['axes'], frame['axes'])
        self.assertEqual(layout['inlays'], 'crate-signs.json')
        self.assertEqual([s['crate'] for s in layout['signs']], ['blocks', 'parts'])
        self.assertEqual([s['lines'][0] for s in layout['signs']], ['BUILD STOCK', 'TOOLS + PARTS'])
        for sign in layout['signs']:
            x,h,z = sign['at']
            self.assertEqual((h,z,sign['face'],sign['block']), (3,10,'north','minecraft:wall_sign@2'))
            self.assertIn([x,h,z+1,'C','frame'],frame['blocks'])
            self.assertEqual(frame['manual_crates'][sign['crate']], [x,1,z+1])
            self.assertEqual(len(sign['lines']),4)
            self.assertTrue(all(len(line)<=15 for line in sign['lines']))
            self.assertEqual(len(layout['rows'][sign['crate']])*layout['columns'],self.p['crate_slots'])
        self.assertEqual(layout['rows']['parts'],['Picks','Hand tools','Weapons','Armor']+['Parts']*5)
        aisle = layout['aisle']
        self.assertEqual((aisle['from_tile'],aisle['to_tile']),([4,1,7],[11,1,10]))
        self.assertEqual(aisle['clear_height'],2)
        self.assertGreaterEqual(aisle['light'][0],8)
