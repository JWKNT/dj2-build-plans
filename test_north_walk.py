import json
from collections import Counter
from pathlib import Path
import unittest
from xml.etree import ElementTree


class NorthWalk(unittest.TestCase):
    def test_openings_and_lights(self):
        folder = Path(__file__).parent / 'foundry-service-walk/lantern-viaduct'
        read = lambda name: json.loads((folder / (name + '.json')).read_text())
        deck = read('north-walk')
        previous = {}
        for part in (read('plan'), read('upper-rails')):
            self.assertEqual(part['anchor'], deck['anchor'])
            for x, h, z, c, _ in part['blocks']:
                k = part['palette'][c]
                previous[x, h, z] = k if isinstance(k, str) else f"{k['id']}@{k['meta']}"
        arches = {(x, h, 8) for x in (61, 62, 71, 72) for h in (-4, -3)}
        self.assertEqual({tuple(r[:3]) for r in deck['remove']}, arches)
        for x, h, z, expected in deck['remove']:
            self.assertEqual(previous.pop((x, h, z)), expected)
        tiles = {(x, h, z): c for x, h, z, c, _ in deck['blocks']}
        self.assertFalse(previous.keys() & tiles.keys())
        self.assertEqual(Counter(tiles.values()), dict(S=29, B=28, C=22, L=7))
        self.assertEqual(len(tiles), len(deck['blocks']))
        for x in range(60, 76):
            for z in range(4, 8):
                self.assertIn(tiles[x, -5, z], 'SBL')
                self.assertEqual(tiles.get((x, -4, z)) == 'C', x in (60, 75) or z == 4)
        clear = {(x, h, z) for x in range(61, 75) for h in range(-4, -1) for z in range(5, 8)}
        self.assertEqual(clear, set(map(tuple, deck['keep_clear'])))
        self.assertFalse(clear & (tiles.keys() | previous.keys()))
        self.assertEqual({tuple(r[:3]) for r in deck['light']}, {q for q in clear if q[1] == -4})
        self.assertTrue(all(8 <= r[3] <= 15 for r in deck['light']))
        self.assertEqual(deck['keep_cable'], [[x, -1, 10] for x in range(60, 76)])
        ElementTree.parse(folder / 'north-walk.svg')

    def test_terrace_and_passages(self):
        folder = Path(__file__).parent / 'foundry-service-walk/lantern-viaduct'
        doc = json.loads((folder / 'machine-terrace.json').read_text())
        grid = {(x, h, z): c for x, h, z, c, _ in doc['blocks']}
        self.assertEqual(len(grid), 401)
        self.assertEqual(len(grid), len(doc['blocks']))
        self.assertEqual(doc['bounds'], [[59, 0, 4], [75, 8, 12]])
        for x in range(59, 76):
            for z in range(4, 13):
                self.assertIn(grid[x, 0, z], 'FSLID')
                self.assertIn(grid[x, 8, z], 'FBIL')
        free = {(x, 1, z) for x in range(59, 76) for z in range(4, 13)} - grid.keys()
        self.assertEqual(free, {tuple(row[:3]) for row in doc['light']})
        self.assertEqual(len(free), 117)
        self.assertTrue(all(8 <= row[3] <= 15 for row in doc['light']))
        self.assertEqual([bay['id'] for bay in doc['bays']], ['A', 'B'])
        for i, bay in enumerate(doc['bays']):
            low = 60 + i * 6
            self.assertEqual(bay['low'], [low, 1, 5])
            self.assertEqual(bay['high'], [low + 4, 6, 9])
            for x in range(low, low + 5):
                for z in range(5, 10):
                    free.remove((x, 1, z))
                    self.assertTrue(all((x, h, z) not in grid for h in range(1, 7)))
        self.assertEqual(free, set(map(tuple, doc['aisles'])))
        self.assertTrue(all((x, 2, z) not in grid for x, _, z in free))
        self.assertIn((72, 1, 4), grid)
        self.assertTrue(all((72, 1, z) in free for z in range(5, 12)))
        for x in (65, 71):
            self.assertTrue(all((x, 1, z) in free for z in range(4, 12)))
        self.assertTrue(all((x, 1, 11) in free for x in range(59, 76)))
        self.assertEqual(doc['keep_cable'], [[x, -1, 10] for x in range(60, 76)])
        ElementTree.parse(folder / 'machine-terrace.svg')

    def test_power_route(self):
        folder = Path(__file__).parent / 'foundry-service-walk/lantern-viaduct'
        doc = json.loads((folder / 'bay-power.json').read_text())
        bays = json.loads((folder / 'machine-terrace.json').read_text())
        machines = json.loads((folder.parents[1] / 'east-machine-gallery/equipment.json').read_text())
        self.assertEqual(doc['anchor'], bays['anchor'])
        self.assertIn(doc['source']['at'], machines['power']['cables'])
        self.assertEqual(doc['material'], 'enderio:item_power_conduit@2')
        self.assertEqual(doc['channel_cost'], 0)
        vec = dict(east=(1,0,0), west=(-1,0,0), north=(0,0,-1), south=(0,0,1))
        path = {tuple(r['at']): r for r in doc['run']}
        self.assertEqual(len(path), len(doc['run']))
        self.assertEqual(len(path), doc['count'])
        self.assertEqual(set(path), {(66,-1,z) for z in range(-6,7)} | {(x,-1,6) for x in range(62,69)})
        self.assertFalse(set(path) & set(map(tuple, bays['keep_cable'])))
        for (x,y,z), tile in path.items():
            expected = {k for k,(i,j,h) in vec.items() if (x+i,y+j,z+h) in path}
            self.assertEqual(set(tile['conduits']), expected)
            self.assertEqual(tile['external'], ['up'] if (x,y,z) in {(66,-1,-6), (62,-1,6), (68,-1,6)} else [])

        self.assertEqual(path[66, -1, -6]['up_mode'], 'INPUT')
        self.assertEqual(path[62, -1, 6]['up_mode'], 'IN_OUT')
        self.assertEqual({p for p,tile in path.items() if 'up_mode' in tile},
                         {p for p,tile in path.items() if tile['external']})
        bank = doc['buffer']
        self.assertEqual(bank['at'], [62, 0, 6])
        self.assertEqual(bank['input'], 'down')
        self.assertEqual(bank['id'], 'enderio:block_cap_bank@1')
        self.assertEqual(bank['capacity_fe'], 1000000)
        shell = {(x,h,z): bays['palette'][key] for x,h,z,key,_ in bays['blocks']}
        self.assertEqual(shell[tuple(bank['at'])], bank['replaced'])
        self.assertEqual(bank['replaced'], 'chisel:tyrian@15')
        self.assertNotIn((62, 1, 6), shell)
        east = doc['east_buffer']
        self.assertEqual(east, dict(bank, at=[68,0,6], verified_fe=1000000))
        self.assertEqual(path[68, -1, 6]['up_mode'], 'IN_OUT')
        self.assertEqual(shell[tuple(east['at'])], east['replaced'])
        self.assertNotIn((68, 1, 6), shell)
        ElementTree.parse(folder / 'bay-power.svg')

    def test_induction_station(self):
        folder = Path(__file__).parent / 'foundry-service-walk/lantern-viaduct'
        doc = json.loads((folder / 'induction.json').read_text())
        shell = json.loads((folder / 'machine-terrace.json').read_text())
        power = json.loads((folder / 'bay-power.json').read_text())
        self.assertEqual(doc['anchor'], shell['anchor'])
        self.assertEqual(doc['anchor'], power['anchor'])
        cells = {(x,h,z): code for x,h,z,code,_ in doc['blocks']}
        self.assertEqual(len(cells), len(doc['blocks']))
        self.assertEqual(Counter(cells.values()), Counter(B=7, S=1, G=2, L=2, M=1, C=2, T=3))
        self.assertTrue(all(60 <= x <= 64 and 1 <= h <= 4 and z in (6,7) for x,h,z in cells))
        self.assertFalse(cells.keys() & {tuple(row[:3]) for row in shell['blocks']})
        self.assertEqual([cells[x,1,6] for x in range(61,64)], ['C','M','C'])
        for x in (61,62,63):
            self.assertNotIn((x,2,6), cells)
            self.assertEqual(cells[x,3,7], 'T')
        self.assertEqual({tuple(r[:3]) for r in doc['labels']}, {q for q,c in cells.items() if c == 'T'})
        self.assertTrue(all(len(text)==4 and all(len(t)<=15 for t in text) for *_,text in doc['labels']))
        st = doc['station']
        self.assertEqual(st['power_below'], power['buffer']['at'])
        self.assertEqual(st['at'], [62,1,6])
        self.assertEqual(st['inputs'], dict(at=[61,1,6], slots=[0,1]))
        self.assertEqual(st['outputs'], dict(at=[63,1,6], slots=[2,3]))
        self.assertTrue(st['transfer_in'] and st['transfer_out'])
        self.assertEqual(st['side_modes'], [0,0,0,0,1,4])
        self.assertEqual(st['channels'], 0)
        self.assertEqual(doc['trial']['outputs'], {'thermalfoundation:material@133':3,'thermalfoundation:material@134':1})
        self.assertEqual({tuple(v[:3]) for v in doc['light']},
                         {(x,1,z) for x in range(60,66) for z in range(5,12) if (x,1,z) not in cells})
        self.assertTrue(all(8<=v[3]<=15 for v in doc['light']))
        ElementTree.parse(folder / 'induction.svg')

    def test_alloy_with_flux_lock_off(self):
        folder = Path(__file__).parent / 'foundry-service-walk/lantern-viaduct'
        doc = json.loads((folder / 'induction.json').read_text())
        self.assertIs(doc['station']['flux_lock'], False)
        run = doc['alloy_trial']
        self.assertEqual(run['inputs'], {'projectred-core:resource_item@103':14,'appliedenergistics2:material@5':14})
        self.assertEqual(run['outputs'], {'enderio:item_alloy_ingot@3':14})
        self.assertIn(f"{run['observed_seconds']:.2f} seconds", (folder/'README.md').read_text())

    def test_chamber_shell(self):
        import gzip
        folder = Path(__file__).parent / 'foundry-service-walk/lantern-viaduct'
        d = json.loads((folder/'laser-chamber.json').read_text())
        walk = json.loads((folder/'north-walk.json').read_text())
        self.assertEqual(d['status'],'North drill operational')
        result = d['inspection']
        self.assertEqual(result['unplannedChanges'], 0)
        self.assertEqual(result['added'], len(d['blocks']))
        self.assertEqual(result['recovered'], len(d['open_after_rails']))
        self.assertEqual(result['retained'], len(d['keep']))
        self.assertEqual(result['overhead'], len(d['keep_power']))
        self.assertEqual(result['clearFloor'], d['walkable'] + len(d['machine_centers']))
        self.assertGreaterEqual(result['lightRange'][0], 8)
        self.assertEqual(d['anchor'],walk['anchor'])
        self.assertEqual(Counter(row[3] for row in d['blocks']), d['counts'])
        build = {tuple(row[:3]) for row in d['blocks']}
        deck = {tuple(row[:3]) for row in walk['blocks']}
        keep = set(map(tuple,d['keep']))
        gates = set(map(tuple,d['open_after_rails']))
        self.assertEqual(len(build),169)
        ribs = {(x,-1,z) for x in (64,68) for z in (-5,3)}
        self.assertTrue(ribs <= {tuple(row[:3]) for row in d['blocks'] if row[3]=='K'})
        self.assertFalse(build & deck)
        self.assertEqual(gates,{(x,-4,4) for x in range(65,68)})
        self.assertTrue((keep|gates)<=deck)
        self.assertFalse(keep & gates)
        machines = {role:(x,h,z) for x,h,z,role in d['machine_centers']}
        self.assertEqual(machines.pop('base'), (66,-4,-1))
        self.assertEqual(machines,dict(north=(66,-4,-3),east=(68,-4,-1),south=(66,-4,1),west=(64,-4,-1)))
        trunk = set(map(tuple,d['keep_power']))
        wiring = set(map(tuple,d['add_energy_conduits']))
        self.assertFalse(build & (trunk|wiring))
        self.assertFalse(trunk & wiring)
        for x,h,z in machines.values():
            self.assertIn((x,h-1,z),build)
            for y in range(-3,0):
                self.assertIn((x,y,z),trunk|wiring)
            for y in range(-4,-1):
                self.assertNotIn(((x+66)//2,y,(z-1)//2),build|wiring)
        with gzip.open(folder/'laser-chamber.nbt','rb') as f:
            data = f.read()
            for name in ('tyrian','glass','glowstone1'):
                self.assertIn(('chisel:'+name).encode(),data)
        ElementTree.parse(folder/'laser-chamber.svg')
        machine = json.loads((folder/d['installation']).read_text())
        self.assertEqual(machine['bounds'],d['bounds'])
        installed = {tuple(row[:3]):row[3] for row in machine['blocks']}
        self.assertEqual(installed,{(66,-4,-1):'A',(66,-4,-3):'D',(66,-4,-4):'V',
                                    (66,-2,-3):'C',(66,-3,-3):'C'})
        self.assertFalse(build & installed.keys())
        self.assertEqual(machine['palette']['D']['properties']['facing'],'north')
        self.assertEqual(machine['control'],'RedstoneOn')
        self.assertEqual(machine['depth'],150)
        self.assertTrue(machine['trial']['firstOutput'])
        self.assertEqual(machine['trial']['whiteLenses'],1)
        self.assertEqual(machine['lenses'],['industrialforegoing:laser_lens@0']*3)
        self.assertEqual(machine['trial']['secondOutput'],[{'item':'thermalfoundation:ore@7','count':1}])
        with gzip.open(folder/'laser-machines.nbt','rb') as f:
            overlay = f.read()
            for spec in machine['palette'].values():
                self.assertIn(spec['block'].encode(),overlay)
