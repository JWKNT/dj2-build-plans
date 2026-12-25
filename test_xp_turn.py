"""Both lanes share the stair landing anchor and pass under the paired lights."""
import json
from pathlib import Path
import unittest
from test_tower_windows import structure

SITE = Path(__file__).resolve().parent / 'east-passage'


class XPTurn(unittest.TestCase):
    def test_turn(self):
        p = json.loads((SITE / 'xp-turn.json').read_text())
        self.assertEqual(p['origin'], json.loads((SITE / 'west-landing.json').read_text())['origin'])
        d = {(x,y,z):k for x,y,z,k,_ in p['blocks']}
        self.assertEqual(len(d), 18)
        self.assertEqual({q for q,k in d.items() if k=='L'}, {(6,4,-11),(10,4,-11)})
        self.assertGreaterEqual(p['walkLight'][0], 8)
        self.assertEqual(p['clearHeight'], 3)
        for z,line in [(-11,'MMFBBBF'),(-10,'DDBBBBB')]:
            self.assertEqual(''.join(d[x,0,z] for x in range(4,11)), line)
            for x in range(4,11):
                for y in (1,2,3):
                    self.assertNotIn((x,y,z),d)
        nbt = structure(SITE / 'xp-turn.nbt')
        self.assertEqual(nbt['size'], [7,5,2])
        self.assertFalse(nbt['entities'])
        for block in nbt['blocks']:
            x,y,z = block['pos']
            tile = p['palette'][d.pop((x+4,y,z-11))]
            self.assertEqual(nbt['palette'][block['state']],
                             {'Name':tile['id'], 'Properties':tile['properties']})
        self.assertFalse(d)
