import json
import unittest
from pathlib import Path

root = Path(__file__).parent


class KilnBench(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((root/'kiln-bench'/'plan.json').read_text())
        self.access = json.loads((root/'kiln-bench'/'access.json').read_text())
        self.grid = {tuple(r[:3]):r[3] for r in self.plan['blocks']}

    def test_aisles(self):
        road = json.loads((root/'kiln-road'/'path.json').read_text())
        self.assertEqual(road['anchor'],self.plan['anchor'])
        self.assertEqual(road['anchor'],self.access['anchor'])
        self.assertEqual(len(self.grid),9)
        self.assertEqual(self.plan['palette']['D']['properties'],dict(block='full2',facing='east',variant='birch'))
        self.assertEqual({q for q,c in self.grid.items() if c=='D'}, {(0,-2,-11),(0,0,-10)})
        self.assertEqual({q for q,c in self.grid.items() if c=='A'}, {(-1,y,-11) for y in range(-2,3)})
        self.assertEqual({q for q,c in self.grid.items() if c=='B'}, {(0,2,-11),(0,2,-10)})
        for x,y,z,level in road['route']:
            self.assertTrue(all((x,y+i,z) not in self.grid for i in range(3)))
        self.assertTrue(all(r[-1]>=8 for r in self.access['walk_light']))

    def test_hand_access(self):
        tools={tuple(r[:3]):r[3] for r in self.access['tools']}
        self.assertEqual(set(tools),{(0,-1,-11),(0,-2,-10)})
        self.assertEqual(tools[0,-1,-11],'atum:quern[facing=west]')
        self.assertIn('facing=east',tools[0,-2,-10])
        self.assertTrue(all((x,y+1,z) not in self.grid for x,y,z in tools))
        expected = {(0,-1,-11,'top','up'), (0,-2,-10,'top','up'), (0,-2,-10,'front','east')}
        expected |= {(*q,slot,'east') for q,c in self.grid.items() if c=='D' for slot in ('lower','upper')}
        views=self.access['observations']
        self.assertEqual({tuple(v['stance']) for v in views}, {(2,-2,-11),(2,-2,-10)})
        for view in views:
            self.assertEqual({tuple(hit[:5]) for hit in view['hits']},expected)
            self.assertTrue(all(0<hit[-1]<4.4 for hit in view['hits']))

    def test_kiln_ceiling(self):
        from collections import Counter
        base = root / 'kiln-bench'
        p = json.loads((base / 'ceiling.json').read_text())
        path = json.loads((base / 'passage.json').read_text())
        self.assertEqual(p['anchor'], self.plan['anchor'])
        self.assertEqual(p['axes'], self.plan['axes'])
        self.assertEqual(path['clear_height'], 3)
        self.assertEqual(p['bounds'], [[1, 1, -15], [3, 2, -8]])
        new = {(x, y, z): k for x, y, z, k, _ in p['blocks']}
        self.assertEqual(len(new), len(p['blocks']))
        self.assertEqual(Counter(new.values()), dict(S=7, B=7, E=3, L=4))
        self.assertEqual(p['counts'], Counter(new.values()))
        self.assertEqual({q for q,c in new.items() if c == 'L'},
                         {(2, 2, -14), (2, 2, -11), (2, 2, -8), (1, 1, -12)})
        self.assertTrue(all((x, 2, z) in new for x, y, z in new if y == 1))
        walk = {(x, y+i, z) for x, y, z, _ in path['passage'] for i in range(3)}
        self.assertTrue(walk.isdisjoint(new))
        self.assertTrue(new.keys().isdisjoint(self.grid))
        self.assertTrue(all(1 <= x <= 3 and 1 <= y <= 2 and -15 <= z <= -8 for x,y,z in new))
        moved = [q for q in path['changes'] if q['offset'][1] == 0]
        self.assertEqual({tuple(q['offset']) for q in moved}, {(3, 0, z) for z in (-12,-11,-10)})
        self.assertTrue(all(q['after'] == 'minecraft:air' for q in moved))
        reused = [p['palette'][new[tuple(q)]] for q in p['reused']]
        self.assertCountEqual(reused, ['chisel:tyrian@15', 'chisel:tyrian@11', 'chisel:tyrian@13'])

    def test_stair_lanes(self):
        base = root / 'kiln-bench'
        flight = json.loads((base / 'flight.json').read_text())
        self.assertEqual(flight['anchor'], self.plan['anchor'])
        self.assertEqual(flight['bounds'], [[4,-2,-13],[5,3,-8]])
        self.assertEqual(flight['clear_height'], 3)
        cells = {(x,y,z): (c,lane) for x,y,z,c,lane in flight['blocks']}
        self.assertEqual(len(cells), len(flight['blocks']))
        self.assertEqual(cells, {(x,i-2,i-13): ('G' if i in (0,5) else 'C', lane)
                                 for x,lane in [(4,'west'), (5,'east')] for i in range(6)})
        supports = {(x,y,z): state for x,y,z,state in flight['existing_supports']}
        self.assertEqual(set(supports), {(x,y-1,z) for x,y,z in cells})
        for x in (4,5):
            self.assertEqual(supports[x,-1,-11], 'chisel:glowstone1[variation=15]')
        for c, stone, kind, meta, n in [('G','black_granite','igneous',1,4), ('C','chert','sedimentary',7,8)]:
            tile = flight['palette'][c]
            stem = 'undergroundbiomes:' + kind + '_stone_stairs'
            self.assertEqual(tile['item'], f'{stem}@{meta}')
            self.assertEqual(tile['id'], stem + '_south')
            self.assertEqual(tile['properties'], dict(facing='south',half='bottom',shape='straight',type=stone))
            self.assertEqual(tile['count'], n)
        self.assertEqual(len(flight['walk']), 16)
        self.assertEqual({(x,y,z) for x,y,z,lux in flight['walk'] if lux>=8},
                         {(x,min(4,i-1),i-13) for x in (4,5) for i in range(-1,7)})
        ceiling = json.loads((base / 'ceiling.json').read_text())
        air = {(x,y+h,z) for x,y,z,lux in flight['walk'] for h in range(3)}
        self.assertTrue(air.isdisjoint(cells))
        self.assertTrue(air.isdisjoint(tuple(q[:3]) for q in ceiling['blocks']))

    def test_bedroom_wall(self):
        from collections import Counter
        from xml.etree import ElementTree
        base = root / 'kiln-bench'
        wall = json.loads((base / 'lodging.json').read_text())
        self.assertEqual(wall['anchor'], self.plan['anchor'])
        self.assertEqual(wall['axes'], self.plan['axes'])
        self.assertEqual(wall['bounds'], [[3,4,-12],[9,8,-12]])
        cells = {(x,y,z): k for x,y,z,k,_ in wall['blocks']}
        self.assertEqual(len(cells), len(wall['blocks']))
        self.assertEqual(set(cells), {tuple(q[:3]) for q in wall['previous']})
        self.assertEqual(Counter(cells.values()), dict(K=17,B=6,S=4,G=4))
        self.assertEqual({k:v['count'] for k,v in wall['palette'].items()}, Counter(cells.values()))
        opening = {(7,y,-12) for y in range(4,8)}
        self.assertEqual(set(cells), {(x,y,-12) for x in range(3,10) for y in range(4,9)} - opening)
        self.assertEqual({q for q,c in cells.items() if c == 'G'},
                         {(x,y,-12) for x in (4,5) for y in (6,7)})
        self.assertEqual(wall['palette']['K']['properties'], {'type':'black_granite'})
        self.assertEqual(wall['palette']['G']['id'], 'chisel:glass')
        self.assertEqual(wall['palette']['G']['properties'], {'variation':'9'})
        walk = {tuple(q[:3]) for q in wall['walk'] if q[-1] >= 8}
        self.assertEqual(len(walk), 20)
        self.assertTrue({(7,4,z) for z in range(-14,-6)} <= walk)
        self.assertTrue({(x,y+i,z) for x,y,z in walk for i in range(3)}.isdisjoint(cells))
        self.assertEqual(ElementTree.parse(base/'lodging.svg').getroot().get('role'), 'img')

    def test_east_room(self):
        from collections import Counter
        from xml.etree import ElementTree
        base = root / 'kiln-bench'
        east = json.loads((base / 'east-room.json').read_text())
        landing = json.loads((base / 'lodging.json').read_text())
        self.assertEqual(east['anchor'], self.plan['anchor'])
        self.assertEqual(east['axes'], self.plan['axes'])
        self.assertEqual(east['bounds'], [[10,4,-12],[19,8,-12]])
        self.assertEqual(landing['bounds'][1][0]+1, east['bounds'][0][0])
        cells = {(x,y,z): c for x,y,z,c,_ in east['blocks']}
        self.assertEqual(len(cells), len(east['blocks']))
        self.assertEqual(Counter(cells.values()), dict(B=11,S=9,G=10))
        self.assertEqual(set(cells), {tuple(v[:3]) for v in east['previous']})
        self.assertEqual({k:v['count'] for k,v in east['palette'].items()}, Counter(cells.values()))
        for k in east['palette']:
            for key in ('id','meta','properties'):
                self.assertEqual(east['palette'][k][key], landing['palette'][k][key])
        keep = {(x,y,z): v for x,y,z,v in east['preserve']}
        self.assertEqual(len(keep), 20)
        self.assertEqual(set(keep)|set(cells), {(x,y,-12) for x in range(10,20) for y in range(4,9)})
        self.assertEqual({q for q,v in keep.items() if v=='minecraft:air'}, {(16,h,-12) for h in range(4,7)})
        for x in (12,15,17,19):
            for h in range(5,8):
                self.assertEqual(keep[x,h,-12], 'mysticalworld:charred_log[axis=y]')
            self.assertEqual(cells[x,4,-12], 'S')
            self.assertEqual(cells[x,8,-12], 'S')
        self.assertEqual(east['torch_mounts'], [[12,6,-12],[17,6,-12]])
        for x in (10,11,13,14,18):
            self.assertEqual(keep[x,5,-12], 'undergroundbiomes:sedimentary_stone[type=chalk]')
            for h in (6,7):
                self.assertEqual(cells[x,h,-12], 'G')
        walk = {tuple(q[:3]) for q in east['walk'] if q[-1]>=8}
        self.assertEqual(len(walk), 23)
        self.assertTrue({(x,4,-11) for x in range(10,20)} <= walk)
        self.assertTrue({(16,4,z) for z in range(-14,-10)} <= walk)
        self.assertTrue({(x,y+i,z) for x,y,z in walk for i in range(3)}.isdisjoint(cells))
        diagram = ElementTree.parse(base / 'bedrooms.svg').getroot()
        self.assertEqual(diagram.get('role'), 'img')

    def test_terrace(self):
        from collections import Counter
        from xml.etree import ElementTree
        base = root / 'kiln-bench'
        p = json.loads((base/'terrace.json').read_text())
        self.assertEqual(p['anchor'], self.plan['anchor'])
        self.assertEqual(p['axes'], self.plan['axes'])
        self.assertEqual(p['bounds'], [[9,8,-10],[17,8,-6]])
        blocks = {(x,y,z):c for x,y,z,c,_ in p['blocks']}
        self.assertEqual(len(blocks), 45)
        self.assertEqual(len(p['blocks']), 45)
        self.assertEqual(p['counts'], Counter(blocks.values()))
        self.assertEqual(p['counts'], dict(S=6,B=14,L=4,G=21))
        self.assertEqual(p['palette'],dict(G='chisel:glass@9',S='chisel:tyrian@15',B='chisel:tyrian@11',L='chisel:glowstone1@15'))
        self.assertEqual({q for q,c in blocks.items() if c=='G'}, {(x,8,z) for x in range(10,17) for z in range(-9,-6)})
        self.assertEqual({q for q,c in blocks.items() if c=='L'}, {(9,8,-8),(17,8,-8),(11,8,-10),(15,8,-10)})
        self.assertEqual({tuple(q) for q in p['posts']}, {(9,7,-10),(13,7,-10),(17,7,-10),(9,7,-6),(17,7,-6)})
        self.assertTrue(all(blocks[x,y+1,z]=='S' for x,y,z in p['posts']))
        self.assertEqual({(x,y,z) for x,y,z,k in p['previous']}, {q for q,c in blocks.items() if c!='G' and (q[2]!=-6 or q[0] in (9,17))})
        self.assertEqual(len(p['remove_below']),8)
        for x,y,z,k in p['remove_below']:
            self.assertEqual(blocks[x,y+1,z],'B')
            self.assertTrue(k.startswith('minecraft:wooden_slab['))
        if p['status']=='Built':
            self.assertEqual(len({(x,y,z) for x,y,z,n in p['walk'] if n>=8 and y==4}),35)
        self.assertEqual(ElementTree.parse(base/'terrace.svg').getroot().get('role'),'img')

    def test_terrace_structure(self):
        from test_tower_windows import structure
        base = root / 'kiln-bench'
        plan = json.loads((base / 'terrace.json').read_text())
        template = structure(base / 'terrace.nbt')
        self.assertEqual(template['size'], [9, 1, 5])
        self.assertEqual(template['entities'], [])
        self.assertEqual(len(template['blocks']), 45)
        wanted = {(x,y,z):plan['palette'][code] for x,y,z,code,_ in plan['blocks']}
        actual = {}
        for row in template['blocks']:
            point = tuple(a + b for a,b in zip(row['pos'], plan['bounds'][0]))
            tile = template['palette'][row['state']]
            actual[point] = tile['Name'] + '@' + tile['Properties']['variation']
        self.assertEqual(actual, wanted)
        if plan['status'] == 'Built':
            paths = {(x,4,z) for x in range(9,18) for z in (-11,-7,-5)}
            paths.update((x,4,z) for x in (12,14) for z in range(-10,-5))
            self.assertEqual({(x,y,z) for x,y,z,n in plan['walk']}, paths)
            self.assertEqual(len(paths), len(plan['walk']))
            self.assertTrue(all(8 <= n <= 15 for x,y,z,n in plan['walk']))
            self.assertEqual(plan['slab_clearance'], [[9,4,-5,3.5],[17,4,-5,3.5]])

    def test_terrace_bays(self):
        from collections import Counter
        from test_tower_windows import structure
        from xml.etree import ElementTree
        base = root / 'kiln-bench'
        def read(name):
            p = json.loads((base / (name+'.json')).read_text())
            self.assertEqual(self.plan['anchor'], p['anchor'])
            self.assertEqual(self.plan['axes'], p['axes'])
            self.assertEqual(Counter(b[3] for b in p['blocks']), p['counts'])
            data = structure(base / (name+'.nbt'))
            self.assertEqual(data['entities'], [])
            low, high = p['bounds']
            self.assertEqual(data['size'], [b-a+1 for a,b in zip(low,high)])
            self.assertEqual(len(data['blocks']),len(p['blocks']))
            for block, (x,y,z,c,_) in zip(data['blocks'],p['blocks']):
                self.assertEqual([x,y,z], [a+b for a,b in zip(low,block['pos'])])
                state = data['palette'][block['state']]
                self.assertEqual(p['palette'][c], state['Name']+'@'+state['Properties']['variation'])
            return p
        north = read('terrace')
        extra = read('terrace-south')
        full = read('terrace-full')
        inlay = read('inlay')
        passage = read('garden-passage')
        pendants = {(9,7,-6), (17,7,-6)}
        self.assertEqual({tuple(b[:3]) for b in passage['blocks']}, pendants)
        self.assertEqual(passage['palette'], {'L': full['palette']['L']})
        roof = {tuple(b[:3]): b[3] for b in full['blocks']}
        for x,y,z in pendants:
            self.assertEqual(roof[x,y+1,z], 'S')
        self.assertEqual(Counter(row[-1] for row in passage['remove']), {
            'mysticalworld:charred_log@0': 6, 'minecraft:torch@0': 3,
            'divinerpg:workshop_lamp@0': 1, 'chisel:andesite@7': 1})
        self.assertEqual({tuple(r[:3]) for r in passage['remove']},
                         {(x,y,-6) for x in (9,17) for y in range(4,8)} |
                         {(x,6,-6) for x in (8,10,16)})
        self.assertEqual(len(passage['walk']),39)
        self.assertEqual({tuple(r[:3]) for r in passage['walk']},
                         {(x,4,z) for x in range(7,20) for z in range(-7,-4)})
        for x,y,z,level,height in passage['walk']:
            self.assertTrue(8<=level<=15)
            self.assertEqual(height, 3 if (x,y+3,z) in pendants else 4)
        self.assertEqual(inlay['palette'], full['palette'])
        self.assertEqual(inlay['bounds'], [[10,3,-9],[16,3,-3]])
        self.assertEqual(inlay['counts'], dict(B=12,G=1,L=4,S=8))
        self.assertEqual(inlay['lamp_below'], [13,2,-6,'minecraft:glowstone@0'])
        floor = {(x,y,z): c for x,y,z,c,_ in inlay['blocks']}
        self.assertEqual(len(floor),25)
        for (x,y,z),c in floor.items():
            a,b = abs(x-13),abs(z+6)
            self.assertEqual(y,3)
            self.assertLessEqual(a+b,3)
            self.assertEqual(c,'G' if a+b==0 else 'S' if a+b==2 else 'L' if max(a,b)==3 else 'B')
        if inlay['status']=='Built':
            self.assertEqual(len(inlay['light']),25)
            self.assertEqual({(x,y-1,z) for x,y,z,n in inlay['light'] if 8<=n<=15}, set(floor))
        self.assertEqual(ElementTree.parse(base/'inlay.svg').getroot().get('role'),'img')
        self.assertEqual(extra['bounds'], [[9,8,-5],[17,8,-2]])
        self.assertEqual(extra['counts'], dict(B=8,G=21,L=4,S=3))
        self.assertEqual(extra['retain'], [r for r in north['blocks'] if r[2]==-6])
        self.assertEqual(len(extra['retain']),9)
        self.assertEqual(len(extra['remove_below']),8)
        self.assertEqual(len(extra['previous']),15)
        self.assertEqual(full['blocks'],north['blocks']+extra['blocks'])
        self.assertEqual(full['counts'],dict(B=22,G=42,L=8,S=9))
        by_position = {(x,y,z):c for x,y,z,c,_ in full['blocks']}
        self.assertEqual(set(by_position), {(x,8,z) for x in range(9,18) for z in range(-10,-1)})
        for (x,y,z),c in by_position.items():
            self.assertEqual(c,by_position[x,y,-12-z])
        for x,y,z in extra['posts']:
            self.assertEqual(by_position[x,y+1,z],'S')
        for x,y,z,b in extra['remove_below']:
            self.assertEqual(by_position[x,y+1,z],'B')
            self.assertIn('half=top',b)
        self.assertEqual(full['status'],extra['status'])
        if extra['status']=='Built':
            self.assertEqual(len(extra['walk']),35)
            self.assertTrue(all(8<=n<=15 and clear>=3 for x,y,z,n,clear in extra['walk']))
        self.assertEqual(ElementTree.parse(base/'terrace-full.svg').getroot().get('role'),'img')

    def test_rising_lights(self):
        from collections import Counter
        from test_tower_windows import structure
        from xml.etree import ElementTree
        base = root / 'kiln-bench'
        p = json.loads((base / 'rising-lights.json').read_text())
        data = structure(base / 'rising-lights.nbt')
        self.assertEqual(p['anchor'], self.plan['anchor'])
        self.assertEqual(p['axes'], self.plan['axes'])
        self.assertEqual(p['bounds'], [[2,4,-11], [2,10,-6]])
        self.assertEqual(data['size'], [1,7,6])
        self.assertFalse(data['entities'])
        self.assertEqual(len(data['blocks']), 24)
        cells = {(x,y,z): c for x,y,z,c,_ in p['blocks']}
        self.assertEqual(len(cells), 24)
        self.assertEqual(p['counts'], dict(S=8, B=12, L=4))
        self.assertEqual(Counter(cells.values()), p['counts'])
        self.assertEqual(set(cells), {tuple(r[:3]) for r in p['previous']})
        self.assertEqual({k for k,c in cells.items() if c=='L'}, {(2,5+i,-7-i) for i in range(4)})
        keep = {tuple(r[:3]):r[4] for r in p['preserve']}
        self.assertEqual(keep, {(2,5,-6):'arrow', (2,7,-7):'lamp'})
        self.assertTrue(set(cells).isdisjoint(keep))
        for b in data['blocks']:
            q = tuple(i+j for i,j in zip(b['pos'], p['bounds'][0]))
            state = data['palette'][b['state']]
            self.assertEqual(p['palette'][cells[q]], state['Name']+'@'+state['Properties']['variation'])
        self.assertEqual(ElementTree.parse(base/'rising-lights.svg').getroot().get('role'), 'img')
        if p['status']=='Built':
            self.assertEqual({(x,y,z) for x,y,z,t in p['walk'] if 8<=t<=15},
                             {(x,4,z) for x in range(3,7) for z in range(-7,-4)})
