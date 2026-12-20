"""Ensure the service ladder fits within the east gallery stair core."""
import gzip
import json
from pathlib import Path
import unittest

SITE = Path(__file__).parent / 'east-machine-gallery'


def read(name):
    return json.loads((SITE / name).read_text())


class ServiceHatch(unittest.TestCase):
    def test_access(self):
        depths = read('depths.json')
        deck = read('plan.json')
        hatch = read(depths['access'])
        self.assertEqual(deck['anchor'], hatch['anchor'])
        self.assertEqual(depths['axes'], hatch['axes'])
        shell = {tuple(r[:3]): r[3] for r in deck['blocks']}
        new = {tuple(r[:3]): r[3] for r in hatch['blocks']}
        self.assertEqual(len(new), len(hatch['blocks']))
        self.assertEqual(len(new), 60)
        self.assertEqual([[*q, shell[q]] for q in new if q in shell], hatch['remove'])
        self.assertEqual(hatch['remove'], [[80, 0, 9, 'S']])
        self.assertTrue(set(new).isdisjoint(tuple(r[:3]) for r in depths['treads']))
        self.assertEqual(shell[80, 0, 8], 'L')
        self.assertEqual(new[80, 1, 9], 'H')
        self.assertEqual(hatch['properties']['H'], dict(facing='east', half='bottom', open='false'))
        self.assertEqual({q for q, k in new.items() if k == 'R'},
                         {(80, h, 9) for h in range(-34, 1)})
        self.assertEqual({q for q, k in new.items() if k == 'L'},
                         {(80, 4, 7), (80, 4, 9), (79, 4, 8), (81, 4, 8)})
        raw = gzip.decompress((SITE / 'hatch.nbt').read_bytes())
        for code in set(new.values()):
            self.assertIn(hatch['palette'][code].split('@')[0].encode(), raw)

    def test_hillside(self):
        depth = read('depths.json')
        arch = read(depth['hillside'])
        ladder = read(depth['access'])
        self.assertEqual(arch['anchor'], ladder['anchor'])
        self.assertEqual(arch['axes'], ladder['axes'])
        built = {tuple(row[:3]): row[3] for row in arch['blocks']}
        opening = set(map(tuple, arch['keep_clear']))
        self.assertEqual(len(built), 15)
        self.assertEqual(len(opening), 9)
        self.assertTrue(opening.isdisjoint(built))
        self.assertEqual({q for q, k in built.items() if k == 'L'},
                         {(79, -35, 10), (81, -35, 10), (80, -31, 10)})
        reserved = set(built) | opening
        self.assertTrue(reserved.isdisjoint(tuple(row[:3]) for row in ladder['blocks']))
        for x, y, z, _ in depth['treads']:
            self.assertTrue(reserved.isdisjoint((x, y + h, z) for h in range(4)))
        self.assertIn([78, -30, 10, None], depth['treads'])
        raw = gzip.decompress((SITE / 'hillside.nbt').read_bytes())
        for k in set(built.values()):
            self.assertIn(arch['palette'][k].split('@')[0].encode(), raw)

    def test_pilot(self):
        depth = read('depths.json')
        ladder = read(depth['access'])
        arch = read(depth['hillside'])
        pilot = read(depth['pilot'])
        self.assertEqual(pilot['anchor'], ladder['anchor'])
        self.assertEqual(pilot['axes'], ladder['axes'])
        low = pilot['bounds'][0][1]
        cells = {tuple(r[:3]): r[3] for r in pilot['blocks']}
        self.assertEqual(len(cells), len(pilot['blocks']))
        self.assertEqual({p for p, key in cells.items() if key == 'R'},
                         {(80, h, 9) for h in range(low, -34)})
        self.assertIn([80, -34, 9, 'R', 'rope'], ladder['blocks'])
        self.assertEqual(pilot['backing'], [[80, low, 8], [80, -35, 8]])
        self.assertEqual(pilot['properties']['R']['facing'], 'south')
        backing = {(80, h, 8) for h in (-84, -83, -82, -108, -107) if h >= low}
        lining = {(x, y, z) for y in (-111, -112, -113)
                  for x, z in [(79, 9), (80, 10)]} | {(81, -113, 9)}
        self.assertEqual({p for p, k in cells.items() if k == 'E'}, backing | lining)
        self.assertEqual(len(lining), pilot['verified']['lined'])
        self.assertEqual(cells[81, -112, 9], 'L')
        self.assertEqual(low, -122)
        self.assertEqual(pilot['verified']['ladders'], 88)
        if backing:
            self.assertEqual(pilot['verified']['reinforced'], len(backing))
            self.assertEqual(pilot['palette']['E'], ladder['palette']['E'])
            self.assertEqual(pilot['properties']['E'], ladder['properties']['E'])
        for x, y, z in cells:
            for a, b, c in zip(pilot['bounds'][0], (x, y, z), pilot['bounds'][1]):
                self.assertLessEqual(a, b)
                self.assertLessEqual(b, c)
        lights = [p for p, k in cells.items() if k == 'L']
        self.assertTrue(all(x == 81 and z == 9 for x, _, z in lights))
        self.assertEqual(len(lights), pilot['verified']['lights'])
        self.assertGreaterEqual(pilot['verified']['light_on_rungs'][0], 8)
        swaps = [r for r in depth['treads'] if tuple(r[:3]) in cells]
        self.assertEqual(swaps, [[80, -111, 10, 'east']])
        self.assertEqual(depth['replace_after_enclosing'], swaps)
        self.assertEqual(pilot['temporary'], [[80, -111, 10, 'E']])
        self.assertEqual(cells[80, -111, 10], 'E')
        for x, y, z, _ in depth['treads']:
            for dy in range(1, 4):
                self.assertNotIn((x, y + dy, z), cells)
        for section in (arch['blocks'], ladder['blocks']):
            self.assertTrue(set(cells).isdisjoint(tuple(r[:3]) for r in section))
        raw = gzip.decompress((SITE / 'pilot.nbt').read_bytes())
        for k in set(cells.values()):
            self.assertIn(pilot['palette'][k].split('@')[0].encode(), raw)

    def test_lower_passage(self):
        deep = read('depths.json')
        strip = read(deep['passage'])
        self.assertEqual(strip['anchor'], deep['anchor'])
        self.assertEqual(strip['axes'], deep['axes'])
        cells = {tuple(row[:3]): row[3] for row in strip['blocks']}
        self.assertEqual(len(strip['blocks']), 13)
        self.assertEqual(cells, {(80, -123, z): ('L' if z in (12, 16, 20, 22) else 'E')
                                 for z in range(11, 24)})
        self.assertEqual(set(map(tuple, strip['keep_clear'])),
                         {(80, h, z) for z in range(10, 24) for h in (-122, -121, -120)
                          if z not in (21, 23)})
        self.assertEqual(len(strip['walk_light']), 14)
        self.assertGreaterEqual(min(strip['walk_light']), 8)
        reserved = set(cells) | set(map(tuple, strip['keep_clear']))
        for section in (deep['treads'], read(deep['pilot'])['blocks']):
            self.assertTrue(reserved.isdisjoint(tuple(row[:3]) for row in section))
        self.assertEqual(max(z for x, y, z in reserved) + 1, deep['chamber']['shell'][0][2])
        raw = gzip.decompress((SITE / 'passage.nbt').read_bytes())
        for k in set(cells.values()):
            self.assertIn(strip['palette'][k].split('@')[0].encode(), raw)

    def test_landing(self):
        deep = read('depths.json')
        landing = read(deep['landing_trim'])
        strip = read(deep['passage'])
        self.assertEqual(landing['anchor'], deep['anchor'])
        self.assertEqual(landing['axes'], deep['axes'])
        trim = {tuple(row[:3]): row[3] for row in landing['blocks']}
        gaps = set(map(tuple, landing['keep_clear']))
        self.assertEqual(len(trim), 30)
        self.assertEqual(len(landing['blocks']), 30)
        self.assertTrue(gaps.isdisjoint(trim))
        self.assertEqual(gaps, {(x, h, 11) for x in range(79, 82) for h in range(-122, -118)}
                         | {(x, h, 12) for x in range(79, 82) for h in range(-122, -119)})
        self.assertEqual({p for p, k in trim.items() if k == 'L'},
                         {(79, -118, 11), (81, -118, 11), (80, -119, 12),
                          (78, -121, 11), (82, -121, 11),
                          (78, -121, 12), (82, -121, 12)})
        for x in (78, 82):
            self.assertEqual(''.join(trim[x, h, 11] for h in range(-122, -118)), 'ELSB')
        for x, h, z in trim:
            self.assertEqual(trim[x, h, z], trim[160-x, h, z])
        for key in ('pilot', 'passage'):
            self.assertTrue((gaps | set(trim)).isdisjoint(tuple(r[:3]) for r in read(deep[key])['blocks']))
        for x, h, z, _ in deep['treads']:
            self.assertTrue((gaps | set(trim)).isdisjoint((x, h + i, z) for i in range(4)))
        self.assertEqual({tuple(r[:3]) for r in landing['walk_light']}, {q for q in gaps if q[1] == -122})
        floor = set(trim) | {tuple(r[:3]) for r in strip['blocks']}
        for x, h, z, light in landing['walk_light']:
            self.assertIn(light, (13, 14))
            self.assertIn((x, h-1, z), floor)
        raw = gzip.decompress((SITE / 'landing.nbt').read_bytes())
        for k in set(trim.values()):
            self.assertIn(landing['palette'][k].split('@')[0].encode(), raw)

    def test_gallery_floor(self):
        deep = read('depths.json')
        border = read(deep['borders'])
        strip = read(deep['passage'])
        self.assertEqual(border['anchor'], strip['anchor'])
        self.assertEqual(border['axes'], strip['axes'])
        self.assertEqual(border['bounds'], [[78, -123, 13], [82, -123, 20]])
        floor = {tuple(r[:3]): r[3] for r in border['blocks']}
        self.assertEqual(len(border['blocks']), 32)
        self.assertEqual(len(floor), 32)
        for z in range(13, 21):
            for sign in (-1, 1):
                self.assertEqual(floor[80+sign, -123, z], 'B' if z in (16, 20) else 'S')
                self.assertEqual(floor[80+2*sign, -123, z], 'L' if z in (14, 18) else 'B')
        opening = {(x, y, z) for x, _, z in floor for y in range(-122, -119)}
        self.assertEqual(set(map(tuple, border['keep_clear'])), opening)
        for section in (strip, read(deep['landing_trim']), read(deep['pilot'])):
            self.assertTrue((opening | set(floor)).isdisjoint(tuple(r[:3]) for r in section['blocks']))
        self.assertTrue(opening.isdisjoint(tuple(r) for r in strip['keep_clear']))
        lit = {tuple(r[:3]): r[3] for r in border['walk_light']}
        self.assertEqual(set(lit), {(x, -122, z) for x in range(78, 83) for z in range(13, 21)})
        self.assertGreaterEqual(min(lit.values()), 8)
        hatch = read(deep['access'])
        raw = gzip.decompress((SITE / 'borders.nbt').read_bytes())
        for k in set(floor.values()):
            self.assertEqual(border['palette'][k], hatch['palette'][k])
            self.assertEqual(border['properties'][k], hatch['properties'][k])
            self.assertIn(border['palette'][k].split('@')[0].encode(), raw)

    def test_ceramic_vault(self):
        deep = read('depths.json')
        vault = read(deep['vault'])
        self.assertEqual(vault['anchor'], deep['anchor'])
        self.assertEqual(vault['axes'], deep['axes'])
        self.assertEqual(vault['bounds'], [[78, -119, 13], [82, -117, 20]])
        self.assertEqual(vault['palette']['W'], 'atum:ceramic_white@0')
        self.assertEqual(vault['properties']['W'], {})
        expected = {}
        voids = set()
        heights = ['34543', '34543', '45554', '55555']
        bands = ['BWSWB', 'SWLWS', 'WWSWW', 'WLBLW']
        for z in range(13, 21):
            row = min(z - 13, 20 - z)
            for x in range(78, 83):
                clear = int(heights[row][x-78])
                self.assertEqual(vault['heights_from_floor'][z-13][x-78], clear + 1)
                cap = -122 + clear
                expected[x, cap, z] = bands[row][x-78]
                voids.update((x, h, z) for h in range(-119, cap))
        self.assertEqual(len(vault['blocks']), 40)
        self.assertEqual({tuple(r[:3]): r[3] for r in vault['blocks']}, expected)
        self.assertEqual(set(map(tuple, vault['keep_clear'])), voids)
        self.assertEqual(len(voids), 52)
        self.assertEqual(deep['gallery']['clear_aisle'], [[78, -122, 13], [82, -120, 20]])
        reserved = set(expected) | voids
        for key in ('passage', 'borders', 'landing_trim', 'pilot'):
            layer = read(deep[key])
            self.assertTrue(reserved.isdisjoint(tuple(r[:3]) for r in layer['blocks']))
            self.assertTrue(reserved.isdisjoint(tuple(r) for r in layer.get('keep_clear', [])))
        self.assertEqual(sum(r[3] == 'L' for r in vault['blocks']), 6)
        raw = gzip.decompress((SITE / 'vault.nbt').read_bytes())
        for key in vault['palette'].values():
            self.assertIn(key.split('@')[0].encode(), raw)

    def test_facing_drawers(self):
        deep = read('depths.json')
        cases = read(deep['cabinets'])
        self.assertEqual(cases['anchor'], deep['anchor'])
        self.assertEqual(cases['axes'], deep['axes'])
        self.assertEqual(cases['bounds'], [[77, -122, 15], [83, -118, 18]])
        front = set()
        pattern = ['BEEB', 'LDDL', 'WDDW', 'SLLS', ' WW ']
        parts = {}
        for x, face, key in ((77, 'east', 'R'), (83, 'west', 'T')):
            self.assertEqual(cases['palette'][key], 'storagedrawers:basicdrawers@2')
            self.assertEqual(cases['properties'][key], dict(facing=face, block='full4', variant='oak'))
            for h, row in enumerate(pattern, -122):
                for z, c in enumerate(row, 15):
                    if c == ' ':
                        continue
                    parts[x, h, z] = key if c == 'D' else c
                    if c == 'D':
                        front.add((x, h, z, face, 4))
        self.assertEqual(len(cases['blocks']), 36)
        self.assertEqual({tuple(r[:3]): r[3] for r in cases['blocks']}, parts)
        self.assertEqual(front, set(map(tuple, cases['drawers'])))
        self.assertEqual(len(front), deep['gallery']['installed_drawers'])
        self.assertEqual(sum(row[4] for row in front), deep['gallery']['installed_compartments'])
        access = {(x, h, z) for x in (78, 82) for h in range(-122, -119) for z in range(15, 19)}
        self.assertEqual(access, set(map(tuple, cases['access'])))
        self.assertTrue(access.issubset(set(map(tuple, read(deep['borders'])['keep_clear']))))
        for layer in ('borders', 'vault', 'passage', 'landing_trim', 'pilot'):
            self.assertTrue((access | set(parts)).isdisjoint(tuple(r[:3]) for r in read(deep[layer])['blocks']))
        raw = gzip.decompress((SITE / 'cabinets.nbt').read_bytes())
        self.assertEqual(raw.count(b'storagedrawers:basicdrawers.4'), 8)
        self.assertEqual(raw.count(b'Drawers'), 8)
        self.assertNotIn(b'ForgeCaps', raw)

    def test_end_panels(self):
        deep = read('depths.json')
        end = read(deep['panels'])
        self.assertEqual(end['anchor'], deep['anchor'])
        self.assertEqual(end['axes'], deep['axes'])
        self.assertEqual(end['bounds'], [[77, -122, 13], [83, -119, 23]])
        cases = read(deep['cabinets'])
        self.assertEqual(set(end['palette']), set('EBSLW'))
        for key in end['palette']:
            self.assertEqual(end['palette'][key], cases['palette'][key])
            self.assertEqual(end['properties'][key], cases['properties'][key])
        expected = {}
        for x in (77, 83):
            for h, row in enumerate(('BSSB', 'SBBS', 'BLLB'), -122):
                for z, code in zip((13, 14, 19, 20), row):
                    expected[x, h, z] = code
        for h, row in enumerate((' E E ', 'BL LB', 'SW WS', ' LSL '), -122):
            for x, code in enumerate(row, 78):
                if code != ' ':
                    expected[x, h, 21] = code
        expected.update({(80, -120, 21): 'S', (80, -120, 23): 'S', (80, -119, 22): 'W'})
        self.assertEqual(len(end['blocks']), 40)
        self.assertEqual({tuple(r[:3]): r[3] for r in end['blocks']}, expected)
        clear = {(80, h, 22) for h in (-122, -121, -120)}
        self.assertEqual(set(map(tuple, end['keep_clear'])), clear)
        self.assertTrue(clear.isdisjoint(expected))
        for key in ('cabinets', 'borders', 'passage', 'vault', 'landing_trim', 'pilot'):
            layer = read(deep[key])
            self.assertTrue((clear | set(expected)).isdisjoint(tuple(r[:3]) for r in layer['blocks']))
            self.assertTrue(set(expected).isdisjoint(tuple(r) for r in layer.get('keep_clear', [])))
        raw = gzip.decompress((SITE / 'panels.nbt').read_bytes())
        for key in end['palette'].values():
            self.assertIn(key.split('@')[0].encode(), raw)

    def test_vestibule(self):
        deep = read('depths.json')
        doors = read(deep['doors'])
        path = read(deep['passage'])
        panels = read(deep['panels'])
        for name in ('axes', 'anchor'):
            self.assertEqual(doors[name], deep[name])
        self.assertEqual(doors['bounds'], [[80, -122, 21], [80, -121, 23]])
        self.assertEqual(len(doors['blocks']), 4)
        steps = {tuple(r[:3]): r[3] for r in doors['blocks']}
        self.assertEqual(set(steps), {(80, h, z) for h in (-122, -121) for z in (21, 23)})
        floor = {tuple(r[:3]): r[3] for r in path['blocks']}
        wall = {tuple(r[:3]): r[3] for r in panels['blocks']}
        self.assertEqual(floor[80, -123, 22], 'L')
        self.assertEqual(doors['keep_clear'], panels['keep_clear'])
        for z in (21, 23):
            self.assertEqual(floor[80, -123, z], 'E')
            self.assertEqual(wall[80, -120, z], 'S')
            for h, half in ((-122, 'lower'), (-121, 'upper')):
                code = steps[80, h, z]
                self.assertEqual(doors['palette'][code].split('@')[0], 'minecraft:dark_oak_door')
                self.assertEqual(doors['properties'][code], dict(
                    facing='south', half=half, hinge='left', open='false', powered='false'))
        for key in ('panels', 'cabinets', 'borders', 'passage', 'vault', 'landing_trim', 'pilot'):
            layer = read(deep[key])
            self.assertTrue(set(steps).isdisjoint(tuple(r[:3]) for r in layer['blocks']))
            self.assertTrue(set(steps).isdisjoint(tuple(r) for r in layer.get('keep_clear', [])))
        raw = gzip.decompress((SITE / 'doors.nbt').read_bytes())
        for value in (b'minecraft:dark_oak_door', b'south', b'left', b'lower', b'upper'):
            self.assertIn(value, raw)

    def test_spiral_surface(self):
        deep = read('depths.json')
        stair = read(deep['stair'])
        route = deep['treads']
        self.assertEqual(route[0], [80, 0, 6, None])
        self.assertEqual(route[-1], [80, -123, 10, None])
        self.assertEqual(len(route), 173)
        self.assertEqual(len(stair['blocks']), len(route))
        height = 0
        offset = {'north': (0, -1), 'south': (0, 1), 'east': (1, 0), 'west': (-1, 0)}
        for i, (x, y, z, facing) in enumerate(route):
            self.assertEqual(y, height)
            if i:
                a, _, b, _ = route[i-1]
                self.assertEqual(abs(x-a) + abs(z-b), 1)
            row = stair['blocks'][i]
            self.assertEqual(row[:3], [x, y, z])
            if facing:
                # The high edge meets the incoming step. The next block starts one lower.
                self.assertEqual((a-x, b-z), offset[facing])
                nx, _, nz, _ = route[i+1]
                self.assertEqual((x-nx, z-nz), offset[facing])
                self.assertEqual(stair['properties'][row[3]], dict(
                    type='black_granite', half='bottom', facing=facing, shape='straight'))
                height -= 1
            else:
                self.assertIn(row[3], 'BLGRI')
        self.assertEqual(height, -123)
        space = {(x, h+j, z) for x, h, z, _ in route for j in range(4)}
        self.assertEqual(len(space), len(route)*4)
        tin = {(79, -76, 10), (79, -75, 10), (79, -75, 11), (80, -75, 10), (80, -75, 11)}
        self.assertEqual(set(map(tuple, stair["tin_to_retain"])), tin)
        footings = {(x, y-1, z) for x, y, z, facing in route if facing}
        self.assertTrue(tin.isdisjoint(space | footings))
        self.assertEqual(stair["bounds"], [[78, -123, 6], [82, 0, 12]])
        self.assertEqual([r[3] for r in stair["blocks"][103:111]], list("BNLEEBBL"))
        self.assertEqual(route[105], [81, -75, 12, None])
        self.assertEqual(route[110], [78, -77, 10, None])
        self.assertEqual(stair['keep_clear'],
                         [[x, h+j, z] for x, h, z, _ in route for j in range(1, 4)])
        cuts = [r[:4] for r in read('plan.json')['blocks']
                if tuple(r[:3]) in space and r[:3] != route[0][:3]]
        self.assertEqual(len(cuts), 5)
        self.assertEqual(cuts, stair['remove_from_deck'])
        self.assertEqual(stair['replace_after_enclosing'], deep['replace_after_enclosing'])
        self.assertTrue(space.isdisjoint(tuple(r[:3]) for r in read(deep['access'])['blocks']))
        self.assertEqual([r[3] for r in stair['blocks'] if r[4] == 'preserve'], ['B', 'I', 'R', 'G'])
        for code, n in [('B', 24), ('L', 22)]:
            self.assertEqual(sum(r[3] == code and r[4] == 'landing' for r in stair['blocks']), n)
            self.assertEqual(stair['inventory'][stair['palette'][code]], n)
        raw = gzip.decompress((SITE / 'spiral.nbt').read_bytes())
        for name in stair['palette'].values():
            self.assertIn(name.split('@')[0].encode(), raw)

    def test_hillside_crossing(self):
        deep = read('depths.json')
        part = read(deep['stair_crossing'])
        spiral = read(deep['stair'])
        built = {tuple(r[:3]): r[3] for r in part['blocks']}
        self.assertEqual(len(built), len(part['blocks']))
        self.assertEqual(len(built), 17)
        walk = {tuple(r[:3]): r[3] for r in spiral['blocks']}
        surface = {p: c for p, c in built.items() if p in walk}
        self.assertEqual(surface, {(78, -30, 10): 'L', (79, -29, 10): 'E', (80, -29, 10): 'B',
                                   (81, -28, 10): 'E', (82, -28, 10): 'B'})
        for p, c in surface.items():
            self.assertEqual(walk[p], c)
            self.assertEqual(part['properties'][c], spiral['properties'][c])
            self.assertEqual(part['palette'][c], spiral['palette'][c])
        self.assertEqual({(x, h-1, z) for x, h, z, l in part['walk_light']}, set(surface))
        self.assertEqual(len(part['walk_light']), 5)
        self.assertTrue(all(13 <= r[3] <= 14 for r in part['walk_light']))
        for x, base in [(79, -30), (81, -29)]:
            self.assertEqual([built[x, base+j, 9] for j in range(3)], ['S', 'B', 'L'])
        self.assertTrue(set(built).isdisjoint(map(tuple, spiral['keep_clear'])))
        rope = {tuple(r[:3]) for r in read(deep['access'])['blocks'] if r[3] == 'R'}
        self.assertTrue(set(map(tuple, part['keep_clear'])) <= rope)
        self.assertTrue(set(built).isdisjoint(rope))
        arch = read(deep['hillside'])
        support = {tuple(r[:3]) for r in arch['blocks']} | set(built)
        self.assertTrue(all((x, y-1, z) in support for x, y, z in built if z == 10))
        raw = gzip.decompress((SITE / 'crossing.nbt').read_bytes())
        for name in part['palette'].values():
            self.assertIn(name.split('@')[0].encode(), raw)

    def test_south_windows(self):
        deep = read('depths.json')
        wall = read(deep['south_windows'])
        perch = read(deep['perch'])
        built = {tuple(r[:3]): r[3] for r in wall['blocks']}
        self.assertEqual(len(wall['blocks']), 210)
        self.assertEqual(set(built), {(x, y, 11) for x in range(77, 84) for y in range(-30, 0)})
        for (x, y, z), code in built.items():
            self.assertEqual(built[160-x, y, z], code)
        for code, count in zip("GBSL", (108, 58, 35, 9)):
            self.assertEqual(list(built.values()).count(code), count)
            self.assertEqual(wall['inventory'][wall['palette'][code]], count)
        for layer, count, name in [(wall, 9, 'windows'), (perch, 2, 'perch')]:
            self.assertEqual(layer['anchor'], deep['anchor'])
            self.assertEqual(len(layer['lamps']), count)
            self.assertEqual(layer['lamps'], [[x, y, z, 15] for x, y, z, c, _ in layer['blocks'] if c == 'L'])
            raw = gzip.decompress((SITE / (name+'.nbt')).read_bytes())
            for value in layer['palette'].values():
                self.assertIn(value.split('@')[0].encode(), raw)
        stair = read(deep['stair'])
        space = {tuple(row[:3]) for row in stair['blocks'] + stair['keep_clear']}
        porch = {tuple(r[:3]) for r in perch['blocks']}
        self.assertEqual(len(porch), 9)
        self.assertTrue(porch.isdisjoint(built))
        self.assertTrue(space.isdisjoint(set(built) | porch))
        for x, h, z, c, part in read(deep['stair_crossing'])['blocks']:
            if part == 'walk':
                for dy in range(1, 4):
                    self.assertIn((x, h+dy, z+1), built)

    def test_east_windows(self):
        from collections import Counter
        import xml.etree.ElementTree as xml
        deep = read('depths.json')
        east, south = (read(deep[k]) for k in ('east_windows', 'south_windows'))
        self.assertEqual(east['anchor'], south['anchor'])
        self.assertEqual(east['axes'], south['axes'])
        self.assertEqual(east['palette'], south['palette'])
        self.assertEqual(east['properties'], south['properties'])
        self.assertEqual(east['bounds'], [[83, -30, 5], [83, -1, 10]])
        cells = {(x, h, z): c for x, h, z, c, _ in east['blocks']}
        expected = {(83, h, x-72): c for x, h, z, c, _ in south['blocks'] if x < 83}
        self.assertEqual(cells, expected)
        self.assertEqual(len(east['blocks']), 180)
        self.assertEqual(Counter(cells.values()), dict(G=108, B=39, S=27, L=6))
        self.assertEqual(east['inventory'], Counter(east['palette'][k] for k in cells.values()))
        stair = read(deep['stair'])
        space = {tuple(row[:3]) for row in stair['blocks'] + stair['keep_clear']}
        for x, h, z, *_ in stair['blocks']:
            space.update((x, h+i, z) for i in range(1, 4))
        self.assertTrue(space.isdisjoint(cells))
        self.assertTrue(set(cells).isdisjoint(tuple(r[:3]) for r in south['blocks']))
        self.assertEqual(east['lamps'], [[*p, 15] for p, c in cells.items() if c == 'L']
                         if east['status'].startswith('Installed') else [])
        raw = gzip.decompress((SITE / 'east-windows.nbt').read_bytes())
        for name in east['palette'].values():
            self.assertIn(name.split('@')[0].encode(), raw)
        root = xml.parse(SITE / 'window-elevations.svg').getroot()
        self.assertEqual(len(root.findall(".//{*}rect[@width='19']")), 390)
