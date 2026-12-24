from pathlib import Path
import json
import unittest

class Cobbleworks(unittest.TestCase):
    def setUp(self):
        self.p=json.loads((Path(__file__).parent/'stone-line/cobbleworks.json').read_text())

    def test_back_wall(self):
        p=self.p
        self.assertEqual(p['offset_from_forge'],[0,-2,-3])
        self.assertEqual(p['axes'],['east','up','south'])
        self.assertEqual(p['controller'],[-1,2,0])
        self.assertEqual(p['bus'],[-1,3,0])
        self.assertEqual(p['item'],'enderio:item_item_conduit@0')
        self.assertEqual(len(p['item_conduits']),10)
        self.assertEqual(sorted(p['item_conduits']),[[-1,0,-2],[-1,0,-1],[-1,0,0],[-1,0,1],[-1,1,-1],[-1,1,0],[-1,1,1],[-1,2,-1],[-1,2,1],[0,0,-2]])
        self.assertTrue(p['disable_unused_faces'])
        self.assertTrue(all(t['redstone']=='ignore' for t in p['extract']))
        self.assertEqual([(t['at'],t['face']) for t in p['extract'][:3]], [([-1,0,z],'east') for z in (-1,0,1)])
        for z,m in enumerate(p['machines'],-1):
            self.assertEqual(m['at'],[0,0,z])
            self.assertEqual(m['front'],'east')
            self.assertEqual(m['rear'],'west')
            self.assertIn([1,0,z],p['keep_aisle_clear'])
            self.assertIn([0,-1,z],p['power_inputs'])
            self.assertEqual([v['at']for v in m['drawers']],[[0,1,z],[0,2,z]])

    def test_intermediate_products(self):
        colors=['YELLOW','BLUE','GREEN','ORANGE','PURPLE']
        outputs={('minecraft:cobblestone@0','FURNACE'):'minecraft:stone@0',
                 ('minecraft:cobblestone@0','GRIND'):'minecraft:gravel@0',
                 ('minecraft:gravel@0','GRIND'):'minecraft:sand@0',
                 ('minecraft:sand@0','GRIND'):'appliedenergistics2:material@5',
                 ('minecraft:sand@0','FURNACE'):'minecraft:glass@0'}
        supply=set()
        for m in self.p['machines']:
            stages=['minecraft:cobblestone@0']
            for mode in m['modes']:
                stages.append(outputs[stages[-1],mode])
            self.assertLessEqual(len(stages),len(colors))
            items=[stages[colors.index(c)]for c in m['west_colors']+m.get('north_colors',[])]
            self.assertEqual(items,[d['item']for d in m['drawers']])
            supply.update(items)
        self.assertEqual(supply,set(outputs.values())|{'minecraft:cobblestone@0'})

    def test_filter_path(self):
        p=self.p
        cap=p['controller_filter']
        self.assertIn(cap['at'],p['item_conduits'])
        x,y,z=cap['at']
        self.assertEqual((cap['face'],[x,y+1,z]),('up',p['controller']))
        self.assertEqual((cap['mode'],cap['entries']),('allow',['minecraft:gravel@0','appliedenergistics2:material@5']))
        self.assertEqual(cap['stock_per_item'],64)
        self.assertEqual(cap['filter'],'enderio:item_limited_item_filter@0')
        targets={d['item']:d['at'] for m in p['machines'] for d in m['drawers']}
        self.assertEqual({d['item'] for d in p['insert']},set(targets)-set(cap['entries']))
        for d in p['insert']:
            x,y,z=d['at']
            self.assertIn(d['at'],p['item_conduits'])
            self.assertEqual((d['face'],[x+1,y,z]),('east',targets[d['item']]))

    def test_bulk_cobble(self):
        p=self.p
        m=p['machines'][0]
        self.assertEqual(m['west_colors'],['YELLOW'])
        self.assertEqual(m['north_colors'],['BLUE'])
        self.assertEqual(p['extract'][0]['speed_upgrades'],1)
        rates=p['rates_per_second']
        self.assertLess(rates['bare_conduit'],rates['cobble_with_stone_full'])
        self.assertGreater(rates['one_extraction_upgrade'],rates['cobble_with_stone_full'])
        a=p['extract'][-1]
        b=p['bypass']
        for outlet,target,face,item,offset in [(a,m['at'],'south',1,[0,0,1]),(b,m['drawers'][0]['at'],'east',0,[1,0,0])]:
            self.assertEqual(outlet['face'],face)
            self.assertEqual(outlet['item'],m['drawers'][item]['item'])
            self.assertIn(outlet['at'],p['item_conduits'])
            self.assertEqual([i+j for i,j in zip(outlet['at'],offset)],target)
        self.assertEqual(b['portal_target'],4*9**5)
        self.assertGreaterEqual(m['drawers'][0]['capacity'],b['portal_target'])
