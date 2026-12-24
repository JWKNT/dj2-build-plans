from collections import Counter
import json
from pathlib import Path
import unittest

from test_tower_windows import structure


class PavilionPath(unittest.TestCase):
    root = Path(__file__).parent / 'east-machine-gallery'

    def read(self, name):
        return json.loads((self.root / (name + '.json')).read_text())

    def test_turn_and_service_clearance(self):
        path = self.read('pavilion-path')
        foot = self.read('tower-foot')
        self.assertEqual(path['anchor'], foot['anchor'])
        walk = path['blocks']
        self.assertEqual(Counter(b[3] for b in walk), dict(B=23, N=1, S=2, A=5))
        self.assertEqual(walk[0][:3], [80, -35, 11])
        self.assertEqual(walk[-1][:3], [73, -34, 34])
        for a, b in zip(walk, walk[1:]):
            self.assertEqual(abs(a[0]-b[0])+abs(a[2]-b[2]), 1)
            if a[1] > b[1]:
                self.assertEqual((a[1]-b[1], a[3]), (1, 'N'))
            if a[1] < b[1]:
                self.assertEqual((b[1]-a[1], b[3]), (1, 'S'))
        self.assertEqual([i for i, v in enumerate(walk) if v[3]=='A'], [5, 11, 17, 22, 27])
        corridor = {(x, h+n, z) for x, h, z, *_ in walk for n in range(4)}
        solid = {tuple(b[:3]): b[3] for b in foot['blocks']}
        self.assertEqual(Counter(solid.values()), dict(B=5, D=4))
        self.assertEqual(solid[77,-31,11], 'B')
        self.assertTrue(corridor.isdisjoint(solid))
        cable = {tuple(b['position']): b['removed_covers'] for b in foot['cables']}
        self.assertEqual(set(cable), {(76, h, 11) for h in range(-34, -30)})
        self.assertFalse(set(cable) & (corridor | set(solid)))
        self.assertEqual(Counter(k for d in cable.values() for k in d.values()),
                         {'chisel:tyrian@15':3, 'chisel:tyrian@13':6})
        self.assertTrue(set(cable).issubset(map(tuple, self.read('reliquary-feed')['route'])))
        for key in ('pilot', 'hillside', 'tower-windows', 'spiral', 'landing'):
            plan = self.read(key)
            self.assertEqual(plan['anchor'], foot['anchor'])
            self.assertFalse({tuple(b[:3]) for b in plan['blocks']} & (corridor | set(solid) | set(cable)))

    def test_exact_stair_and_lamp_states(self):
        for name in ('pavilion-path', 'tower-foot', 'summit-approach', 'summit-edges', 'east-frame', 'summit-lights', 'south-lookout', 'landing', 'ninefold-equipment'):
            plan = self.read(name)
            positions = {tuple(b[:3]):b[3] for b in plan['blocks']}
            self.assertEqual(len(positions), len(plan['blocks']))
            obj = structure(self.root / (name + '.nbt'))
            self.assertFalse(obj['entities'])
            low, high = plan['bounds']
            self.assertEqual(obj['size'], [j-i+1 for i,j in zip(low,high)])
            for row in obj['blocks']:
                key = positions.pop(tuple(i+j for i,j in zip(row['pos'],low)))
                state = obj['palette'][row['state']]
                self.assertEqual(state['Name'], plan['palette'][key].split('@')[0])
                self.assertEqual(state['Properties'], plan['properties'][key])
            self.assertFalse(positions)


    def test_summit_approach(self):
        extra = self.read('summit-approach')
        path = self.read(Path(extra['base']).stem)
        self.assertEqual(extra['anchor'], path['anchor'])
        base = {tuple(b[:3]): b[3] for b in path['blocks']}
        paving = {tuple(b[:3]): b[3] for b in extra['blocks']}
        self.assertTrue(set(base).isdisjoint(paving))
        self.assertEqual(Counter(paving.values()), dict(K=31, M=10, B=7, N=1, S=4))
        route = base | paving
        self.assertEqual(len({(x,z) for x,h,z in route}), 84)
        for x in (77,78):
            self.assertEqual(route[x,-35,12], 'N')
        for x in (76,77,78):
            self.assertEqual([route[x,h,z] for h,z in [(-35,31),(-34,32)]], ['S','S'])
        for z in range(13,31):
            band = ''.join(route[x,-36,z] for x in range(76,79))
            self.assertEqual(band, 'MAM' if z in (13,19,25,30) else 'BBB' if z in (16,22,28) else 'KBK')
        for x in range(72,79):
            for z in range(32,35):
                self.assertIn((x,-34,z), route)
        self.assertEqual([route[75,-34,z] for z in (32,33,34)], list('MAM'))
        for k,facing in [('S','south'), ('N','north')]:
            self.assertEqual(extra['properties'][k], dict(facing=facing, type='black_granite',
                                                         shape='straight', half='bottom'))
        self.assertEqual(extra['properties']['K'], {'type':'chalk'})
        space = {(x,h+i,z) for x,h,z in route for i in range(4)}
        foot = self.read('tower-foot')
        self.assertTrue(space.isdisjoint(tuple(b['position']) for b in foot['cables']))
        for name in ('tower-foot', 'hillside', 'tower-windows', 'spiral', 'landing', 'crossing'):
            self.assertTrue(space.isdisjoint(tuple(b[:3]) for b in self.read(name)['blocks']),name)
        from xml.etree import ElementTree
        guide = ElementTree.parse(self.root / 'summit-approach.svg')
        self.assertIn('Summit approach', ''.join(guide.getroot().itertext()))

    def test_summit_edges(self):
        plan = self.read('summit-edges')
        self.assertEqual(plan['anchor'], self.read('pavilion-path')['anchor'])
        self.assertEqual(plan['base'], 'summit-approach.json')
        self.assertEqual(plan['bounds'], [[75, -36, 13], [79, -35, 30]])
        edges = {tuple(b[:3]): b[3] for b in plan['blocks']}
        self.assertEqual(Counter(edges.values()), dict(G=24, H=6, B=6, M=8))
        self.assertEqual(plan['properties']['H'], dict(type='chalk', half='bottom'))
        self.assertEqual(plan['properties']['G'], dict(type='black_granite'))
        self.assertEqual(plan['palette']['H'], 'undergroundbiomes:sedimentary_stone_halfslab@1')
        self.assertEqual(plan['palette']['G'], 'undergroundbiomes:igneous_stone@1')
        for name in ('tower-foot', 'hillside', 'tower-windows', 'spiral', 'landing', 'crossing',
                     'pavilion-path', 'summit-approach'):
            work = self.read(name)
            gap = range(4) if name in ('pavilion-path', 'summit-approach') else [0]
            self.assertTrue(set(edges).isdisjoint((x,h+j,z) for x,h,z,*_ in work['blocks']
                                                   for j in gap), name)
        for z in range(13, 31):
            west = edges[75, -35, z]
            east = edges.get((79, -35, z))
            if z in (13, 19, 25, 30):
                self.assertEqual((west, east), ('M', 'M'))
            elif z in (16, 22, 28):
                self.assertEqual((west, east), ('B', 'B'))
            else:
                self.assertEqual(west, 'G')
                self.assertEqual(east, 'H' if z in (15,17,21,23,27,29) else None)
            if east in ('H', 'B'):
                self.assertEqual(edges[79, -36, z], 'G')
        self.assertEqual({z for x,h,z in edges if h == -36}, set(range(14,24)) | {27,28,29})
        from xml.etree import ElementTree
        drawing = ElementTree.parse(self.root / 'summit-edges.svg')
        self.assertIn('Summit walk edges', ''.join(drawing.getroot().itertext()))

    def test_frame_over_existing_stop(self):
        road = self.read('plan')
        frame = self.read('east-frame')
        self.assertEqual(road['anchor'], frame['anchor'])
        self.assertEqual(frame['bounds'], [[84,2,-4],[84,7,4]])
        placed = {tuple(row[:3]):row[3] for row in road['blocks']}
        grid = {tuple(row[:3]):row[3] for row in frame['blocks']}
        self.assertEqual(Counter(grid.values()), dict(E=14, S=4, B=1, L=3))
        self.assertTrue(set(placed).isdisjoint(grid))
        self.assertEqual(''.join(placed[84,1,z] for z in range(-4,5)), 'LEYEEEYEL')
        for c in 'ESBL':
            p = road['palette'][c]
            self.assertEqual(frame['palette'][c], p['id'] + '@' + str(p['meta']))
            self.assertEqual(frame['properties'][c], p['properties'])
        for z in (-4,4):
            self.assertEqual([grid[84,h,z] for h in range(2,6)], list('SELE'))
        for (x,h,z),c in grid.items():
            self.assertEqual(c, grid[x,h,-z])
            self.assertEqual(x,84)
            self.assertGreaterEqual(h,2)
            if 2 <= h < 5:
                self.assertEqual(abs(z),4)
        self.assertEqual(grid[84,6,0], 'B')
        self.assertEqual(grid[84,7,0], 'L')
        self.assertEqual(placed[83,0,0], 'L')

    def test_south_lookout(self):
        deck = self.read('plan')
        bay = self.read('south-lookout')
        self.assertEqual(bay['anchor'], deck['anchor'])
        self.assertEqual(bay['bounds'], [[76,0,10],[80,4,12]])
        old = {tuple(b[:3]): b[3] for b in deck['blocks']}
        new = {tuple(b[:3]): b[3] for b in bay['blocks']}
        self.assertEqual(Counter(new.values()), dict(E=8, G=12, S=4, B=1))
        self.assertEqual(bay['palette']['G'], 'chisel:glass@4')
        panels = {(x,h,12) for x in (77,78,79) for h in (0,1)}
        self.assertEqual(set(new).intersection(old), panels)
        for q in panels:
            self.assertEqual((old[q], new[q]), ('E','G'))
        for x in (76,80):
            self.assertEqual(old[x,1,12], 'L')
            self.assertEqual(''.join(new[x,h,12] for h in (2,3,4)), 'ESE')
        for z, row in enumerate(('SGGGS','EGGGE','EEBEE'), 10):
            self.assertEqual(''.join(new[x,4,z] for x in range(76,81)), row)
        for name in ('hatch','north-hatch','deck-screen','tower-windows','upper-supports','upper-guards'):
            self.assertTrue(set(new).isdisjoint(tuple(b[:3]) for b in self.read(name)['blocks']), name)

    def test_summit_lighting(self):
        plan = self.read('summit-lights')
        self.assertEqual(plan['anchor'], self.read('pavilion-path')['anchor'])
        self.assertEqual(plan['bounds'], [[74,-37,16],[80,-33,35]])
        lamps = {tuple(b[:3]): b[3] for b in plan['blocks']}
        self.assertEqual(Counter(lamps.values()), dict(L=6, A=1, M=2, B=2, G=1))
        self.assertEqual(plan['palette']['L'], 'chisel:glowstone1@15')
        self.assertEqual(plan['palette']['A'], 'divinerpg:aqua_lamp@0')
        bank = {tuple(b[:3]): b[3] for b in self.read('summit-edges')['blocks']}
        for z in (16, 22, 28):
            self.assertEqual(lamps[74,-35,z], 'L')
            self.assertEqual(lamps[80,-36 if z == 28 else -37,z], 'L')
            for x in (75,79):
                self.assertEqual(bank[x,-35,z], 'B')
        self.assertEqual([lamps[79,-33,z] for z in range(32,36)], list('MABG'))
        self.assertEqual([lamps[x,-33,35] for x in range(77,80)], list('MBG'))
        for name in ('pavilion-path', 'summit-approach', 'summit-edges', 'tower-foot', 'hillside'):
            other = self.read(name)
            self.assertTrue({(x,z) for x,h,z in lamps}.isdisjoint(
                (x,z) for x,h,z,*_ in other['blocks'] if h < -30), name)

    def test_ninefold_port(self):
        layout = self.read('ninefold-equipment')
        self.assertEqual(layout['bounds'], [[73, -122, 21], [84, -119, 33]])
        blocks = {tuple(row[:3]): row[3] for row in layout['blocks']}
        self.assertEqual(len(blocks), len(layout['blocks']))
        self.assertTrue(set(map(tuple, layout['clearance'])).isdisjoint(blocks))
        layer = {(x, z): c for (x, h, z), c in blocks.items() if h == -119}
        self.assertEqual(layer, {(78, 21): 'OT', (78, 22): 'OT', (79, 22): 'CS',
                                 (80, 22): 'I0', (81, 22): 'I0'})
        self.assertEqual(blocks[80, -120, 22], 'H0')
        self.assertEqual(blocks[81, -120, 22], 'B0')
        self.assertEqual(layout['properties']['OT'], {'variant': 'oak'})
        self.assertEqual(layout['palette']['CS'], 'storagedrawers:controllerslave@0')
        self.assertEqual(layout['palette']['I0'], 'thermaldynamics:duct_32@0')
        s = layout['settings']
        self.assertEqual(s['east'], 'items')
        self.assertEqual(s['down'], 'fluid')
        feed = s['sorting']['chest_return']
        self.assertEqual(feed['blocked_port'], [80, -119, 22, 'down'])
        self.assertEqual(feed['servo'], [81, -119, 22])
        self.assertEqual(feed['face'], 'down')
        self.assertEqual(feed['destination'], s['sorting']['slave'])
        self.assertEqual((feed['tier'], feed['redstone']), ('hardened', 'ignored'))
        self.assertEqual((feed['mode'], feed['items']), ('denylist', []))
        self.assertEqual(s['west'], 'buffer tank then XP bottler')
        self.assertEqual({s[f] for f in ('up', 'south', 'north')}, {'off'})
        self.assertEqual(s['pickup_shift'], [0, 0, 3])
        self.assertEqual(s['sorting']['replaces']['panels.json'], [[80, -119, 22]])
        self.assertEqual(s['servo']['mode'], 'allowlist')
        self.assertTrue(s['servo']['exact_nbt'])
        servo = s['servo']
        self.assertFalse(servo['exact_damage'])
        self.assertEqual((servo['tier'], servo['redstone']), ('hardened', 'ignored'))
        self.assertEqual(servo['items'], ['minecraft:' + item for item in (
            'bow', 'stone_sword', 'iron_sword', 'golden_sword', 'iron_shovel', 'golden_boots')])
        self.assertEqual(servo['verified'], dict(slots=6, reopened=True, plain=True,
                         worn=True, named=False, enchanted=False, bone=False))
        self.assertEqual(s['xp']['drain_servo']['redstone'], 'high')
        drawers = s['drawer_bank']
        self.assertEqual((drawers['locked'], drawers['void_upgrades']), (32, 32))
        items = [k for x, h, z, row in drawers['templates'] for k in row if k != '-']
        self.assertEqual(len(set(items)), len(items))
        self.assertEqual(len(items), 51)
        self.assertIn([77, -121, 19, ['minecraft:feather@0', 'minecraft:leather@0', 'minecraft:wool@0', 'divinerpg:corrupted_shards@0']], drawers['templates'])
        self.assertIn([77, -120, 17, ['thermalfoundation:material@2052', 'thermalfoundation:material@770', 'thermalfoundation:material@2050', 'thermalfoundation:material@772']], drawers['templates'])
        self.assertIn([77, -121, 17, ['mysticalagriculture:crafting@0', 'minecraft:torch@0', 'divinerpg:terran_shards@0', 'divinerpg:ender_shards@0']], drawers['templates'])
        self.assertIn([77, -121, 18, ['bewitchment:tongue_of_dog@0', 'minecraft:skull@0', 'bhc:red_heart@0', 'quark:diamond_heart@0']], drawers['templates'])
        self.assertIn([77, -120, 18, ['divinerpg:arlemite_ingot@0', 'divinerpg:realmite_ingot@0', 'divinerpg:rupee_ingot@0', 'minecraft:diamond@0']], drawers['templates'])

    def test_bottle_export(self):
        a = self.read('ninefold-equipment')
        xp = a['settings']['xp']['bottle_export']
        self.assertEqual((xp['side'], xp['redstone']), ('down', 'ignored'))
        self.assertEqual(xp['deny'], ['minecraft:glass_bottle@0'])
        refill = xp['refill']
        self.assertEqual([refill['item']], xp['deny'])
        self.assertEqual(refill['observed_count'], 64)
        self.assertEqual(refill['outer_door'], [80, -122, 21])
        self.assertEqual(refill['keep_closed'], [80, -122, 23])
        self.assertEqual(xp['slot'], 0)
        cells = {tuple(b[:3]): b[3] for b in a['blocks']}
        route = [tuple(xp[k]) for k in ('chest', 'servo', 'outlet', 'drawer')]
        self.assertEqual(route, [(77, -122, 22), (77, -121, 22), (77, -121, 21), (77, -121, 20)])
        self.assertEqual([cells[p] for p in route[:3]], ['B0', 'I0', 'I0'])
        self.assertIn([*route[3], 'EF'], self.read('reliquary')['blocks'])
        expected = ['minecraft:experience_bottle@0', '-', 'minecraft:skull@2', 'enderio:block_enderman_skull@0']
        self.assertIn([*route[3], expected], a['settings']['drawer_bank']['templates'])


class GoldPickFilter(unittest.TestCase):
    def test_pick_branch(self):
        site = Path(__file__).parent / 'east-machine-gallery'
        plan = json.loads((site / 'ninefold-equipment.json').read_text())
        cells = {tuple(row[:3]): row[3] for row in plan['blocks']}
        servo = plan['settings']['pick_servo']
        self.assertEqual(servo['at'], [82, -120, 22])
        x, y, z = servo['at']
        self.assertEqual(servo['source'], [x-1, y, z])
        self.assertEqual(servo['trash'], [x, y-1, z])
        self.assertEqual([cells[tuple(servo[k])] for k in ('source','at','trash')], ['B0','I0','T3'])
        self.assertEqual(servo['allow'], ['minecraft:golden_pickaxe@0'])
        self.assertTrue(servo['exact_damage'] and servo['exact_nbt'])
        self.assertEqual((servo['side'], servo['tier'], servo['redstone']), ('west','basic','ignored'))
        self.assertEqual(servo['verified'], dict(reopened=True, plain=True, worn=False, named=False,
                         enchanted=False, diamond_pick=False, bone=False, gold_ingot=False))
        self.assertEqual(len(plan['settings']['servo']['items']), 6)
