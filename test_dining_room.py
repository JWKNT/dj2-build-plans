import json
import unittest
from pathlib import Path


def read(plan, name='plan'):
    return json.loads((Path(__file__).parent / plan / (name + '.json')).read_text())


class DiningRoom(unittest.TestCase):
    def setUp(self):
        self.anchor = read('dining-lanterns')['anchor']
        self.lanterns = {tuple(r[:3]) for r in read('dining-lanterns')['blocks']}

    def test_table_border(self):
        plan = read('dining-inlay')
        self.assertEqual(plan['anchor'], self.anchor)
        floor = {(x, z): c for x, y, z, c, _ in plan['blocks'] if y == -1}
        self.assertEqual(len(floor), 20)
        for x in range(-3, 4):
            for z in range(-2, 3):
                if abs(x) < 3 and abs(z) < 2:
                    self.assertNotIn((x,z), floor)
                else:
                    accent = x in [-3,0,3] and z in [-2,0,2]
                    self.assertEqual(floor[x,z], 'B' if accent else 'A')
        self.assertEqual([plan['palette'][c]['meta'] for c in 'AB'], [6,5])

    def test_pedestals_and_clearance(self):
        plan = read('dining-inlay')
        self.assertEqual(len(plan['blocks']), 27)
        posts = {(-5,0,z) for z in (-4,0,4)} | {(x,0,z) for x in (0,5) for z in (-4,4)}
        self.assertEqual({(x,y,z) for x,y,z,c,_ in plan['blocks'] if c == 'W'}, posts)
        self.assertEqual(plan['palette']['W']['id'], 'divinerpg:workshop_lamp')
        self.assertEqual(len(plan['changes']), 5)
        self.assertEqual({tuple(r[:3]) for r in plan['changes']}, {(-4,2,0)} | {(x,2,z) for x in (0,5) for z in (-3,3)})
        report = read('dining-inlay','lighting')
        self.assertEqual(report['anchor'],self.anchor)
        self.assertEqual(len({tuple(r[:3]) for r in report['survey']}),107)
        for x,y,z,before,after in report['survey']:
            self.assertTrue(8 <= before <= 15 and 8 <= after <= 15)
            self.assertNotIn((x,y,z), posts)
        self.assertTrue(self.lanterns.isdisjoint(tuple(r[:3]) for r in plan['blocks']))

    def test_guard_and_landing(self):
        plan = read('dining-guard')
        route = read('dining-guard', 'clearance')
        self.assertEqual(plan['anchor'],self.anchor)
        self.assertEqual(route['anchor'],self.anchor)
        g = {tuple(r[:3]): r[3] for r in plan['blocks']}
        self.assertEqual(len(g),11)
        end = set(map(tuple,route['keep']))
        self.assertEqual(end,{(-3,6,-7),(5,6,-4)})
        expected = {(-3,6,z) for z in range(-7,-3)} | {(x,6,-4) for x in range(-2,6)} | {(5,6,-3)}
        self.assertEqual(set(g) | end,expected)
        self.assertEqual({p for p,c in g.items() if c=='W'}, {(-2,6,-4),(2,6,-4)})
        self.assertTrue(self.lanterns.isdisjoint(g))
        clear = set(map(tuple,route['clear']))
        self.assertEqual(clear,{(x,6,z) for x in (-5,-4) for z in range(-6,-2)} | {(x,6,-3) for x in range(-3,5)})
        self.assertTrue(clear.isdisjoint(expected))
        self.assertEqual(len(route['walked_light']), len(clear))
        self.assertTrue(all(8 <= level <= 15 for level in route['walked_light']))

    def test_loft_bays(self):
        plan = read('loft-guard')
        self.assertEqual(plan['anchor'], self.anchor)
        run = {tuple(r[:3]):r[3] for r in plan['blocks']}
        self.assertEqual(len(run),23)
        self.assertEqual(''.join(run[x,6,-12] for x in range(-21,-2)), 'DPPWPP' * 3 + 'D')
        self.assertEqual(''.join(run[-3,6,z] for z in range(-11,-7)), 'PPWP')
        guard = read('dining-guard')
        self.assertTrue(set(run).isdisjoint(tuple(r[:3]) for r in guard['blocks']))
        self.assertIn([-3,6,-7], read('dining-guard','clearance')['keep'])
        for code in 'DPW':
            for field in ['id','meta','properties']:
                self.assertEqual(plan['palette'][code][field], guard['palette'][code][field])

    def test_soffit(self):
        trim = read('dining-soffit')
        self.assertEqual(trim['anchor'], self.anchor)
        self.assertEqual(trim['palette']['O']['properties'], {'variant':'oak','half':'top'})
        self.assertEqual(trim['palette']['O']['meta'], 8)
        self.assertEqual(trim['palette']['C']['id'], 'minecraft:hardened_clay')
        self.assertEqual({tuple(r[:4]) for r in trim['blocks']},
                         {(x,-2,z,'O') for x in (2,4) for z in (2,4)} |
                         {(5,-2,1,'C'),(5,-2,2,'C')})

    def test_loft_lighting(self):
        plan = read('loft-guard')
        report = read('loft-guard','lighting')
        self.assertEqual(report['anchor'],self.anchor)
        lit = {tuple(row[:3]):row[3:] for row in report['survey']}
        self.assertEqual(len(lit),152)
        self.assertEqual(plan['palette']['T']['properties'],{'facing':'up'})
        cleared = {(x,6,z)for x in (-10,-5)for z in (-11,-7)}
        self.assertEqual({tuple(row[:3])for row in plan['changes']},cleared)
        drawing = (Path(__file__).parent / 'loft-guard' / 'layer-6.svg').read_text()
        self.assertEqual(drawing.count('>×</text>'),len(cleared))
        for q in cleared:
            self.assertEqual(lit[q][0],14)
        for x,y,z,c,_ in plan['blocks']:
            self.assertNotIn((x,y,z),lit)
            self.assertIn((x,y+1,z),lit)
        for before,minimum,after in lit.values():
            self.assertTrue(8 <= before <= 15)
            self.assertTrue(8 <= minimum <= after <= 15)
