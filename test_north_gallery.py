"""Check that the gallery, both overlays and the landing use matching stone."""
from collections import Counter
import json
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).parent
GALLERY = ROOT / 'hub-drawer-gallery'


def read(p):
    return json.loads(p.read_text(encoding='utf8'))


class NorthGallery(unittest.TestCase):
    def test_palette(self):
        expected = {'A': 'atum:limestone@0',
                    'K': 'undergroundbiomes:igneous_stone@1',
                    'L': 'chisel:glowstone1@15'}
        for folder in (GALLERY, ROOT / 'aster-north-landing'):
            plan = read(folder / 'plan.json')
            counts = Counter(row[3] for row in plan['blocks'])
            for code, key in expected.items():
                entry = plan['palette'][code]
                self.assertEqual(f"{entry['id']}@{entry['meta']}", key)
                self.assertEqual(entry['count'], counts[code])
        star = read(GALLERY / 'north-star.json')
        for code, key in expected.items():
            self.assertEqual(star['palette'][code], key)
        self.assertEqual(star['panel']['upper_left'], [-1,5,-33])
        self.assertEqual({r[2] for r in star['frame']}, {-34})
        self.assertEqual(Counter(row[3] for row in star['frame']), {'K': 9, 'A': 4})
        self.assertEqual(star['panel']['counts'], {'C': 260, 'L': 128})
        for code, n in star['panel']['counts'].items():
            self.assertEqual(''.join(star['panel']['rows']).count(code), n)

    def test_third_pair(self):
        data = read(GALLERY / 'storage.json')
        installed = {tuple(q) for q in data['installed_drawers']}
        self.assertEqual(len(installed), data['locks']['blocks'])
        self.assertEqual(len(installed) * 4, data['locks']['compartments'])
        self.assertEqual(set(data['locks']['attributes']), {'LOCK_EMPTY', 'LOCK_POPULATED'})
        for name, side, front in [('west 3', -1, 'east'), ('east 3', 1, 'west')]:
            bank = next(b for b in data['banks'] if b['bay'] == name)
            self.assertIn(name, data['locks']['banks'])
            self.assertEqual(bank['front'], front)
            expected = {(4*side, y, -n) for y in range(1, 5) for n in range(30, 34)}
            self.assertEqual({tuple(q) for q in bank['drawers']}, expected)
            self.assertTrue(expected <= installed)
            self.assertEqual(bank['trim']['positions'], [[5*side, 3, -n] for n in range(28, 31)])
            self.assertEqual(bank['samples']['at'], [4*side, 1, -30])
            self.assertEqual(len(set(bank['samples']['front_view'].values())), 4)
            self.assertEqual(set(bank['omit']), {'controller', 'bus', 'cable_drop'})

    def test_bulk_storage(self):
        banks = read(GALLERY / 'storage.json')['banks']
        west = next(b for b in banks if b['bay'] == 'west 3')
        old, new = west['bulk_storage']
        self.assertEqual(old['front_view'], west['samples']['front_view'])
        self.assertEqual(new['front_view'], {
            'top_left': 'minecraft:netherrack@0', 'top_right': 'minecraft:end_stone@0',
            'bottom_left': 'minecraft:soul_sand@0', 'bottom_right': 'minecraft:nether_brick@0',
        })
        for row, depth in [(old, 30), (new, 31)]:
            self.assertEqual(row['at'], [-4, 1, -depth])
            self.assertIn(row['at'], west['drawers'])
            self.assertEqual(row['upgrade'], 'storagedrawers:upgrade_storage@1')
            self.assertEqual(row['capacity_per_slot'], 6144 if depth == 30 else 2048)
            self.assertEqual(row.get('additional_upgrade'), 'storagedrawers:upgrade_storage@2' if depth == 30 else None)
            self.assertFalse(row['void'])
        self.assertEqual(len({k for row in (old, new) for k in row['front_view'].values()}), 8)

    def test_entry_timber(self):
        west = next(b for b in read(GALLERY / 'storage.json')['banks'] if b['bay'] == 'west 1')
        timber, = [c for c in west['sorted'] if c['title'] == 'Timber']
        self.assertEqual(timber['at'], [-4, 4, -22])
        self.assertIn(timber['at'], west['drawers'])
        self.assertEqual(timber['front_view'], {
            'top_left': 'minecraft:log@2', 'top_right': 'minecraft:log@3',
            'bottom_left': 'minecraft:log@1', 'bottom_right': 'minecraft:log2@1',
        })
        self.assertEqual(timber['storage_III'], 2)
        self.assertEqual(timber['capacity_per_slot'], 512 * 8 * timber['storage_III'])
        self.assertFalse(timber['void'])
        tree = ET.parse(GALLERY / 'first-bay.svg')
        labels = [n.text for n in tree.findall('.//{*}text')]
        for caption in ('Birch', 'Spruce', 'Jungle', 'Dark oak', '8,192 per slot'):
            self.assertEqual(labels.count(caption), 1)
        for key in 'ABCD':
            self.assertEqual(labels.count(key), 2)

    def test_glass(self):
        west = next(b for b in read(GALLERY / 'storage.json')['banks'] if b['bay'] == 'west 1')
        cabinet, = [c for c in west['sorted'] if c['title'] == 'Glazing']
        self.assertEqual(cabinet['at'], [-4, 3, -20])
        self.assertIn(cabinet['at'], west['drawers'])
        self.assertFalse(cabinet['void'])
        self.assertEqual(cabinet['storage_III'], 1)
        self.assertEqual(cabinet['capacity_per_slot'], 4096)
        self.assertEqual(cabinet['front_view'], {
            'top_left': 'minecraft:glass@0', 'bottom_left': 'chisel:glass@9',
            'top_right': 'thermalfoundation:glass@3', 'bottom_right': 'chisel:glass@4',
        })
        labels = [n.text for n in ET.parse(GALLERY / 'first-bay.svg').findall('.//{*}text')]
        self.assertEqual(labels.count('E'), 2)
        for name in ['Plain glass', 'Light Glass', 'Hardened Glass', 'Steel Glass']:
            self.assertEqual(labels.count(name), 1)

    def test_entry_materials(self):
        banks = read(GALLERY / 'storage.json')['banks']
        east = next(b for b in banks if b['bay'] == 'east 1')
        sorted_rows = east['sorted']
        self.assertEqual([row['at'] for row in sorted_rows], [[4,1,-20], [4,1,-21], [4,2,-23], [4,3,-20], [4,1,-23], [4,3,-22],
            [4,3,-23], [4,4,-23], [4,3,-21], [4,4,-21], [4,4,-20], [4,4,-22]])
        raw, stone, rods, powders, tiles, processors = [row['front_view'] for row in sorted_rows[:6]]
        self.assertEqual(powders, {
            'top_left': 'appliedenergistics2:material@5', 'bottom_left': 'minecraft:gunpowder@0',
            'top_right': 'thermalfoundation:material@2049', 'bottom_right': 'thermalfoundation:material@771',
        })
        self.assertEqual(len({k for row in sorted_rows for k in row["front_view"].values()}), 48)
        for row, capacity in zip(sorted_rows, (4096, 6144, 512, 4096, 512, 512) + (512,) * 6):
            self.assertIn(row['at'], east['drawers'])
            self.assertFalse(row['void'])
            self.assertEqual(capacity, row['capacity_per_slot'])
            multiplier = row['storage_II'] * 4 + row.get('storage_III', 0) * 8
            self.assertEqual(capacity, 512 * max(1, multiplier))
        labels = [n.text for n in ET.parse(GALLERY / 'first-bay.svg').findall('.//{*}text')]
        self.assertEqual(labels.count('6,144 per slot'), 1)
        self.assertEqual(labels.count('F'), 2)
        self.assertEqual(labels.count('4,096 per slot'), 3)
        self.assertEqual(sorted_rows[3]['storage_III'], 1)
        order = ['top_left', 'bottom_left', 'top_right', 'bottom_right']
        self.assertEqual([tiles[k] for k in order], [
            'chisel:granite@7','chisel:diorite@7','chisel:andesite@7','chisel:cobblestone@7'])
        west = next(b for b in banks if b['bay'] == 'west 1')
        oak, = [c for c in west['sorted'] if c['title'] == 'Oak']
        self.assertEqual(oak['at'], [-4,4,-20])
        self.assertEqual(oak['capacity_per_slot'], 512)
        self.assertFalse(oak['void'])
        self.assertEqual([oak['front_view'][k] for k in order], [
            'minecraft:planks@0','minecraft:log@0','chisel:planks-oak@0','minecraft:wooden_slab@0'])
        self.assertEqual([processors[k] for k in order],
                         ['appliedenergistics2:material@'+str(i) for i in (23,10,22,24)])
        for letter in 'GHIJKLMNO':
            self.assertEqual(labels.count(letter), 2)
        for word in ('Big Tiles', 'Oak', 'Smooth oak planks', 'Cobblestone tile'):
            self.assertEqual(labels.count(word), 1)
        for name in ['Silicon', 'Blizz Powder', 'Gunpowder', 'Sulfur']:
            self.assertEqual(labels.count(name), 1)
        for side in ['left', 'right']:
            self.assertEqual(raw['top_'+side].replace('_cobble', '_stone'), raw['bottom_'+side])
        self.assertEqual([int(rods[q].split('@')[1]) for q in ('top_left','top_right','bottom_left','bottom_right')], [1, 3, 2, 0])

    def test_machine_cabinets(self):
        banks = read(GALLERY / 'storage.json')['banks']
        east = next(b for b in banks if b['bay'] == 'east 1')
        expected = [
            ['enderio:item_material@'+str(i) for i in (0,1,53,54)],
            ['mekanism:basicblock@8','quantumflux:craftingpiece@1',
             'thermalexpansion:frame@0','contenttweaker:rf_powder@0'],
            ['enderio:item_basic_capacitor@'+str(i) for i in (0,2,1)] + ['enderio:item_material@11'],
            ['thermalfoundation:material@'+str(i) for i in (256,261,257,25)],
            ['enderio:item_item_conduit@0','enderio:item_redstone_conduit@0',
             'enderio:item_liquid_conduit@2','enderio:item_power_conduit@2'],
            ['appliedenergistics2:material@'+str(i) for i in (13,19,15,14)],
        ]
        order = ('top_left', 'bottom_left', 'top_right', 'bottom_right')
        for cabinet, keys in zip(east['sorted'][6:], expected):
            self.assertFalse(cabinet['void'])
            self.assertEqual([cabinet['front_view'][k] for k in order], keys)
        labels = [n.text for n in ET.parse(GALLERY / 'first-bay.svg').findall('.//{*}text')]
        for name in ('Soul', 'Gold Casing', 'Infinity Bimetal Gear', 'Nickel Gear',
                     'Ender Fluid Conduit', 'Calculation Press'):
            self.assertEqual(labels.count(name), 1)

    def test_metals(self):
        overlay = read(GALLERY / 'metals.json')
        shell = read(GALLERY / 'plan.json')
        counts = Counter(c for x, h, z, c, phase in shell['blocks']
                         if -z in overlay['floor_depths'])
        self.assertEqual(counts, overlay['shell_counts'])
        caps = {tuple(r['at']): r['cap'] for r in overlay['positions'] if 'cap' in r}
        self.assertEqual(caps, {(x, 4, z): 'atum:limestone@0'
                                for x in (-4, 4) for z in (-25, -28)})

    def test_winged_lamps(self):
        star = read(GALLERY / 'north-star.json')
        sill = star['sill']
        self.assertTrue((GALLERY / sill['elevation']).is_file())
        base = {(x,y,z): k for x,y,z,k in sill['backing']}
        self.assertEqual(set(base), {(x,2,-34) for x in (-3,-2,-1,1,2,3)})
        self.assertFalse(set(base) & {tuple(v[:3]) for v in star['frame']})
        templates = sill['templates']
        self.assertEqual([r[::-1] for r in templates['west_wing']], templates['east_wing'])
        balance = Counter()
        for item in sill['detail']:
            x,y,z = item['at']
            cut = item['action'] == 'cut'
            self.assertEqual(cut, abs(x) == 2)
            self.assertEqual(cut, base[x, y, -34] == sill['material'])
            self.assertEqual((z, item['bit_z']), (-34, 15) if cut else (-33, 0))
            rows = templates[item['template']]
            self.assertEqual(len(rows), 16)
            self.assertTrue(all(len(r) == 16 and set(r) <= set('.L') for r in rows))
            balance[item['action']] += sum(r.count('L') for r in rows)
        self.assertEqual(balance, {'cut': 128, 'add': 128})
        light = sill['observed_light']
        self.assertEqual(min(map(min, light['north_before'].values())), 9)
        self.assertGreaterEqual(min(map(min, light['north_after'].values())), 11)

    def test_third_bay(self):
        plan = read(GALLERY / 'plan.json')
        progress = read(GALLERY / 'progress.json')
        placed = {(x,h,z): (c,phase) for x,h,z,c,phase in plan['blocks']
                  if 30 <= -z <= 34 and h <= 3}
        self.assertEqual(Counter(p for c,p in placed.values()),
                         {'floor': 85, 'bays': 6, 'guard': 10})
        self.assertLessEqual(set(placed), set(map(tuple, progress['checked'])))
        rail = read(GALLERY / 'end-rail.json')
        guard = {tuple(r['position']) for r in rail['as_built']}
        posts = set(map(tuple, rail['retain']))
        self.assertEqual(posts, {(x,1,-34) for x in (-8,-4,4,8)})
        self.assertTrue(posts <= set(placed))
        self.assertTrue(guard.isdisjoint(placed))
        self.assertEqual(posts | guard, {(x,1,-34) for x in range(-8,9)})

    def test_third_vault(self):
        plan = read(GALLERY / 'plan.json')
        checked = set(map(tuple, read(GALLERY / 'progress.json')['checked']))
        bay = {(x,h,z): c for x,h,z,c,phase in plan['blocks'] if -34 <= z <= -30}
        self.assertEqual(Counter(bay.values()), {'K': 82, 'A': 78, 'L': 11})
        self.assertTrue(set(bay) <= checked)
        for (x,h,z), code in bay.items():
            self.assertEqual(bay[-x,h,z], code)
        for z in range(-33,-29):
            for x in range(-7,8):
                self.assertIn((x,0,z), bay)
                self.assertNotIn((x,1,z), bay)
                self.assertNotIn((x,2,z), bay)


class NorthCrosswalk(unittest.TestCase):
    def test_join_and_rails(self):
        old = read(GALLERY / 'north-service' / 'plan.json')
        new = read(GALLERY / 'north-crosswalk' / 'plan.json')
        self.assertEqual(old['anchor'], new['anchor'])
        self.assertEqual(old['axes'], new['axes'])
        board = {tuple(b[:3]): b[3] for b in old['blocks']}
        self.assertEqual([b[:4] for b in new['changes']], [[0, -5, -23, 'M']])
        self.assertEqual(board.pop((0, -5, -23)), 'M')
        for x, y, z, code, _ in new['blocks']:
            self.assertNotIn((x, y, z), board)
            self.assertIn(y, [-6, -5])
            board[x, y, z] = code
        walk = {(0, -n) for n in range(23, 34)}
        walk.update((x, -29) for x in range(-4, 5))
        self.assertEqual({(x, z) for x, y, z in board if y == -6 and z < -23
                          and (x, -5, z) not in board}, walk - {(0, -23)})
        for x, z in walk:
            self.assertIn((x, -6, z), board)
            self.assertNotIn((x, -5, z), board)
            for u, v in ((x-1, z), (x+1, z), (x, z-1), (x, z+1)):
                self.assertIn((u, -6, v), board)
                if (u, v) not in walk and (u, v) != (0, -22):
                    self.assertIn(board[u, -5, v], {'M', 'E'})

    def test_marks_and_materials(self):
        plan = read(GALLERY / 'north-crosswalk' / 'plan.json')
        blocks = plan['blocks']
        self.assertEqual(Counter(b[3] for b in blocks), dict(E=74, S=18, M=3, L=1))
        self.assertEqual([b[:3] for b in blocks if b[3] == 'L'], [[0, -6, -29]])
        self.assertEqual({tuple(b[:3]) for b in blocks if b[3] == 'M'},
                         {(0, -5, -34), (-5, -5, -29), (5, -5, -29)})


class RidgeArcade(unittest.TestCase):
    def setUp(self):
        plan = read(GALLERY / 'ridge-arcade' / 'plan.json')
        self.stones = {tuple(r[:3]): r[3] for r in plan['blocks']}
        self.assertEqual(len(self.stones), len(plan['blocks']))
        self.assertEqual(Counter(self.stones.values()), dict(A=44, D=4, K=33, L=4))

    def test_continuous_supports(self):
        levels = {(-8, 26): -10, (-8, 30): -7, (-8, 34): -8,
                  (8, 26): -8, (8, 30): -8, (8, 34): -10}
        deck = {tuple(r[:3]): r[3] for r in read(GALLERY / 'plan.json')['blocks']}
        for (x, n), ground in levels.items():
            self.assertNotIn((x, ground, -n), self.stones)
            for y in range(ground+1, 0):
                self.assertIn((x, y, -n), self.stones)
                if y < -7:
                    self.assertEqual(self.stones[x, y, -n], 'D')
            self.assertEqual(deck[x, 0, -n], 'K')

    def test_clear_bays(self):
        for x in (-8, 8):
            for n in (28, 32):
                self.assertEqual(self.stones[x, -2, -n], 'L')
                for y in range(-7, -2):
                    self.assertNotIn((x, y, -n), self.stones)
        for (x, y, z), k in self.stones.items():
            self.assertEqual(abs(x), 8)
            if y >= -6:
                self.assertEqual(self.stones[-x, y, z], k)
