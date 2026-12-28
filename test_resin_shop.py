import json
from collections import Counter
from pathlib import Path
import unittest

def cells(layer):
    x,y,z = layer['first']
    return {(x+i,y,z+j):c for j,row in enumerate(layer['rows'])
            for i,c in enumerate(row) if c != '.'}

class ResinShop(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root = Path(__file__).parent / 'hub-service-walk/farming'
        cls.plan = json.loads((root / 'resin-shop.json').read_text())
        base = json.loads((root / cls.plan['shared_walk']).read_text())
        cls.service = base['service']
        cls.main = cells(base['layers']['workshop walk -1'])
        cls.floor = cells(cls.plan['layers']['floor'])
        cls.rails = cells(cls.plan['layers']['guards'])

    def test_materials(self):
        self.assertEqual(Counter(self.floor.values()),dict(G=39,D=43,L=19,C=2))
        self.assertEqual(Counter(self.rails.values()),dict(V=16,D=2))
        self.assertFalse(self.floor.keys() & self.main.keys())
        self.assertEqual(len(self.main),33)
        self.assertEqual(set(self.plan['palette']),set(self.floor.values()) | set(self.rails.values()))

    def test_resin_stripe(self):
        from test_tower_windows import structure
        stripe = structure(Path(__file__).parent / "hub-service-walk/farming/resin-stripe.nbt")
        self.assertEqual(stripe['size'], [1, 1, 4])
        self.assertEqual([self.floor[-5,-1,i] for i in range(17,21)], list('LCCL'))
        self.assertEqual([b['pos'] for b in stripe['blocks']], [[0,0,i] for i in range(4)])
        for i, block in enumerate(stripe['blocks']):
            actual = stripe['palette'][block['state']]
            k = self.floor[-5,-1,i+17]
            self.assertEqual(actual['Name'], self.plan['palette'][k].split('@')[0])
            self.assertEqual(actual['Properties'], {'color':'cyan'} if k=='C' else {'variation':'15'})

    def test_installed_deck(self):
        root = Path(__file__).parent / 'hub-service-walk/farming'
        d = json.loads((root / 'resin-deck.json').read_text())
        self.assertEqual(d['origin'], self.plan['origin'])
        self.assertEqual(d['first'], [-7,-1,13])
        self.assertEqual(len(d['rows']), 11)
        self.assertTrue(all(len(row) == 15 for row in d['rows']))
        self.assertEqual(Counter(''.join(d['rows'])), d['counts'])
        self.assertEqual(set(d['counts']), set(d['floor']) | set(d['preserve']))
        deck = cells(d)
        self.assertEqual([deck[-5,-1,i] for i in range(17,21)], list("LCCL"))
        self.assertEqual("".join(deck[0,-1,s] for s in range(13,21)), "GGGGLGGL")
        self.assertTrue(all(deck[x,-1,13] == 'T' for x in range(-4,0)))
        self.assertEqual(d['counts']['P'], 18)
        self.assertEqual(d['counts']['E'], 4)
        self.assertEqual({q for q, k in deck.items() if k == 'A'},
                         {(-6,-1,z) for z in range(16,21)})
        self.assertEqual(d['floor']['A'], 'chisel:tyrian@13')
        self.assertTrue(all(deck[-4,-1,z] == 'T' for z in range(15,22)))

    def test_infill(self):
        from test_tower_windows import structure
        root = Path(__file__).parent / 'hub-service-walk/farming'
        d = json.loads((root / 'slot-infill.json').read_text())
        deck = json.loads((root / 'resin-deck.json').read_text())
        old = json.loads((root / 'timber-wire.json').read_text())
        self.assertEqual(old['status'], 'retired')
        active = json.loads((root / old['replacement']).read_text())
        floor = cells(deck)
        grid = {(x,y,z):k for x,y,z,k,_ in d['blocks']}
        self.assertEqual(len(grid), 12)
        self.assertEqual(Counter(grid.values()), dict(G=6,L=2,T=4))
        self.assertTrue(all(floor[p] == k for p,k in grid.items()))
        for branch in ['trunk','gathererBranch','sowerBranch','stationBranch','birchCable','acaciaCable']:
            self.assertFalse(grid.keys() & set(map(tuple,active[branch])))
        self.assertFalse(grid.keys() & set(map(tuple,self.plan['timber_duct_below_walk'])))
        self.assertEqual({(x,y,z) for x,y,z,k in d['removeAfterPaving']},
                         {p for p in self.rails if p[0] >= 0})
        self.assertGreaterEqual(d['aisle']['minimum'],8)
        t = structure(root / 'slot-infill.nbt')
        self.assertEqual(t['size'], [5,1,8])
        self.assertFalse(t['entities'])
        for block in t['blocks']:
            x,y,z = block['pos']
            k = grid.pop((x-4,y-1,z+13))
            name,meta = deck['floor'][k].split('@')
            self.assertEqual(t['palette'][block['state']],
                             dict(Name=name, Properties=dict(variation=meta)))
        self.assertFalse(grid)

    def test_services(self):
        wire = set(map(tuple,self.plan['timber_mv_clearance']))
        duct = set(map(tuple,self.plan['timber_duct_below_walk']))
        self.assertTrue(duct <= set(map(tuple,self.service['timber_return']['branch'])))
        self.assertFalse((wire | duct) & (self.floor.keys() | self.rails.keys() | self.main.keys()))
        self.assertFalse(wire & duct)
        for z in range(14,21):
            self.assertNotIn((0,-1,z),self.floor)
            self.assertEqual([self.rails[x,0,z] for x in (-1,1)],['V','V'])
        self.assertEqual([self.rails[x,0,21] for x in (-1,0,1)],['D','V','D'])

    def test_clear_path(self):
        deck = self.floor.keys() | self.main.keys()
        self.assertTrue(all((x,y-1,z) in deck for x,y,z in self.rails))
        path = set(tuple(p) for points in self.plan['passages'].values() for p in points)
        self.assertEqual(len(path),28)
        self.assertFalse(path & self.rails.keys())
        self.assertTrue(all((x,y-1,z) in deck for x,y,z in path))
        reachable = set()
        todo = [(2,0,13)]
        while todo:
            x,y,z = todo.pop()
            if (x,y,z) in reachable or (x,y,z) in self.rails or (x,y-1,z) not in deck:
                continue
            reachable.add((x,y,z))
            todo.extend((x+a,y,z+b) for a,b in [(1,0),(-1,0),(0,1),(0,-1)])
        self.assertEqual(len(reachable),len(deck)-len(self.rails))

    def test_window_frame(self):
        frame = {q:k for layer in self.plan['windows'].values() for q,k in cells(layer).items()}
        self.assertEqual(Counter(frame.values()),dict(G=8,D=50,L=12,V=48))
        occupied = self.main.keys() | self.floor.keys() | self.rails.keys()
        services = self.plan['timber_mv_clearance'] + self.plan['timber_duct_below_walk']
        self.assertFalse(frame.keys() & (occupied | set(map(tuple,services))))
        for (x,y,z),k in frame.items():
            if y >= 0:
                self.assertIn((x,y-1,z),self.floor.keys() | frame.keys())
            if y == 0:
                self.assertEqual(k,frame[x,1,z])
                self.assertEqual(k=='D',frame[x,2,z]=='L')
        for route in self.plan['passages'].values():
            for x,y,z in route:
                self.assertTrue(all((x,h,z) not in frame for h in range(y,y+3)))

    def test_glazed_walk(self):
        frame = {q for layer in self.plan['windows'].values() for q in cells(layer)}
        deck = self.main.keys() | self.floor.keys() | {q for q in frame if q[1]==-1}
        free = {(x,0,z) for x,y,z in deck if (x,0,z) not in frame | self.rails.keys()}
        todo = [(2,0,13)]
        while todo:
            q = todo.pop()
            if q in free:
                free.remove(q)
                x,y,z=q
                todo.extend((x+u,y,z+v) for u,v in [(1,0),(-1,0),(0,1),(0,-1)])
        self.assertFalse(free)

    def test_bench_services(self):
        root = Path(__file__).parent / 'hub-service-walk/farming'
        bench = json.loads((root / 'east-bench.json').read_text())
        self.assertEqual(bench['origin'], self.plan['origin'])
        self.assertEqual(bench['axes'], self.plan['axes'])
        cables = list(map(tuple, bench['power']['basic_universal_cable']))
        ducts = list(map(tuple, bench['water']['fluid_conduit']))
        machines = [tuple(row[:3]) for row in bench['row']]
        hydrogen = list(map(tuple, bench['hydrogen_tubes']))
        self.assertEqual((len(cables),len(ducts),len(hydrogen)),(11,9,4))
        self.assertEqual(set(cables) & self.floor.keys(), {(5,-1,z) for z in range(14,23)})
        paths = [[tuple(bench['power']['connector'])] + cables,
                 [tuple(bench['water']['tee'])] + ducts + [machines[0]],
                 [machines[0]] + hydrogen + [machines[1]]]
        for path in paths:
            for a, b in zip(path, path[1:]):
                self.assertEqual(sum(abs(i-j) for i,j in zip(a,b)),1)
        for x,y,z in machines:
            self.assertIn((x,y-1,z),cables)
        self.assertEqual(bench['dosing_access'],[5,1,17])
        self.assertEqual(bench['row'][3:], [[5,0,19,'Chemical Crystallizer'],[5,0,20,'Vat'],
                                             [5,0,21,'Fluid Transposer'],[5,0,22,'Magma Crucible']])
        self.assertEqual(machines, [(5,0,z) for z in range(16,23)])
        self.assertFalse(bench['spare_bays'])
        self.assertEqual(bench['dosing_tank']['at'], bench['dosing_access'])
        self.assertEqual(bench['transposer_mode'], 'fill')
        self.assertEqual([m['south'] for m in bench['casting_pair']], [22,21])
        self.assertTrue(all(m['auto_output'] and not m['auto_input'] for m in bench['casting_pair']))
        self.assertEqual(bench['water']['item'],'enderio:item_liquid_conduit@0')
        self.assertEqual(bench['water']['tee'],[6,-3,16])
        self.assertEqual(ducts[2:6],[(6,h,14) for h in range(-2,2)])
        isolation = bench['water_isolation']
        self.assertEqual(tuple(isolation['at']),ducts[-1])
        self.assertEqual((isolation['face'],isolation['mode']),('south','disabled'))
        x,y,z = ducts[-1]
        self.assertEqual([x,y,z+1],bench['dosing_access'])
        positions = machines + cables + ducts + hydrogen
        positions.extend(tuple(bench[k]) for k in ('landing','dosing_access'))
        positions.append(tuple(bench['power']['connector']))
        for key in ('front_aisle','rear_access','spare_bays'):
            positions.extend(map(tuple,bench[key]))
        self.assertEqual(len(positions),len(set(positions)))
        windows = {q:k for layer in self.plan['windows'].values() for q,k in cells(layer).items()}
        changes = {(x,y,z):k for x,y,z,k in bench['water']['replaces']}
        self.assertEqual(changes,{(6,-1,14):'G',(6,0,14):'V',(6,1,14):'V'})
        self.assertEqual(set(positions) & windows.keys(),{(6,0,14),(6,1,14)})
        shell = {**self.floor, **windows}
        self.assertEqual({q:shell[q] for q in ducts if q in shell},changes)
        self.assertEqual(bench['front_aisle'],[[4,0,z] for z in range(15,23)])

    def test_west_bench(self):
        root = Path(__file__).parent / 'hub-service-walk/farming'
        b = json.loads((root / 'west-bench.json').read_text())
        self.assertEqual((b['origin'],b['axes']), (self.plan['origin'],self.plan['axes']))
        p, t, w, l = (b[k] for k in ('power','birch','water','latex'))
        cable = p['basic_universal_cable']
        tree, processor, west = [row[:3] for row in b['machines']]
        paths = [[p['connector']] + cable,
                 [cable[-2], p['processor_branch'], processor],
                 [cable[5], t['energy_acceptor'], t['cable']],
                 [t['tee']] + t['item_conduit'] + [t['locked_drawer'], t['cable'], t['log'], tree],
                 [tree] + l['ender_fluid_conduit'] + [processor],
                 [t['log'], west, l['ender_fluid_conduit'][0]],
                 [w['tee']] + w['fluid_conduit'] + [processor]]
        for path in paths:
            for a, z in zip(path, path[1:]):
                self.assertEqual(sum(abs(i-j) for i,j in zip(a,z)),1)
        self.assertEqual(l['extract']['at'],l['ender_fluid_conduit'][0])
        self.assertEqual(l['extract']['faces'], ['east','north'])
        self.assertEqual(l['insert'], dict(at=l['ender_fluid_conduit'][-1], face='east'))
        self.assertEqual(t['tee'], w['tee'])
        self.assertEqual(t['item_conduit'][:2], w['fluid_conduit'][:2])
        self.assertEqual(west,[t['log'][0]-1,*t['log'][1:]])
        self.assertEqual(west,[l['extract']['at'][0],0,l['extract']['at'][2]-1])
        self.assertEqual(t['log'],[tree[0],tree[1],tree[2]-1])
        pts = {tuple(q) for path in paths for q in path}
        placed = [p['connector'], *cable, p['processor_branch'], tree, processor, west,
                  t['energy_acceptor'], t['cable'], t['locked_drawer'], t['log'],
                  *t['item_conduit'], *w['fluid_conduit'], *l['ender_fluid_conduit']]
        self.assertEqual(len(pts),len(placed)-1)  # common tee and two shared bundles
        self.assertEqual((len(cable)+1,len(w['fluid_conduit'])),(11,9))
        self.assertEqual(pts & self.rails.keys(), {(-1,0,20)})
        for x,y,z,k in w['replaces']:
            self.assertEqual((self.rails if y==0 else self.floor)[x,y,z], k)
            self.assertIn([x,y,z], w['fluid_conduit'])
        self.assertFalse(pts & set(map(tuple,self.plan['timber_mv_clearance'])))
        for layer in self.plan['windows'].values():
            self.assertFalse(pts & cells(layer).keys())
        self.assertFalse({(-4,0,z) for z in range(15,23)} & pts)
        for a in w['fluid_conduit']:
            for z in l['ender_fluid_conduit']:
                self.assertGreater(sum(abs(i-j) for i,j in zip(a,z)),1)

    def test_west_finishing(self):
        root = Path(__file__).parent / 'hub-service-walk/farming'
        b = json.loads((root / 'west-bench.json').read_text())
        p, f = b['power'], b['finishing']
        line = [b['machines'][1][:3], *f['item_conduit'], f['rubber_drawer'],
                f['furnace'], f['plastic_drawer']]
        for a, z in zip(line, line[1:]):
            self.assertEqual(sum(abs(i-j) for i,j in zip(a,z)),1)
        self.assertEqual(f['extract']['at'],line[1])
        self.assertEqual(f['extract']['face'],'east')
        self.assertEqual(f['extract']['disabled'],'south')
        self.assertEqual(f['insert'], dict(at=line[2], face='south'))
        self.assertEqual(line[1], b['latex']['insert']['at'])
        self.assertFalse(set(map(tuple,f['clear'])) & set(map(tuple,line)))
        self.assertLess(f['trial']['tiny_after'], f['trial']['tiny_before'])
        self.assertEqual((f['automatic_input'], f['automatic_output']), ('up','west'))
        x, y, z = f['furnace']
        self.assertEqual([x,y-1,z],p['basic_universal_cable'][-1])
        self.assertEqual(f['rubber_drawer'], [x,y+1,z])
        self.assertEqual(f['plastic_drawer'], [x-1,y,z])
        self.assertEqual(f['facing'],'south')
        landing = {(x,0,22) for x in (-4,-3,-2)}
        self.assertFalse(landing & self.rails.keys())
        self.assertFalse(landing & set(map(tuple,line)))
        self.assertTrue(all((x,-1,z) in self.floor for x,y,z in landing))
        self.assertFalse(set(map(tuple,line)) & self.rails.keys())
        for layer in self.plan['windows'].values():
            self.assertFalse((landing | set(map(tuple,line))) & cells(layer).keys())

    def test_plastic_return(self):
        root = Path(__file__).parent / 'hub-service-walk/farming'
        b = json.loads((root / 'west-bench.json').read_text())
        r = b['plastic_return']
        self.assertIn(r['tee'], b['birch']['item_conduit'])
        pipe = list(map(tuple,r['item_conduit']))
        self.assertEqual(len(pipe), 11)
        self.assertEqual(len(set(pipe)), 11)
        route = [r['tee'], *pipe, b['finishing']['plastic_drawer']]
        for a,z in zip(route,route[1:]):
            self.assertEqual(sum(abs(i-j) for i,j in zip(a,z)),1)
        x,y,z = pipe[-1]
        self.assertEqual(r['extract'], dict(at=[x,y,z],face='east',redstone='ignored',channel='white'))
        self.assertEqual(route[-1],[x+1,y,z])
        self.assertEqual(set(pipe) & self.floor.keys(), {(x,-1,z)})
        self.assertEqual(self.floor[x,-1,z],'D')
        self.assertTrue(all(s < 22 for e,h,s in pipe))
        clear = set(map(tuple,self.plan['timber_mv_clearance']))
        for line in (b['power']['basic_universal_cable'],b['finishing']['item_conduit'],
                     b['birch']['item_conduit'], b['latex']['ender_fluid_conduit']):
            clear.update(map(tuple,line))
        self.assertFalse(clear & set(pipe))
        self.assertFalse(set(pipe) & self.rails.keys())
        x,y,z = r['access_point']
        self.assertEqual(r['locked_drawer'],[x,y,z+1])
        self.assertEqual(r['direct_inlet'], [x,y,z+2])
        self.assertEqual(r['shared_inlet'], [x,y+1,z+2])
        self.assertEqual(r['insert'], dict(face='north',channel=r['extract']['channel']))
        self.assertEqual(r['access_point'], self.service['timber_return']['receiver']['controller_access'])
