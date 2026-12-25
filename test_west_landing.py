"""Keep the clear corner and the post lamps in the shared Works landing."""
import json
from pathlib import Path
import unittest
from test_tower_windows import structure

SITE = Path(__file__).resolve().parent / 'east-passage'


class WestLanding(unittest.TestCase):
    def test_west_landing(self):
        plan = json.loads((SITE / 'west-landing.json').read_text())
        self.assertGreaterEqual(plan['walkLight'][0], 8)
        blocks = {(x,y,z):k for x,y,z,k,_ in plan['blocks']}
        self.assertEqual(len(blocks), 23)
        self.assertEqual({p for p,k in blocks.items() if k=='L'}, {(-4,1,2),(-4,1,-2)})
        self.assertEqual(blocks[-8,0,0], 'A')
        for x in range(-7,-3):
            for z in range(-1,3 if x!=-4 else 2):
                self.assertEqual(blocks[x,-1,z], 'T' if x==-4 and z==0 else 'S')
                for y in (0,1):
                    self.assertNotIn((x,y,z), blocks)
        nbt = structure(SITE / 'west-landing.nbt')
        self.assertEqual(nbt['size'], [5,3,5])
        self.assertFalse(nbt['entities'])
        for block in nbt['blocks']:
            x,y,z = block['pos']
            tile = plan['palette'][blocks.pop((x-8,y-1,z-2))]
            self.assertEqual(nbt['palette'][block['state']],
                             {'Name':tile['id'], 'Properties':tile['properties']})
        self.assertFalse(blocks)
