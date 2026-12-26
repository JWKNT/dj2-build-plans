import json
import unittest
from collections import Counter
from pathlib import Path

folder = Path(__file__).parent / 'me-hub' / 'northwest-casting'
plan = json.loads((folder / 'service.json').read_text())


class CastingService(unittest.TestCase):
    def test_aisle(self):
        self.assertEqual(plan['opening'], [-6,-5,-5])
        expected = {}
        for x in range(-16,-6):
            for z in (-6,-5,-4):
                if x == -16 or z != -5:
                    for y in (-6,-5):
                        expected[x,y,z] = 'E'
                else:
                    expected[x,-6,z] = 'L' if x in (-8,-13) else 'S'
        rows = plan['blocks']
        self.assertEqual(len(rows), 51)
        self.assertEqual({tuple(p[:3]):p[3] for p in rows}, expected)
        self.assertEqual(Counter(expected.values()), {k:v['count'] for k,v in plan['palette'].items()})
        self.assertEqual({k:(v['id'],v['meta']) for k,v in plan['palette'].items()},
                         {'E':('chisel:tyrian',13),'L':('chisel:glowstone1',15),'S':('chisel:tyrian',15)})

    def test_branch(self):
        wire = plan['cable']
        self.assertEqual(wire['start'], [5,-1,-5])
        self.assertEqual(wire['route'], [[x,-1,-5] for x in range(4,-17,-1)] +
                         [[-16,y,-5] for y in range(3)])
        self.assertEqual(wire['face'], 'east')
        self.assertEqual(wire['screen'], 'appliedenergistics2:part@380')
        self.assertEqual(wire['item'], 'appliedenergistics2:part@16')
        self.assertEqual(wire['covers'] + wire['facades'], [])
        self.assertFalse({tuple(p) for p in wire['route']} & {tuple(r[:3]) for r in plan['blocks']})
        self.assertEqual(len(wire['route']),24)

    def test_stations(self):
        benches = {tuple(b['at']):b['block'] for b in plan['workstations']}
        self.assertEqual(len(benches),6)
        x,y,z = plan['cable']['route'][-1]
        self.assertEqual(benches[x+1,y-1,z],'tconstruct:tooltables@1')
        self.assertEqual(benches[x+2,y-1,z-2],'tconstruct:tooltables@5')
        self.assertEqual(benches[x+1,y-1,z+2],'tconstruct:toolforge@0')
        self.assertNotIn((x+1,y,z),benches)

    def test_casting_tools(self):
        racks = plan['racks']
        self.assertEqual(racks['block'],'bibliocraft:toolrack@0')
        self.assertEqual({tuple(q) for q in racks['at']},
                         {(-10,y,z) for y in (4,5) for z in (-8,-7,-6)})
        self.assertEqual(plan['anvil']['at'], [-7,1,-10])
        self.assertEqual(plan['anvil']['face'], 'west')
