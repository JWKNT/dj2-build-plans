"""Compare every block in the five tower window structures with the plan."""
from collections import Counter
import gzip
from io import BytesIO
import unittest
import xml.etree.ElementTree as xml

from test_service_hatch import SITE, read


def structure(path):
    """Read the int, string, list and compound tags used by these templates."""
    stream = BytesIO(gzip.decompress(path.read_bytes()))

    def number(n):
        data = stream.read(n)
        if len(data) != n:
            raise ValueError("Truncated NBT")
        return int.from_bytes(data, 'big')

    def string():
        return stream.read(number(2)).decode()

    def value(tag):
        if tag == 3:
            return number(4)
        if tag == 8:
            return string()
        if tag == 9:
            kind = number(1)
            return [value(kind) for _ in range(number(4))]
        if tag == 10:
            result = {}
            while (kind := number(1)):
                name = string()
                result[name] = value(kind)
            return result
        raise ValueError(tag)

    if number(1) != 10 or string():
        raise ValueError("Expected the unnamed structure compound")
    root = value(10)
    if stream.read(1):
        raise ValueError("Extra data")
    return root


class TowerWindows(unittest.TestCase):
    def setUp(self):
        self.depths = read("depths.json")
        self.plans = {k: read(self.depths[k + '_windows'])
                      for k in ('north', 'east', 'south', 'west', 'tower')}

    def test_structures(self):
        for name, plan in {**self.plans, "riser": read("riser.json"),
                           "deck-screen": read("deck-screen.json")}.items():
            with self.subTest(name):
                path = self.depths.get(name + '_windows', name + '.json')
                template = structure((SITE / path).with_suffix('.nbt'))
                lower, upper = plan['bounds']
                self.assertEqual(template['size'], [b-a+1 for a, b in zip(lower, upper)])
                self.assertEqual(template['entities'], [])
                cells = {tuple(row[:3]): row[3] for row in plan['blocks']}
                self.assertEqual(len(cells), len(plan['blocks']))
                self.assertEqual(len(cells), len(template['blocks']))
                self.assertEqual(plan['inventory'], Counter(plan['palette'][c] for c in cells.values()))
                for b in template['blocks']:
                    self.assertEqual(set(b), {'pos', 'state'})
                    pos = tuple(i+j for i, j in zip(lower, b['pos']))
                    c = cells.pop(pos)
                    self.assertEqual(template['palette'][b['state']], {
                        'Name': plan['palette'][c].split('@')[0],
                        'Properties': plan['properties'][c]})
                self.assertFalse(cells)

    def test_screen_access(self):
        screen = read("deck-screen.json")
        stair = read("spiral.json")
        opened = {(x, z) for x, h, z, c in stair["remove_from_deck"]}
        edges = {(x+dx, z+dz) for x, z in opened
                 for dx, dz in [(0, 1), (1, 0), (0, -1), (-1, 0)]} - opened
        edges.remove((80, 6))
        posts = set(map(tuple, screen["existing_posts"]))
        frame = {tuple(v[:3]) for v in read("hatch.json")["blocks"]}
        glass = {tuple(v[:3]) for v in screen["blocks"]}
        self.assertEqual(len(glass), 24)
        self.assertEqual(glass, {(x, h, z) for h in (1, 2, 3) for x, z in edges - posts})
        self.assertTrue(all((x, h, z) in frame for x, z in posts for h in (1, 2, 3)))
        for x, h, z, *_ in stair["blocks"]:
            self.assertTrue(all((x, h+i, z) not in glass for i in range(4)))
        deck = {tuple(row[:3]) for row in read("plan.json")["blocks"]}
        path = [screen["entry"]] + screen["access"]
        self.assertEqual(path[-1], [80, 1, 10])
        for (x, h, z), (u, y, v) in zip(path, path[1:]):
            self.assertEqual(h, y)
            self.assertTrue(x == u or z == v)
            for a in range(min(x, u), max(x, u) + 1):
                for b in range(min(z, v), max(z, v) + 1):
                    self.assertNotIn((a, b), opened)
                    self.assertIn((a, h - 1, b), deck)
                    for height in range(h, h + 3):
                        self.assertNotIn((a, height, b), glass | frame | deck)

    def test_riser_service(self):
        power = read("equipment.json")["power"]
        occupied = set(map(tuple, power["cables"])) | {tuple(power["connector"])}
        occupied.update(tuple(v[:3]) for v in read("plan.json")["blocks"])
        sleeve = {tuple(v[:3]) for v in read("riser.json")["blocks"]}
        self.assertEqual(len(sleeve), 6)
        self.assertIn((64, 5, -9), sleeve)
        self.assertIn((64, 4, -9), occupied)
        self.assertTrue(all((63, y, -9) not in sleeve | occupied for y in (1, 2, 3)))
        case = read("riser.json")
        nbt = structure(SITE / "riser.nbt")
        expected = {tuple(v[:3]): case["palette"][v[3]] for v in case["blocks"]}
        self.assertEqual(Counter(expected.values()), case["inventory"])
        self.assertEqual(len(nbt["blocks"]), 6)
        for b in nbt["blocks"]:
            pos = tuple(a+k for a, k in zip(b["pos"], case["bounds"][0]))
            tile = nbt["palette"][b["state"]]
            self.assertEqual(expected.pop(pos), tile["Name"] + "@" + tile["Properties"]["variation"])
        self.assertFalse(expected)
        self.assertFalse(sleeve & occupied)
        self.assertTrue(all(x < 66 for x, h, z in sleeve))

    def test_shell(self):
        shell = self.plans['tower']
        self.assertEqual(shell['bounds'], [[77, -30, 5], [83, -1, 11]])
        cells = {tuple(row[:3]): row[3] for row in shell['blocks']}
        self.assertEqual(Counter(cells.values()), dict(G=432, B=156, S=108, L=24))
        self.assertEqual(set(cells), {(x, h, z) for x in range(77, 84)
                                      for h in range(-30, 0) for z in range(5, 12)
                                      if x in (77, 83) or z in (5, 11)})
        stair = read(self.depths['stair'])
        for x, y, z, *_ in stair['blocks']:
            for h in range(4):
                self.assertNotIn((x, y+h, z), cells)
        for (x, h, z), c in cells.items():
            self.assertEqual(cells[88-z, h, x-72], c)
        for name, width in [('south', 7), ('east', 6), ('west', 6), ('north', 5)]:
            wall = self.plans[name]
            for k in ('anchor', 'axes', 'palette', 'properties'):
                self.assertEqual(shell[k], wall[k])
            self.assertEqual(len(wall['blocks']), 30 * width)
            for x, y, z, c, _ in wall['blocks']:
                self.assertEqual(cells.pop((x, y, z)), c)
        self.assertFalse(cells)
        self.assertTrue(xml.parse(SITE / 'tower-windows.svg').getroot().findall('.//{*}polygon'))

    def test_north_hatch(self):
        name = self.depths['north_access']
        overlay = read(name)
        access = read(self.depths['access'])
        self.assertEqual(overlay['anchor'], access['anchor'])
        self.assertEqual(overlay['remove'], [[80, 0, 7, 'chisel:tyrian@15']])
        self.assertEqual(overlay['properties']['R'], {'orientation': 'xp_yp'})
        self.assertEqual(overlay['properties']['H'], access['properties']['H'])
        self.assertGreaterEqual(overlay['verified']['landing_light'], 8)
        actual = {tuple(row[:3]): row[3] for row in overlay['blocks']}
        target = {(80, h, 7): 'R' for h in range(-32, 1)}
        target[80, 1, 7] = 'H'
        self.assertEqual(actual, target)
        stairs = read(self.depths['stair'])
        for rows in (access['blocks'], stairs['blocks'], stairs['keep_clear'], self.plans['tower']['blocks']):
            self.assertTrue(actual.keys().isdisjoint(tuple(row[:3]) for row in rows))
        template = structure((SITE / name).with_suffix('.nbt'))
        self.assertEqual(template['size'], [1, 34, 1])
        self.assertEqual(len(template['blocks']), 34)
        for row in template['blocks']:
            offset = tuple(a+b for a, b in zip(row['pos'], overlay['bounds'][0]))
            key = actual.pop(offset)
            self.assertEqual(template['palette'][row['state']], {
                'Name': overlay['palette'][key].split('@')[0],
                'Properties': overlay['properties'][key]})
        self.assertFalse(actual)

    def test_installed_lamps(self):
        for face, plan in self.plans.items():
            with self.subTest(face):
                expected = {(x, h, z, 15) for x, h, z, c, _ in plan['blocks'] if c == 'L'}
                self.assertCountEqual(expected, map(tuple, plan['lamps']))

    def test_upper_supports(self):
        name = self.depths['upper_supports']
        plan = read(name)
        stairs = read(self.depths['stair'])
        crossing = read(self.depths['stair_crossing'])
        fixed = {tuple(row[:3]) for row in crossing['blocks']}
        expected = {(x, h-1, z) for x, h, z, _, kind in stairs['blocks']
                    if kind == 'step' and -30 <= h <= 0 and (x, h, z) not in fixed}
        self.assertEqual(len(expected), 29)
        self.assertIn((81, -1, 6), expected)
        self.assertCountEqual(expected, (tuple(row[:3]) for row in plan['blocks']))
        self.assertEqual(plan['inventory'], {'chisel:tyrian@15': 29})
        self.assertEqual(plan['palette'], {'S': 'chisel:tyrian@15'})
        self.assertEqual(plan['anchor'], stairs['anchor'])
        for rows in (stairs['keep_clear'], stairs['blocks'], crossing['blocks'],
                     self.plans['tower']['blocks'], read(self.depths['access'])['blocks'],
                     read(self.depths['north_access'])['blocks']):
            self.assertTrue(expected.isdisjoint(tuple(row[:3]) for row in rows))
        template = structure((SITE / name).with_suffix('.nbt'))
        self.assertEqual(template['size'], [5, 31, 5])
        self.assertEqual(template['entities'], [])
        self.assertEqual(template['palette'], [{'Name': 'chisel:tyrian', 'Properties': {'variation': '15'}}])
        for row in template['blocks']:
            self.assertEqual(row['state'], 0)
            expected.remove(tuple(a+b for a, b in zip(row['pos'], plan['bounds'][0])))
        self.assertFalse(expected)

    def test_measured_turns(self):
        stair = read(self.depths['stair'])
        readings = stair['walked_upper']
        self.assertEqual([r[:4] for r in readings], [r[:4] for r in stair['blocks'][:48]])
        self.assertEqual(len(readings), 48)
        self.assertEqual([r[:4] for r in readings[6:]], [r[:4] for r in stair['blocks'][6:48]])
        self.assertTrue(all(10 <= r[4] <= 14 for r in readings))
        trims = read(self.depths['upper_supports'])
        self.assertCountEqual(trims['verified_supports'], [r[:3] for r in trims['blocks']])
        self.assertEqual(readings[-1][:4], [79, -33, 6, 'W'])
        self.assertTrue(all([x, h + 1, z] in [r[:3] for r in readings]
                            for x, h, z in trims['verified_supports']))

    def test_inner_rails(self):
        name = self.depths['upper_guards']
        g = read(name)
        stair = read(self.depths['stair'])
        self.assertEqual(g['anchor'], stair['anchor'])
        self.assertEqual(g['palette'], {'G': 'chisel:glass@4'})
        self.assertEqual(g['inventory'], {'chisel:glass@4': 80})
        self.assertEqual(g['bounds'], [[79, -30, 7], [81, -1, 9]])
        divider = {(80, y, 8) for y in range(-30, 0)}
        self.assertCountEqual(divider, [tuple(row[:3]) for row in g['blocks'] if row[4] == 'divider'])
        guard = {tuple(row[:3]) for row in g['blocks']}
        self.assertEqual(len(guard), 80)
        self.assertEqual(len(g['blocks']), 80)
        crossing = read(self.depths['stair_crossing'])['blocks']
        posts = {tuple(r[:3]) for r in crossing if r[4] == 'post'}
        gaps = []
        for x, y, z, c, kind in stair['blocks'][1:44]:
            if kind != 'step':
                continue
            x += {'S': 1, 'N': -1}.get(c, 0)
            z += {'W': 1, 'E': -1}.get(c, 0)
            if x == 80:
                gaps.append([x, y, z])
                continue
            for h in range(y, min(0, y + 3)):
                self.assertIn((x, h, z), guard | posts)
        self.assertEqual(gaps, g['ladder_openings'])
        self.assertEqual(len(gaps), 4)
        ropes = set()
        for key in ('access', 'north_access'):
            ropes.update(tuple(r[:3]) for r in read(self.depths[key])['blocks'] if r[3] == 'R')
        for x, y, z in gaps:
            for h in range(y, y + 3):
                self.assertIn((x, h, z), ropes)
                self.assertIn((x, h, 8), divider)
        for rows in (stair['keep_clear'], stair['blocks'], crossing, ropes,
                     self.plans['tower']['blocks'], read(self.depths['upper_supports'])['blocks']):
            self.assertTrue(guard.isdisjoint(tuple(row[:3]) for row in rows))
        template = structure((SITE / name).with_suffix('.nbt'))
        self.assertEqual(template['size'], [3, 30, 3])
        self.assertEqual(template['entities'], [])
        self.assertEqual(template['palette'], [{'Name': 'chisel:glass', 'Properties': g['properties']['G']}])
        for row in template['blocks']:
            self.assertEqual(row['state'], 0)
            guard.remove(tuple(a+b for a, b in zip(row['pos'], g['bounds'][0])))
        self.assertFalse(guard)
