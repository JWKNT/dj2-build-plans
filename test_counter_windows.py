import unittest
from collections import Counter
from xml.etree import ElementTree
from test_southeast_arches import base, source
from test_tower_windows import structure


class CounterWindows(unittest.TestCase):
    def test_sill_and_glass(self):
        glass = source('southeast-glass')
        sill = {tuple(r[:3]) for r in source('southeast-guard')['blocks']}
        self.assertEqual(sill, set(map(tuple, glass['existing_guard'])))
        new = {tuple(r[:3]) for r in glass['blocks']}
        empty = set(map(tuple, glass['keep_clear']))
        self.assertEqual((len(new), len(sill), len(empty)), (19, 3, 27))
        self.assertEqual(new | sill | empty, set(map(tuple, source('southeast-arches')['keep_clear'])))
        self.assertEqual(Counter(h for x, h, z in new | sill), {2: 9, 4: 4, 5: 9})
        north = {(x, h, -z) for x, h, z, *_ in source('northeast-glass')['blocks']}
        self.assertEqual(north - {(16, 2, 5), (16, 5, 5)}, new | sill)
        drawing = ElementTree.parse(base / 'southeast-glass.svg').find(".//*[@id='window-courses']")
        self.assertEqual(len(drawing.findall(".//*[@fill='#57d9ef']")), 19)
        self.assertEqual(len(drawing.findall(".//*[@fill='#3199ac']")), 3)

    def test_lane(self):
        lane = source('east-through-lane')
        self.assertEqual([r[:3] for r in lane['blocks']], [[13, 0, s] for s in range(4, 9)])
        self.assertEqual(lane['replace'], 'chisel:tyrian@15')
        self.assertIn(lane['preserve_below'], source('east-counter')['feed']['transport'])
        aisle = {(e, h, s) for e, h, s, light in lane['aisle'] if light >= 8}
        self.assertEqual(len(aisle), 26)
        self.assertIn(tuple(lane['terminal_stand']), aisle)
        self.assertTrue({(e, 1, s) for e in (13, 14) for s in range(3, 8)} <= aisle)
        self.assertIn((13, 1, 8), aisle)

    def test_templates(self):
        for key, name, properties, size in [
            ('southeast-glass', 'chisel:glass', {'variation': '4'}, [8, 4, 10]),
            ('east-through-lane', 'minecraft:concrete', {'color': 'cyan'}, [1, 1, 5]),
        ]:
            plan = source(key)
            doc = structure(base / (key + '.nbt'))
            self.assertEqual(plan['anchor'], source('plan')['anchor'])
            self.assertEqual(doc['palette'], [{'Name': name, 'Properties': properties}])
            self.assertEqual(doc['size'], size)
            self.assertEqual(doc['entities'], [])
            self.assertEqual(doc['blocks'], [
                {'state': 0, 'pos': [v - a for v, a in zip(block, plan['bounds'][0])]}
                for block in plan['blocks']
            ])
