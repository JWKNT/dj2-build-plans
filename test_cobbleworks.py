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
        self.assertEqual(p['servo_face'],'east')
        self.assertEqual(sorted(p['itemduct']),[[-1,0,-1],[-1,0,0],[-1,0,1],[-1,1,0]])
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
            items=[stages[colors.index(c)]for c in m['west_colors']]
            self.assertEqual(items,[d['item']for d in m['drawers']])
            supply.update(items)
        self.assertEqual(supply,set(outputs.values())|{'minecraft:cobblestone@0'})
