"""Check both bottle paths against the Java structures and the installed drawer bank."""
import unittest
from test_service_hatch import SITE, read
from test_tower_windows import structure


class BottleReturn(unittest.TestCase):
    def setUp(self):
        self.machine = read('ninefold-equipment.json')
        self.xp = self.machine['settings']['xp']
        self.plan = read(self.xp['empty_return'])
        self.route = {tuple(r[:3]): r[3] for r in self.plan['blocks']}

    def test_path(self):
        p = self.plan
        self.assertEqual(p['anchor'], self.machine['anchor'])
        self.assertEqual(p['axes'], self.machine['axes'])
        path = [(76, -121, 15)] + [(76, -122, z) for z in range(15, 22)]
        self.assertEqual(set(path), {q for q, code in self.route.items() if code == 'I'})
        self.assertEqual(p['servo']['at'], list(path[0]))
        self.assertEqual(p['servo']['side'], 'east')
        self.assertEqual(p['source']['drawer'], [77, -121, 15])
        self.assertEqual(p['destination'], dict(bottler=[76, -122, 22], side='north'))
        output = self.xp['bottle_export']
        for q in path:
            for end in (output['servo'], output['outlet'], output['chest'], output['drawer']):
                self.assertGreater(sum(abs(a-b) for a, b in zip(q, end)), 1)
        occupied = {tuple(b[:3]) for b in self.machine['blocks'] + self.machine['clearance']}
        self.assertTrue(occupied.isdisjoint(self.route))

    def test_ports(self):
        p = self.plan
        bank = self.machine['settings']['drawer_bank']
        slots = next(row for x, y, z, row in bank['templates'] if [x,y,z] == p['source']['drawer'])
        key = slots[p['source']['slot']]
        self.assertEqual(key, 'minecraft:glass_bottle@0')
        self.assertEqual(p['servo']['allow'], [key])
        self.assertEqual(p['servo']['allow'], self.xp['bottle_export']['deny'])
        self.assertEqual(p['servo']['redstone'], 'ignored')
        self.assertEqual(self.xp['bottler'], dict(at=p['destination']['bottler'],
            auto_pull_bottles=['north', 'east'], auto_eject_filled='east', fluid_input='west'))
        self.assertEqual(p['test'], dict(drawer=[0,1,0], input=[15,16], reserve=[64,64],
                                        other_drawer_slots_unchanged=True))

    def test_structure(self):
        p = self.plan
        nbt = structure(SITE / 'bottle-return.nbt')
        self.assertEqual(len(nbt['blocks']), len(self.route))
        self.assertEqual(len(self.route), 22)
        self.assertEqual(nbt['entities'], [])
        self.assertEqual(nbt['size'], [3, 3, 9])
        for block in nbt['blocks']:
            q = tuple(a+b for a,b in zip(block['pos'], p['bounds'][0]))
            code = self.route[q]
            self.assertEqual(nbt['palette'][block['state']],
                dict(Name=p['palette'][code].split('@')[0], Properties=p['properties'][code]))
