"""Check the east bench overlay against the hub and its service reservations."""
from pathlib import Path
import unittest
import json
import gzip
from math import dist

home = Path(__file__).parent / 'me-hub'


def load(name):
    return json.loads((home / (name + '.json')).read_text())


class EastCounter(unittest.TestCase):
    def test_topology(self):
        plan = load('east-counter')
        feed = plan['feed']
        line = feed['transport']
        rise = feed['downstream']
        self.assertEqual(line, [[x, -1, 4] for x in range(6, 16)])
        self.assertEqual(line, plan['verified']['transport'])
        self.assertEqual(rise, [[15, h, 4] for h in range(3)])
        self.assertEqual(feed['output']['at'], line[-1])
        self.assertEqual(feed['output']['face'], 'up')
        self.assertEqual(feed['terminal']['at'], rise[-1])
        self.assertEqual(feed['terminal']['face'], 'west')
        self.assertEqual([(a,b) for a in line for b in rise if dist(a,b)==1], [(line[-1],rise[0])])
        net = load('first-link')
        hubs = net['transport_cable'] + net['tunnel_cable_cores']
        self.assertIn(feed['branch_from'], hubs)
        adjacent = {(tuple(a),tuple(b)) for a in line for b in hubs if dist(a,b) == 1}
        self.assertEqual(adjacent, {(tuple(line[0]),tuple(feed['branch_from']))})

    def test_counter(self):
        plan = load('east-counter')
        hull = load('plan')
        self.assertEqual(plan['anchor'], hull['anchor'])
        self.assertEqual(plan['axes'], hull['axes'])
        blocks = {(x,y,z): k for x,y,z,k in plan['blocks']}
        self.assertEqual(len(blocks), 12)
        self.assertEqual(blocks[15,1,3], 'W')
        self.assertEqual(blocks[15,1,5], 'B')
        self.assertEqual(blocks[15,3,4], 'L')
        self.assertEqual(plan['verified']['opened_from_access_tile'], [[15,1,3],[15,1,5]])
        self.assertTrue(all(dist(plan['access'], point) < 4 for point in plan['verified']['opened_from_access_tile']))
        feed = plan['feed']
        positions = set(blocks) | set(map(tuple,feed['transport'] + feed['downstream']))
        self.assertEqual(len(positions), 25)
        self.assertTrue(positions.isdisjoint(map(tuple,plan['keep_clear'])))
        self.assertTrue(all(z>2 for x,y,z in positions))
        self.assertTrue(positions.isdisjoint(tuple(v[:3]) for v in load('services')['cells']))
        existing = {(x,y,z): k for x,y,z,k,phase in hull['blocks']}
        self.assertEqual([[*q,existing[q]] for q in positions if q in existing],feed['remove'])
        raw = gzip.decompress((home/'east-counter.nbt').read_bytes())
        for v in plan['palette'].values():
            self.assertIn(v.split('@')[0].encode(),raw)

    def test_transport_access(self):
        kiosk = load('east-counter')
        v = kiosk['verified']
        self.assertTrue(v['paired_output'])
        self.assertTrue(v['floor_tile_recovered'])
        self.assertEqual(v['downstream'],kiosk['feed']['downstream'])
        self.assertEqual(v['channels'],1)
        split = v['transport_branch']
        self.assertEqual(split['before_split'],split['original_terminal_feed']+split['east_counter_feed'])
        self.assertEqual(split['east_counter_feed'],1)
        self.assertEqual(v['finish'],kiosk['palette']['E'])
        self.assertEqual([p['at'] for p in v['removed_panels']], v['transport'])
        self.assertEqual(sum(len(p['faces']) for p in v['removed_panels']),29)
        for p in v['removed_panels']:
            x, y, z = p['at']
            expected = {'down'}
            if x == 6:
                expected.add('west')
            else:
                expected.add('north')
                if x != 7:
                    expected.add('south')
                if x == 15:
                    expected.add('east')
            self.assertEqual(set(p['faces']),expected)

    def test_elevation(self):
        from xml.etree import ElementTree
        drawing = ElementTree.parse(home / 'east-counter.svg').getroot()
        labels = [node.text for node in drawing.findall('{http://www.w3.org/2000/svg}text')]
        plan = load('east-counter')
        wire = plan['feed']['transport']
        for x, y, z in wire:
            self.assertIn(f'E{x}', labels)
            self.assertIn(f'S{z}', labels)
        self.assertIn(f'{len(wire)} glass cables',labels)
        count = sum(len(p['faces']) for p in plan['verified']['removed_panels'])
        self.assertIn(f'{count} open faces',labels)
        self.assertIn('West-facing screen',labels)
        self.assertIn('Upward P2P output',labels)
        self.assertIn('east-counter.svg',(home/'README.md').read_text())

    def test_built_shell(self):
        d = load('east-counter')
        v = d['verified']
        self.assertEqual(sorted(b[:3] for b in d['blocks']),v['shell_positions'])
        space = {tuple(row[:3]):row[3] for row in v['clearance_and_light']}
        self.assertEqual(len(space),50)
        self.assertTrue(set(map(tuple,d['keep_clear'])) <= space.keys())
        self.assertTrue(all((x,y,z) in space for x in (13,14,15)
                            for y in (1,2) for z in range(-2,3)))
        self.assertGreaterEqual(min(l for (x,y,z),l in space.items() if y==1),8)
        self.assertEqual(v['removed_cover_faces_at_screen'],['north','south','west'])

    def test_installed_screen(self):
        d = load('east-counter')
        screen = d['verified']['terminal']
        self.assertEqual(d['status'], 'Built')
        for key in ('at', 'face'):
            self.assertEqual(screen[key], d['feed']['terminal'][key])
        self.assertEqual(screen['access'], d['access'])
        self.assertLess(dist(screen['access'], screen['at']), 4)
        self.assertTrue(screen['powered'] and screen['storage_search'])
        self.assertEqual(screen['channels'], 1)
        self.assertIn(screen['face'], d['verified']['removed_cover_faces_at_screen'])
