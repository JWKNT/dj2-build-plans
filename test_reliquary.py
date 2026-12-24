from collections import Counter
from pathlib import Path
import json
import unittest
import xml.etree.ElementTree as ET


class Reliquary(unittest.TestCase):
    root = Path(__file__).parent / 'east-machine-gallery'

    def read(self, key):
        return json.loads((self.root / (key + '.json')).read_text())

    def test_riser_chamber(self):
        from test_tower_windows import structure
        route = self.read('reliquary-feed')
        chamber = self.read(Path(route['service']).stem)
        self.assertEqual(chamber['anchor'], route['anchor'])
        plan = {tuple(r[:3]): r[3] for r in chamber['blocks']}
        self.assertEqual(len(plan), len(chamber['blocks']))
        self.assertEqual(Counter(plan.values()), dict(D=20, T=2, G=8, L=3))
        self.assertTrue(set(plan).isdisjoint(map(tuple, route['route'])))
        self.assertNotIn((75, -116, 10), plan)
        for z in (9, 11):
            self.assertEqual(plan[75, -114, 2*z-10], 'T')
            for x in (75, 76):
                self.assertEqual([plan[x,h,z] for h in (-114,-113,-112)], ['G','G','D'])
        for z in (11, 15, 20):
            self.assertEqual(plan[80, -115, z], 'L')
        nbt = structure(self.root / 'riser-chamber.nbt')
        self.assertEqual(nbt['size'], [7, 5, 13])
        self.assertEqual(nbt['entities'], [])
        for row in nbt['blocks']:
            loc = tuple(a+b for a,b in zip(chamber['bounds'][0], row['pos']))
            code = plan.pop(loc)
            state = nbt['palette'][row['state']]
            self.assertEqual(state['Name'], chamber['palette'][code].split('@')[0])
            self.assertEqual(state['Properties'], chamber['properties'][code])
        self.assertFalse(plan)

    def test_cabinet_overlay(self):
        d = self.read('reliquary')
        old = {}
        for name in ('cabinets', 'panels'):
            frame = self.read(name)
            self.assertEqual(frame['anchor'], d['anchor'])
            for x, y, z, c, *_ in frame['blocks']:
                old[x, y, z] = frame['palette'][c]
        layout = {(x,y,z): c for x,y,z,c in d['blocks']}
        self.assertEqual(len(layout), len(d['blocks']))
        self.assertEqual(set(layout), {(x,y,z) for x in (77,83)
                         for y in (-121,-120) for z in range(13,21)})
        removed = {tuple(r[:3]): r[3] for r in d['replaced']}
        self.assertEqual(removed, {p: old[p] for p in layout if p[2] not in (16,17)})
        self.assertEqual(Counter(removed.values()), {
            'chisel:tyrian@11': 8, 'chisel:tyrian@15': 4,
            'chisel:glowstone1@15': 8, 'atum:ceramic_white@0': 4})
        for p,c in layout.items():
            props = d['properties'][c]
            self.assertEqual(props['facing'], 'east' if p[0]==77 else 'west')
            self.assertEqual(props['block'], 'full4')
            self.assertEqual(d['palette'][c], 'storagedrawers:customdrawers@2'
                             if p in removed else old[p])
        self.assertEqual(d['verification']['compartments'], 4*len(layout))
        self.assertGreaterEqual(min(d['verification']['light']), 8)
        ET.parse(self.root / 'reliquary.svg')

    def test_bridge(self):
        link = self.read('reliquary')['connection']
        cells = {tuple(p[:3]): p[3] for p in link['blocks']}
        self.assertEqual(set(cells), {(x,-120,21) for x in range(77,84)})
        self.assertEqual(cells[80,-120,21], 'framedcompactdrawers:framed_drawer_controller@0')
        self.assertEqual(link['storage_bus']['position'], [80,-119,21])
        self.assertEqual(link['storage_bus']['facing'], 'down')
        self.assertFalse(set(cells) & {tuple(r[:3]) for r in self.read('doors')['blocks']})

    def test_installed_feed(self):
        d = self.read('reliquary-feed')
        hub = json.loads((self.root.parent / 'me-hub/east-counter.json').read_text())['feed']
        path = [d['source'], *d['route'], d['end']]
        self.assertIn(path[0], hub['downstream'])
        self.assertEqual(path[-1], self.read('reliquary')['connection']['storage_bus']['position'])
        self.assertEqual(len(set(map(tuple, path))), len(path))
        self.assertEqual(len(path)-2, d['count'])
        self.assertEqual(d['count'], 202)
        lots = d['lots']
        self.assertEqual(lots['bus_core'], 1)
        self.assertEqual(lots['total_cable'], d['count'] + lots['bus_core'])
        self.assertEqual(lots['crafts']*lots['yield_per_craft'], lots['total_cable']+lots['spare_cable'])
        self.assertEqual(lots['spare_cable'], 1)
        self.assertEqual(lots['already_fitted'], len(d['installed']))
        self.assertEqual(lots['to_fit'] + lots['already_fitted'], lots['total_cable'])
        self.assertEqual([r['position'] for r in d['installed']], path[-1:-106:-1] + path[1:99])
        self.assertEqual(path[3:15], [[x, -1, 4] for x in range(17, 29)])
        self.assertEqual(path[15:21], [[28, -1, z] for z in range(5, 11)])
        self.assertEqual(lots['to_fit'], 0)
        guide = (self.root / 'README.md').read_text()
        self.assertIn(f"| Installed | {lots['already_fitted']} |", guide)
        self.assertIn(f"| Still to fit | {lots['to_fit']} |", guide)
        self.assertEqual([r['position'] for r in d['installed'][4:15]],
                         [[79, -116, z] for z in range(21, 10, -1)])
        self.assertTrue(all(not r['covers'] for r in d['installed'][4:15]))
        self.assertTrue(all(not r['covers'] for r in d['installed'][15:101]))
        remaining = set(map(tuple, path[1:])) - {tuple(r['position']) for r in d['installed']}
        self.assertFalse(remaining)
        self.assertEqual(d['installed'][101:105], self.read('tower-foot')['cables'])
        section = ET.parse(self.root / d['section'])
        self.assertIn('Vault connection', ''.join(section.getroot().itertext()))
        self.assertIn(d['section'], guide)
        covers = [r['removed_covers'] for r in d['installed'][:4] + d['installed'][105:]]
        self.assertEqual(covers[:4], [{'north':'chisel:tyrian@15'}]*2 + [{}, {}])
        self.assertEqual(covers[4], {'down': 'chisel:tyrian@13'})
        for x, panel in enumerate(covers[6:18], 17):
            expected = {'down', 'north', 'south'}
            if x == 17:
                expected.add('west')
            if x == 20:
                expected.remove('north')
            if x == 28:
                expected = {'north', 'east', 'down'}
            self.assertEqual(set(panel), expected)
            for face, value in panel.items():
                accent = face == 'south' and x in (19, 25)
                self.assertEqual(value, 'chisel:tyrian@15' if accent else 'chisel:tyrian@13')
        for south, panel in enumerate(covers[18:24], 5):
            trim = dict(down='chisel:tyrian@13', west='chisel:tyrian@13')
            if south < 10:
                trim['east'] = 'chisel:tyrian@13'
            else:
                trim['south'] = 'chisel:tyrian@15'
            self.assertEqual(panel, trim)
        for east, panel in enumerate(covers[24:71], 29):
            accent = 'chisel:tyrian@15' if east in (34, 40, 44, 52, 60, 68) else 'chisel:tyrian@13'
            self.assertEqual(panel, dict(north='chisel:tyrian@13', down='chisel:tyrian@13', south=accent))
        self.assertEqual(path[67:69], [[75, -1, 10], [76, -1, 10]])
        self.assertEqual(path[69:100], [[76, h, 11] for h in range(-1, -32, -1)])
        graphite = 'chisel:tyrian@13'
        self.assertEqual(covers[71], dict(north=graphite, down=graphite))
        for depth, panel in enumerate(covers[72:], 1):
            trim = 'chisel:tyrian@15' if depth in (8, 16, 28) else graphite
            expected = dict(south=trim)
            if depth not in (6, 7):
                expected['west'] = trim
            if depth not in (1, 7):
                expected['north'] = trim
            self.assertEqual(panel, expected)
        chart = ET.parse(self.root / 'foundry-turn.svg')
        self.assertIn('Foundry cable turn', ''.join(chart.getroot().itertext()))
        port = self.read('reliquary')['connection']['storage_bus']
        self.assertEqual(port['part'], 'appliedenergistics2:part@220')
        self.assertEqual(port['core'], d['cable'])
        self.assertEqual(port['status'], 'Online')
        self.assertEqual(port['access'], 'READ')
        def gap(a,b):
            return sum(abs(i-j) for i,j in zip(a,b))
        self.assertTrue(all(gap(p,q)==1 for p,q in zip(path,path[1:])))
        self.assertTrue(all(gap(p,q)>1 for p in path[1:] for q in hub['transport']))
        self.assertTrue(all(gap(a,b) > 1 for i,a in enumerate(path) for b in path[i+2:]))
        tower = self.read('tower-windows')['blocks']
        glass = [r[:3] for r in tower if r[3] == 'G']
        self.assertTrue(glass)
        self.assertTrue(all(gap(p,q) > 1 for p in path for q in glass))
        pier = {y for x,y,z,c,role in tower if x == 77 and z == 11 and role == 'pier'}
        self.assertEqual(pier, set(range(-30, 0)))
        self.assertTrue(all([76,y,11] in path for y in pier))
        self.assertIn([76,-100,10], path)
        self.assertFalse(any([76,y,11] in path for y in (-108,-109)))
        structures = {(38,-1,z) for z in range(2,7)}
        for f in self.root.glob('*.json'):
            plan = json.loads(f.read_text())
            if isinstance(plan, dict):
                structures.update(tuple(r[:3]) for r in plan.get('blocks',[])
                                  if isinstance(r,list) and len(r)>=4 and all(type(a)==int for a in r[:3]))
        self.assertFalse(set(map(tuple,d['route'])) & structures)

    def test_drawer_reach(self):
        d = self.read('reliquary')
        cells = {tuple(row[:3]) for row in d['blocks']+d['connection']['blocks']}
        distances = {(80,-120,21): 0}
        queue = list(distances)
        for p in queue:
            for q in cells - distances.keys():
                if sum(abs(a-b) for a,b in zip(p,q))==1:
                    distances[q] = distances[p]+1
                    queue.append(q)
        self.assertEqual(set(distances),cells)
        self.assertLessEqual(max(distances.values()),12)
        controller = d['connection']['controller']
        self.assertEqual(controller['facing'], 'north')
        self.assertEqual(controller['side']['id'], 'undergroundbiomes:igneous_stone')
        self.assertEqual(controller['trim']['id'], 'minecraft:bone_block')
        self.assertEqual(set(map(tuple,d['verification']['deposit_and_recovery'])),
                         {q for q in distances if distances[q]==max(distances.values())})

    def test_ninefold(self):
        d = self.read('ninefold')
        depth = self.read('depths')
        self.assertEqual(d['anchor'], depth['anchor'])
        self.assertEqual(d['interior'],depth['chamber']['interior'])
        self.assertEqual(d['floor'],depth['chamber']['floor'])
        self.assertEqual(d['doorway'],[[80,-122,24],[80,-121,24]])
        self.assertEqual(d['palette'],self.read('vault')['palette'])
        self.assertEqual(d['properties'],self.read('vault')['properties'])
        roof = {(i,j):c for i,h,j,c,_ in d['blocks'] if h==-117}
        self.assertEqual(len(roof),len(d['blocks']))
        self.assertEqual(Counter(roof.values()),{'S':48,'B':20,'W':4,'L':9})
        lamps = {p for p,c in roof.items() if c=='L'}
        self.assertEqual(lamps,{(i,j) for i in (77,80,83) for j in (26,29,32)})
        for i in range(76,85):
            for j in range(25,34):
                self.assertEqual(roof[i,j],roof[160-i,j])
                self.assertEqual(roof[i,j],roof[80+j-29,29-i+80])
                level = max(15-5-abs(i-x)-abs(j-z) for x,z in lamps)
                self.assertEqual(level,d['predicted_foot_light'][j-25][i-76])
                self.assertGreaterEqual(level,8)
        ET.parse(self.root / 'ninefold.svg')

    def test_ninefold_full(self):
        d = self.read('ninefold-full')
        ceiling = self.read('ninefold')
        self.assertEqual(d['anchor'], ceiling['anchor'])
        self.assertEqual(d['blocks'][:81], ceiling['blocks'])
        self.assertEqual(d['palette'], ceiling['palette'])
        self.assertEqual(d['properties'], ceiling['properties'])
        self.assertEqual(len({tuple(b[:3]) for b in d['blocks']}), 173)
        walls = {(x,y,z): c for x,y,z,c,phase in d['blocks'] if phase == 'inlay'}
        self.assertEqual(Counter(walls.values()), {'S': 46, 'B': 46})
        self.assertTrue(all(-122 <= y <= -118 and (
            x in (75, 85) and 25 <= z <= 33 or
            z in (24, 34) and 76 <= x <= 84) for x,y,z in walls))
        for q in d['doorway'] + [[x,y,z] for x,z in ((85,30),(84,34)) for y in (-119,-120)]:
            self.assertNotIn(tuple(q), walls)
        ET.parse(self.root / 'ninefold-walls.svg')

    def test_ninefold_survey(self):
        full = self.read('ninefold-full')
        field = full['survey']
        self.assertEqual(field['positions'], sum(field[k] for k in
                         ('floor', 'ceiling', 'wall_positions', 'clear_air')))
        self.assertEqual(field['clear_air'], 9 * 9 * 5)
        self.assertEqual(field['wall_positions'], 4 * 9 * 5)
        self.assertEqual(field['lamps_at_level_15'], 9)
        for row, predicted in zip(field['levels'], self.read('ninefold')['predicted_foot_light']):
            self.assertEqual(len(row), 9)
            self.assertTrue(all(a >= b >= 8 for a, b in zip(row, predicted)))
        self.assertEqual(len(field['levels']), 9)
