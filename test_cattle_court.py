import json
import unittest
from pathlib import Path

base = Path(__file__).parent / 'hub-service-walk' / 'farming'


class CattleCourt(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((base / 'ranch.json').read_text())

    def test_work_boxes(self):
        plan = self.plan
        bench = json.loads((base / 'west-bench.json').read_text())
        for key in ('origin', 'axes'):
            self.assertEqual(plan[key], bench[key])
        self.assertEqual([a['machine'] for a in plan['addons']], ['feeder','separator'])
        for a in plan['addons']:
            self.assertEqual((a['id'],a['radius']),('industrialforegoing:range_addon@0',1))
        areas = {}
        cells = plan['cells']
        self.assertEqual(set(cells), {'pair', 'calf'})
        for name, machine in plan['equipment'].items():
            x, y, z = machine['at']
            dz = {'north': -1, 'south': 1}[machine['facing']]
            work = 'calf' if name == 'factory' else 'pair'
            self.assertEqual(machine['work'], work)
            lo,hi = plan['work_bounds_inclusive'][name]
            radius = 0 if name=='factory' else 1
            area = {(x+u,y+v,z-dz*w) for u in range(-radius, radius+1)
                    for v in range(2 if radius else 3) for w in range(1,2+2*radius)}
            self.assertEqual(area, {(a,b,c) for a in range(lo[0],hi[0]+1)
                             for b in range(lo[1],hi[1]+1) for c in range(lo[2],hi[2]+1)})
            areas[name] = area
            self.assertTrue(set(map(tuple,cells[work])) <= area)
            if name == 'separator':
                self.assertEqual(machine['landing'], 'calf')
                self.assertEqual(cells['calf'][0], [x,y,z+dz])

        self.assertEqual(areas['feeder'] & areas['separator'],set(map(tuple,cells['pair'])))
        self.assertTrue(areas['factory'].isdisjoint(areas['separator']))

    def test_clearance(self):
        p = self.plan
        low, high = p['floor_bounds']
        blocks = [row['at'] for row in p['equipment'].values()]
        blocks += [row['at'] for row in p['drums'].values()]
        blocks += p['reserve_for_fluid_connections']
        blocks += sum(p['cells'].values(), [])
        self.assertEqual(len(set(map(tuple,blocks))), 15)
        for x,y,z in blocks:
            self.assertTrue(low[0]<x<high[0] and low[2]<z<high[2] and y>low[1])
        x,y,z = p['equipment']['factory']['at']
        for i,(side,fluid) in enumerate([('west','pink_slime'), ('east','meat')]):
            sign = i*2-1
            self.assertEqual(p['drums'][side]['at'], [x+sign*2,y,z])
            self.assertEqual(p['drums'][side]['fluid'],fluid)
            self.assertIn([x+sign,y,z],p['reserve_for_fluid_connections'])

    def test_feed_and_drums(self):
        p=self.plan
        self.assertEqual(p['wheat']['allow'],['minecraft:wheat@0'])
        self.assertEqual(p['wheat']['limit'],2*p['wheat']['target_pairs'])
        self.assertEqual(p['wheat']['duct_count'],24)
        for fluid,path in p['outlets'].items():
            drum=p['drums'][path['side']]
            self.assertEqual(drum['fluid'],fluid)
            self.assertIn(path['duct'],p['reserve_for_fluid_connections'])
            self.assertEqual([2*v for v in path['duct']],
                             [i+j for i,j in zip(drum['at'],p['equipment']['factory']['at'])])

    def test_second_pair(self):
        r=self.plan['second_pair']
        self.assertEqual(r['breeders'],4)
        self.assertEqual(r['adults_after'],r['breeders'])
        self.assertEqual(r['separator'],'AlwaysActive')
        self.assertEqual(r['calves_transferred'],4)
        for fluid,amount in [('pink_slime',80),('meat',50)]:
            self.assertEqual(r['after_mB'][fluid]-r['before_mB'][fluid],
                             r['calves_transferred']*amount)

    def test_four_pairs(self):
        run=self.plan['four_pairs']
        self.assertEqual(run['breeders'], self.plan['wheat']['limit'])
        self.assertEqual(run['adults_after'], run['breeders'])
        self.assertEqual(run['separator'], 'AlwaysActive')
        for fluid, unit in [('pink_slime',80), ('meat',50)]:
            self.assertEqual(run['after_mB'][fluid]-run['before_mB'][fluid], unit*run['calves_transferred'])

    def test_refill_run(self):
        r = self.plan['collector_with_refills']
        produced = r['meat_end_mB'] - r['meat_start_mB'] + r['refill_mB']
        pair = self.plan['first_run']
        self.assertEqual(produced * pair['calves'],
                         r['calf_equivalents'] * pair['millibuckets']['meat'])
        self.assertEqual(r['same_adults'], self.plan['four_pairs']['adults_after'])
        self.assertEqual(round(3600 * r['calf_equivalents'] / r['seconds'], 1), 46.8)
        per_hour = self.plan['wheat']['target_pairs'] * 12 * r['wheat_per_calf']
        self.assertEqual(r['wheat_sample'] / per_hour, 39)

    def test_extended_run(self):
        run = self.plan['extended_run']
        self.assertEqual(run['same_adults'], self.plan['four_pairs']['adults_after'])
        measured = run['meat_end_mB'] - run['meat_start_mB'] + run['refill_mB']
        first = self.plan['first_run']
        self.assertEqual(measured * first['calves'],
                         run['calf_equivalents'] * first['millibuckets']['meat'])
        hourly = 3600 * run['calf_equivalents'] / run['seconds']
        limit = 3600 * self.plan['wheat']['target_pairs'] / run['cooldown_seconds']
        self.assertEqual(round(hourly, 1), 47.6)
        self.assertEqual(round(100 * hourly / limit), 99)

    def test_first_run(self):
        d=self.plan['first_run']
        self.assertEqual((d['adults_after'],d['calves']), (2,2))
        self.assertTrue(d['wheat_refilled'])
        self.assertEqual(d['millibuckets'],{'pink_slime':80*d['calves'],'meat':50*d['calves']})
        self.assertEqual(set(d['millibuckets']),set(self.plan['outlets']))

class CourtDetail(unittest.TestCase):
    def setUp(self):
        self.plan=json.loads((base/'ranch.json').read_text())
        d=self.d=json.loads((base/'ranch-detail.json').read_text())
        self.blocks={}
        x0,h0,z0=d['first']
        x1,h1,z1=d['last']
        self.assertEqual(set(map(int,d['layers'])),set(range(h0,h1+1)))
        for h,layer in d['layers'].items():
            self.assertEqual(len(layer),z1-z0+1)
            for z,row in enumerate(layer,z0):
                self.assertEqual(len(row),x1-x0+1)
                for x,t in enumerate(row,x0):
                    if t!='.':
                        self.assertIn(t,d['palette'])
                        self.blocks[x,int(h),z]=t

    def test_services(self):
        p,d,b=self.plan,self.d,self.blocks
        self.assertEqual(d['origin'],p['origin'])
        self.assertEqual(d['axes'],p['axes'])
        for v in p['equipment'].values():
            x,h,z=v['at']
            self.assertEqual(d['palette'][b[x,h,z]].split('@')[0],v['id'])
            self.assertEqual(b[x,h+1,z],'+')
        for z in range(27,32):
            self.assertEqual(b[16,2,z],'+')
        self.assertEqual(b[16,2,26],'R')
        feed = {(x,-2,27) for x in range(12,18)} | {(16,-1,27)}
        trunk = {(12,-2,z) for z in range(28,35)}
        collector = {(x,-2,30) for x in range(13,16)}
        self.assertEqual(d['palette']['w'], 'enderio:item_item_conduit@0')
        self.assertEqual({q for q,s in b.items() if s=='w'}, feed | trunk | collector | {(12,-2,26)})
        self.assertEqual(b[17,-2,26], 'b')
        self.assertIn({'at':[13,0,30],'facing':'west'}, d['normally_closed'])
        for q in p['cells']['pair']:
            self.assertIsNone(b.get(tuple(q)))
        landing,cover=p['cells']['calf']
        self.assertIsNone(b.get(tuple(landing)))
        self.assertEqual(b[tuple(cover)],'G')

    def test_stalls(self):
        b = self.blocks
        for x in (15,16,17):
            self.assertIn(b[x,-1,28], ('I','B','L'))
            for h in (0,1):
                self.assertNotIn((x,h,28),b)
                if x!=16:
                    self.assertEqual(b[x,h,29], 'qQ'[h] if x == 15 else 'G')
                    self.assertEqual(b[x,h,27],'p' if h else '#')
                self.assertEqual(b[18,h,28],'G')
        self.assertEqual(b[14,0,28],'g')
        self.assertIn({'at':[14,0,28],'facing':'north'},self.d['normally_closed'])
        for x in (14,18):
            for z in (29,30):
                for h in (0,1):
                    self.assertNotIn((x,h,z),b)
        for x in (15,17):
            self.assertEqual([b[x,h,30] for h in (0,1)],['#','G'])

    def test_meat_priority(self):
        r=self.plan['meat_return']
        self.assertEqual(r['at'],self.plan['outlets']['meat']['duct'])
        self.assertEqual(self.blocks[tuple(r['at'])],'D')
        self.assertEqual(r['item'],'enderio:item_liquid_conduit@2')
        self.assertEqual(r['west'],dict(mode='INPUT',signal='IGNORE',round_robin=False))
        self.assertEqual(r['east']['target'],self.plan['drums']['east']['at'])
        x,h,z=r['at']
        self.assertEqual(r['up']['target'],[x,h+1,z])
        self.assertEqual(self.blocks[x,h+1,z],'V')
        self.assertTrue(self.d['palette']['V'].startswith('extrautils2:trashcanfluid@'))
        for side in ('east','up'):
            self.assertEqual(r[side]['mode'],'OUTPUT')
        self.assertGreater(r['east']['priority'],r['up']['priority'])
        t=r['test']
        self.assertEqual(t['recovered_mB'],t['primary_mB']+t['diverted_mB'])
        self.assertGreater(t['final_mB'],t['recovered_mB'])
        self.assertLessEqual(t['final_mB'],r['reserve_mB'])

    def test_separator_window(self):
        for h, half in enumerate(('bottom', 'top')):
            stair = self.d['palette'][self.blocks[15,h,29]]
            self.assertEqual(stair, f'minecraft:quartz_stairs[facing=north,half={half},shape=straight]')
            self.assertNotIn((14,h,29), self.blocks)
        self.assertNotIn((15,2,29), self.blocks)
        self.assertEqual(self.blocks[16,0,29], 'S')

    def test_airlock(self):
        b,d=self.blocks,self.d
        self.assertEqual({k for k,v in b.items() if v=='g'}, {tuple(v['at'])for v in d['normally_closed']})
        self.assertEqual(len(d['normally_closed']),4)
        self.assertEqual(d['slime_cell'],[14,0,32])
        self.assertEqual(d['airlock'],[16,0,32])
        self.assertEqual(b[14,0,31],'W')
        self.assertEqual(d['palette'][b[15,1,32]],'minecraft:stone_slab[half=top,variant=stone]')
        self.assertEqual(b[18,0,31],'E')
        for q in [(13,0,32),(14,0,33)]:
            self.assertEqual(b[q],'#')
        for q in [(15,0,32),(16,0,33)]:
            self.assertEqual(b[q],'g')
        for key in ['airlock','slime_cell','read_drums_from']:
            x,h,z=d[key]
            self.assertIn(b[x,h-1,z],('B','I','L'))
            self.assertNotIn((x,h,z),b)
            if key=='slime_cell':
                self.assertEqual(b[x,h+1,z],'I')
            else:
                self.assertNotIn((x,h+1,z),b)

    def test_court_arch(self):
        b=self.blocks
        for x in (13,19):
            self.assertEqual([b[x,h,34]for h in range(3)],list('amI'))
            self.assertEqual(b[x,1,27],'m')
            self.assertEqual([b[x,2,z]for z in range(27,34)],list('amImIma'))
        for x in range(14,19):
            for y in (0,1):
                self.assertIsNone(b.get((x,y,34)))
        self.assertEqual([b[x,3,34]for x in range(14,19)],list('aILIa'))
        self.assertEqual([b.get((x,2,34),'.')for x in range(13,20)],list('ILI.ILI'))

    def test_ranch_conduits(self):
        lines = json.loads((base/'ranch-lines.json').read_text())
        self.assertEqual(lines['origin'], self.d['origin'])
        self.assertEqual(lines['block'], self.d['palette']['w'])
        paths = {}
        for spec in lines['paths']:
            pts = spec['points']
            self.assertEqual([pts[0],pts[-1]], [spec['start'],spec['end']])
            path = [tuple(pts[0])]
            for start, end in zip(pts, pts[1:]):
                delta = [b-a for a,b in zip(start,end)]
                self.assertEqual(sum(v!=0 for v in delta),1)
                span = max(map(abs,delta))
                for n in range(1,span+1):
                    path.append(tuple(a+n*v//span for a,v in zip(start,delta)))
            self.assertEqual(len(path),spec['count'])
            self.assertEqual(len(set(path)),len(path))
            paths[spec['product']] = path
        self.assertEqual(paths['wheat'][-1],paths['ration'][0])
        self.assertEqual(paths['fertilizer'][-1], paths['pinkSlime'][-1])
        self.assertEqual(paths['ration'][-1],(16,-1,27))
        self.assertEqual(len(set().union(*paths.values())),lines['uniquePositions'])
        self.assertEqual(lines['uniquePositions'],92)
        self.assertEqual(paths['eggs'][:6], [(12,-1,23)] + [(12,-2,z) for z in range(23,28)])
        self.assertEqual(paths['eggs'][-1], (39,-4,-5))
        self.assertTrue(set(paths['eggs'][5:]) <= set(paths['fertilizer']))
        local = {q for path in paths.values() for q in path
                 if 12<=q[0]<=20 and -2<=q[1]<=3 and 26<=q[2]<=34}
        self.assertEqual(local, {q for q,c in self.blocks.items() if c=='w'})
        ports = {(tuple(p['at']),p['face']):p for p in lines['ports']}
        self.assertEqual(ports[paths['wheat'][-1],'up']['insert'],'yellow')
        self.assertEqual(ports[paths['ration'][0],'up']['extract'],'lime')
        self.assertEqual(ports[paths['ration'][-1],'up']['insert'],'lime')
        for name,side in [('fertilizer','north'),('pinkSlime','south'),('eggs','up')]:
            self.assertEqual(ports[paths[name][0],side]['extract'],'white')
