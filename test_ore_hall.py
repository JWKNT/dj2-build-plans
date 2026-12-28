from pathlib import Path
from collections import Counter
from itertools import product
from xml.etree import ElementTree
import json
import unittest


def cells(box):
    return set(product(*(range(a, b + 1) for a, b in zip(*box))))


def next_to(pos):
    for dim in range(3):
        for n in (-1, 1):
            q = list(pos)
            q[dim] += n
            yield tuple(q)


def reachable(points, start):
    touched = {start}
    queue = [start]
    while queue:
        for v in next_to(queue.pop()):
            if v in points and v not in touched:
                touched.add(v)
                queue.append(v)
    return touched


class OreHall(unittest.TestCase):
    def setUp(self):
        root = Path(__file__).parent / 'ore-hall'
        self.d = json.loads((root / 'layout.json').read_text())
        self.shell = json.loads((root / 'deck.json').read_text())
        self.grid = {tuple(r[:3]):r[3] for r in self.shell['blocks']}
        self.slots = {tuple(r[:3]) for r in self.d['slots']}
        self.wire = {tuple(r[:3]) for r in self.d['conduits']}
        self.machines = set(map(tuple, self.d['equipment'].values()))
        self.drawers = set(map(tuple, self.d['drawers']))
        ElementTree.parse(root / 'plan.svg')

    def test_envelope(self):
        self.assertEqual(len(self.grid), len(self.shell['blocks']))
        self.assertEqual(Counter(self.grid.values()), self.shell['counts'])
        self.assertEqual(len(self.slots),36)
        self.assertEqual(len(self.drawers),13)
        self.assertFalse(self.grid.keys() & (self.machines | self.slots | self.wire | self.drawers))
        self.assertFalse(self.wire & (self.slots | self.machines | self.drawers))
        self.assertEqual(len(self.slots & self.machines),4)
        self.assertTrue(cells(self.d['deck']) <= self.grid.keys())
        self.assertEqual(len([1 for x,y,z in self.grid if y==-7]), 273)

    def test_traffic(self):
        walks = set().union(*map(cells,self.d['walk'].values()))
        self.assertFalse(walks & (self.grid.keys() | self.slots | self.wire | self.machines | self.drawers))
        self.assertTrue(all((x,-7,z) in self.grid for x,y,z in walks))
        path = walks.union(*map(cells,self.d['access'].values()))
        feet = {p for p in path if p[1]==-6}
        self.assertEqual(reachable(feet,(-8,-6,43)),feet)
        for x,y,z,face in self.d['slots']:
            self.assertIn((x,-6,z + (-1 if face=='north' else 1)),feet)
        for x,y,z in self.drawers:
            self.assertIn((x-1,-6,z),feet)

    def test_ports(self):
        self.assertEqual(len(self.wire),35)
        self.assertEqual(reachable(self.wire,next(iter(self.wire))),self.wire)
        power = {tuple(r[:3]) for r in self.d['conduits'] if 'energy' in r[3]}
        self.assertEqual(len(power),30)
        self.assertEqual(reachable(power,next(iter(power))),power)
        dirs = {'south':(0,0,1),'north':(0,0,-1),'up':(0,1,0)}
        for name,face,*_ in self.d['ports']:
            q = tuple(a+b for a,b in zip(self.d['equipment'][name],dirs[face]))
            self.assertIn(q,power if name in ('mill','furnace') else self.wire)

    def test_east_clearance(self):
        east = self.d['eastBay']
        self.assertEqual(east['rest'], 'off')
        self.assertEqual(east['front'], 'south')
        left, right = east['buffers']
        mx,my,mz = east['mill']
        self.assertEqual((left,right),([mx-1,my,mz],[mx+1,my,mz]))
        for p in [left,east['mill'],right]:
            self.assertIn(p+['south'],self.d['slots'])
            self.assertIn([p[0],my,mz-1,'item + energy'],self.d['conduits'])
        self.assertEqual(east['switch'],[left[0],my+1,mz-1])
        self.assertEqual(east['support'],[left[0],my+2,mz-1])
        walks=set().union(*map(cells,self.d['walk'].values()))
        for tag in ('switch','support'):
            self.assertNotIn(tuple(east[tag]),walks | self.wire | self.grid.keys() | self.slots)

    def test_crystal_channels(self):
        east = self.d['eastBay']
        self.assertEqual(east['ports'], [
            [12, 'INPUT', 'ON', None, 'red'],
            [13, 'IN_OUT', 'IGNORE', 'red', 'purple'],
            [14, 'OUTPUT', 'NEVER', 'purple', None]])
        self.assertEqual(east['filters'], [[12,'extract'], [13,'insert']])
        self.assertTrue(east['matchMetadata'])
        self.assertEqual(east['portFace'], 'south')
        self.assertEqual((east['portSouth'],east['portLevel']),(42,-6))
        west={row[3] for row in self.d['ports']}
        self.assertFalse({'red','purple'} & west)
        self.assertEqual([v[0] for v in east['signs']], [[12,-4,44],[14,-4,44]])
        for pos,lines in east['signs']:
            self.assertEqual(len(lines),4)
            self.assertTrue(all(len(line)<=15 for line in lines))
            self.assertIn((pos[0],pos[1],pos[2]-1),self.grid)
        self.assertEqual(east['whitelist'], [
            'appliedenergistics2:material@0','appliedenergistics2:material@7','minecraft:quartz@0'])
        sample = east['trial']
        self.assertEqual(sample['input'],east['whitelist'][0])
        self.assertEqual(sample['energy'],500000)
        self.assertEqual(sample['out'],'appliedenergistics2:material@2')
        self.assertGreaterEqual(sample['amount'],sample['count'])
        ElementTree.parse(Path(__file__).parent / 'ore-hall' / 'quartz.svg')

    def test_nether_quartz_trial(self):
        mill = self.d['eastBay']
        trial = mill['netherTrial']
        self.assertEqual(trial['input'], mill['whitelist'][2])
        self.assertEqual(trial['out'], 'appliedenergistics2:material@3')
        self.assertEqual((trial['count'], trial['amount']), (12, 16))
        self.assertEqual(trial['energy'], 500000)
        self.assertTrue(0 < trial['ballPermille'] <= 1000)

    def test_controls(self):
        controls = self.d['controls']
        lever = tuple(controls['intakeLever'])
        feed = tuple(controls['powerConnector'])
        walks = set().union(*map(cells,self.d['walk'].values()))
        for pos in (lever, feed):
            self.assertNotIn(pos, self.grid.keys() | self.wire | self.slots | walks | self.drawers)
        x, y, z = self.d['equipment']['receive']
        self.assertEqual(lever, (x-1, y, z-1))
        self.assertIn((x,y,z-1), self.wire)
        self.assertIn((x-1,y-1,z-1), self.grid)
        self.assertEqual(controls['rest'], 'on')
        self.assertEqual(controls['feedFace'], 'west')
        x, y, z = feed
        self.assertIn([x-1,y,z,'item + energy'], self.d['conduits'])
        self.assertGreater(self.d['firstBatch']['smelterPriority'], self.d['firstBatch']['holdPriority'])

    def test_garden(self):
        path = Path(__file__).parent / 'ore-hall' / 'garden-lights.json'
        blocks = json.loads(path.read_text())['blocks']
        pattern = {tuple(r[:3]):r[3] for r in blocks}
        self.assertEqual(len(blocks), 18)
        self.assertEqual(len(pattern), 18)
        self.assertFalse(pattern.keys() & (self.wire | self.grid.keys() | self.slots | self.drawers))
        for z in (38, 43):
            self.assertEqual(pattern[16, -1, z], 'divinerpg:workshop_lamp@0')
            for x, j in product(range(15, 18), range(z-1, z+2)):
                if x != 16 or j != z:
                    self.assertEqual(pattern[x, -1, j], 'chisel:tyrian@11' if x != 16 and j != z else 'chisel:tyrian@13')

    def test_tin_path(self):
        root = Path(__file__).parent / 'ore-hall'
        wall = json.loads((root / 'east-wall.json').read_text())
        doc = ElementTree.parse(root / 'flow.svg')
        labels = set(doc.getroot().itertext())
        self.assertIn('Iron · Tin · Copper', labels)
        self.assertIn('Silver · Lead', labels)
        self.assertIn('Ten dust types', labels)
        self.assertIn('Aluminum · Osmium · Gold · Nickel', labels)
        self.assertIn('Nine ores', labels)
        self.assertTrue(any(label.endswith('Copper · Silver · Tin · Iron · Nickel · Lead · Gold · Osmium · Aluminum · Platinum')
                            for label in labels))
        for key in ['thermalfoundation:material@0', 'thermalfoundation:material@65']:
            self.assertIn(key, wall['dusts'])
        self.assertEqual(self.d['tinTest']['ore'], 8)
        self.assertEqual(self.d['tinTest']['tinIngots'], 16)
        self.assertEqual(self.d['tinTest']['ironIngots'], 1)
        self.assertEqual(self.d['tinTest']['overflow'], [])
        self.assertEqual(self.d['controls']['rest'], 'on')

    def test_me_intake(self):
        order = self.d['meOrders']
        x, y, z = self.d['equipment']['receive']
        self.assertEqual(order['input'], [x,y,z])
        self.assertEqual(order['interface'], [x,y+1,z])
        self.assertEqual(order['slots'], 117)
        self.assertEqual(order['return'], dict(at=[x+1,y+1,z], face='west', color='blue',
                         insert=True, extract=False, priority=1, millFace='disabled'))
        self.assertEqual(order['mode'], 'processing')
        self.assertEqual(len(order['patterns']), 3)
        for ore, n, metal, amount in order['patterns']:
            self.assertIn(ore, self.d['intakeWhitelist'])
            self.assertEqual((n,amount), (1,2))
        self.assertEqual(len({p[2] for p in order['patterns']}), 3)
        for start, path, end, size in [
            (order['tunnel'], order['denseSmart'], [-1,-2,20], 6),
            (order['branchFrom'], order['fluixGlass'], order['interface'], 7)
        ]:
            self.assertEqual(len(set(map(tuple,path))), size)
            for a,b in zip([start]+path, path+[end]):
                self.assertIn(tuple(b),next_to(tuple(a)))
        c = order['channels']
        self.assertEqual(c['trunk'], c['up'] + c['down'])
        self.assertEqual(c['trunk'], 9)
        self.assertLessEqual(max(c['up'], c['down']), 8)

    def test_storage_spur(self):
        root = Path(__file__).parent / 'ore-hall'
        spur = json.loads((root / 'storage-spur.json').read_text())
        path = [tuple(spur['existing'])]
        for turn in spur['bendsAndEnd']:
            self.assertEqual(sum(a != b for a, b in zip(path[-1], turn)), 1)
            while path[-1] != tuple(turn):
                path.append(tuple(a + (a < b) - (a > b) for a, b in zip(path[-1], turn)))
        self.assertEqual(len(path)-1, spur['count'])
        self.assertEqual(len(set(path)), len(path))
        self.assertEqual(set(path) & (self.wire | self.machines | self.drawers | self.grid.keys()), {path[-1]})
        self.assertEqual(spur['bus']['at'], self.d['equipment']['storage bus'])
        self.assertEqual(spur['bus']['access'], 'Extract Only')
        self.assertEqual(spur['bus']['face'], 'west')
        x, y, z = path[-1]
        self.assertEqual([x-1, y, z], self.d['equipment']['drawer controller'])
        self.assertEqual(spur['controller'], [x-1, y, z])
        self.assertEqual([r[2:4] for r in self.d['ports'] if r[0] == 'hold'],
                         [['insert', 'brown'], ['extract', 'brown']])

    def test_wall(self):
        root = Path(__file__).parent / 'ore-hall'
        ElementTree.parse(root / 'east-wall.svg')
        wall = json.loads((root / 'east-wall.json').read_text())
        drawers = {tuple(row[:3]):row[3] for row in wall['drawers']}
        self.assertEqual(set(drawers), self.drawers)
        self.assertEqual({k for k in drawers.values() if k}, set(wall['ingots']))
        self.assertEqual(len(wall['dusts']), len(wall['ingots']))
        self.assertEqual(wall['retryDusts'], wall['dusts'])
        self.assertEqual(self.d['intakeWhitelist'], wall['rawOres'])
        self.assertEqual(wall['rawOres'], ['minecraft:iron_ore@0'] +
                         ['thermalfoundation:ore@' + str(i) for i in (1, 0, 2, 3, 4)] +
                         ['mekanism:oreblock@0', 'minecraft:gold_ore@0', 'thermalfoundation:ore@5'])
        self.assertEqual(wall['dusts'], ['thermalfoundation:material@' + str(i)
                                         for i in (0, 65, 69, 64, 66, 67, 1)] +
                         ['mekanism:dust@2','thermalfoundation:material@68','thermalfoundation:material@70'])
        self.assertEqual(wall['ingots'], ['minecraft:iron_ingot@0'] +
                         ['thermalfoundation:material@' + str(i) for i in (129, 133, 128, 130, 131)]
                         + ['minecraft:gold_ingot@0', 'mekanism:ingot@1',
                            'thermalfoundation:material@132','thermalfoundation:material@134'])
        self.assertEqual({q for q, v in drawers.items() if v}, {(18,-6,z) for z in range(37,44)}
                         | {(18,-5,z) for z in range(41,44)})
        self.assertEqual([drawers[18,-5,z] for z in range(41,44)], wall['ingots'][-3:])
        new = self.d['upperTrials']
        self.assertEqual([r['ore'] for r in new], wall['rawOres'][-4:])
        for r,i in zip(new, [8,7,6,2]):
            self.assertGreaterEqual(r['delta'][wall['ingots'][i]], 2*r['count'])
            self.assertTrue(all(k in wall['ingots'] for k in r['delta']))
            for k,n in r['other']:
                self.assertIn(k, ['minecraft:cobblestone@0','thermalfoundation:material@866'])
                self.assertGreater(n,0)
        trial = self.d['platinumTrial']
        self.assertFalse(trial['intake'])
        self.assertEqual(trial['buffer'],'hold')
        self.assertEqual(trial['input'],[wall['retryDusts'][-1],2])
        self.assertEqual(drawers[tuple(trial['drawer'])],wall['ingots'][-1])
        self.assertEqual(trial['after']-trial['before'],trial['input'][1])
        self.assertEqual(wall['smelterMode'], 'FURNACE')
        self.assertTrue(wall['locked'])
        self.assertFalse(wall['void'])
        self.assertEqual(wall['controller'], self.d['equipment']['drawer controller'])
        self.assertEqual(wall['front'], 'west')
        drawer, controller = wall['drawerFinish'], wall['controllerFinish']
        self.assertEqual(drawer['block'], 'framedcompactdrawers:framed_compact_drawer@0')
        self.assertEqual(controller['block'], 'framedcompactdrawers:framed_drawer_controller@2')
        self.assertEqual([drawer[k] for k in ('sides', 'trim', 'front')],
                         ['chisel:tyrian@11', 'chisel:tyrian@13', 'chisel:tyrian@15'])
        self.assertEqual([controller[k] for k in ('front', 'trim', 'sides')],
                         [drawer[k] for k in ('sides', 'trim', 'front')])
        trim = {tuple(row[:3]):row[3] for row in wall['trim']}
        self.assertEqual(len(trim),10)
        pair = wall['recovery']
        self.assertEqual(len(trim) + len(pair['drawers']),12)
        self.assertEqual(pair['drawers'], [[18,-4,39,'thermalfoundation:material@866'],
                                           [18,-4,41,'minecraft:cobblestone@0']])
        self.assertEqual(pair['finish'],dict(drawer,block='storagedrawers:customdrawers@0'))
        self.assertTrue(pair['locked'])
        self.assertFalse(pair['void'])
        self.assertEqual(pair['capacityEach'],2048)
        for x,y,z,material in pair['drawers']:
            self.assertNotIn((x,y,z),trim)
            trim[x,y,z]=pair['finish']['block']
            self.assertIn((x,y-1,z),self.drawers)
            self.assertEqual(trim[x,y,z+(-1 if z<40 else 1)],'divinerpg:workshop_lamp@0')
        self.assertFalse(trim.keys() & (self.drawers | self.grid.keys() | self.wire | self.machines | self.slots))
        self.assertTrue(all(trim[x,y,80-z]==k for (x,y,z),k in trim.items()))
        self.assertFalse(trim.keys() & set().union(*map(cells,self.d['walk'].values())))

    def test_recovery_ports(self):
        pair = self.d['recovery']
        x,y,z = pair['conduit']
        self.assertIn((x,y,z),self.wire)
        self.assertEqual([x,y-1,z], self.d['equipment']['drawer controller'])
        self.assertEqual((x,y,z),(18,-4,40))
        self.assertEqual(pair['extraChannels'],0)
        self.assertEqual(pair['overflow'],'hold')
        self.assertEqual(set(pair['ports']),{'north','south','down'})
        for side in ('north','south'):
            self.assertEqual(pair['ports'][side],dict(color='brown',priority=1,mode='insert',extract=False))
        down = pair['ports']['down']
        self.assertEqual((down['color'],down['mode'],down['extract']),('blue','insert',False))
        sample = pair['trial']
        self.assertEqual(sample['ore'],'thermalfoundation:ore@5')
        self.assertEqual(sample['count'],3)
        self.assertGreaterEqual(sample['nickel'],2*sample['count'])
        self.assertGreater(sample['cobbleDelta'],0)
        self.assertEqual(sample['cinnabarDelta'],0)
        self.assertEqual(sample['overflow'],[])

    def test_garden_lift(self):
        root = Path(__file__).parent / 'ore-hall'
        lift = json.loads((root / 'garden-lift.json').read_text())
        lower, upper = lift['pads']
        self.assertEqual(lower[3], upper[3])
        self.assertEqual(lower[3], 'openblocks:elevator@8')
        self.assertEqual(self.shell['palette'][self.grid[tuple(lower[:3])]], lift['replace'])
        x, y, z = lower[:3]
        self.assertEqual(upper[:3], [x, y + 7, z])
        shaft = cells(lift['clear'])
        self.assertEqual(shaft, {(x, y + h, z) for h in (1, 2)})
        self.assertEqual([r[:4] for r in lift['signs']],
                         [[x, y+3, z, 'south'], [x, upper[1]+3, z, 'north']])
        for p, sign in zip(lift['pads'], lift['signs']):
            shaft.update((x, p[1]+h, z) for h in (1, 2))
            self.assertNotIn(tuple(sign[:3]), shaft)
            self.assertEqual(len(sign[4:]), 4)
            self.assertTrue(all(len(line) <= 15 for line in sign[4:]))
        lights = json.loads((root / 'garden-lights.json').read_text())
        occupied = {tuple(r[:3]) for r in lights['blocks']} | self.slots | self.machines | self.wire
        for pad, (a, b, c) in zip(lift['pads'], lift['approaches']):
            self.assertIn((a, b, c), next_to((x, pad[1] + 1, z)))
            self.assertEqual(b, pad[1] + 1)
            shaft.update([(a, b, c), (a, b+1, c)])
        self.assertFalse(shaft & (occupied | self.grid.keys() | self.drawers))

    def test_light(self):
        # Conservative path estimate. Count even glass and the future bays as opaque.
        free = cells([[-1,-6,35],[19,-2,47]]) - self.grid.keys() - self.wire - self.machines - self.slots - self.drawers
        seen = {p for p,c in self.grid.items() if c=='L'}
        for _ in range(7):
            seen.update({q for p in seen for q in next_to(p) if q in free})
        walk = set().union(*map(cells,self.d['walk'].values()))
        self.assertEqual({p for p in walk if p[1]==-6}-seen,set())
