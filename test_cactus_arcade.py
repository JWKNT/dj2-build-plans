import json
from pathlib import Path
import unittest
from collections import Counter


class CactusArcade(unittest.TestCase):
    def test_elevation(self):
        root = Path(__file__).resolve().parent / 'cactus-arcade'
        plan = json.loads((root/'plan.json').read_text())
        picture = (root/'README.md').read_text().split('```text\n')[1].split('```')[0].splitlines()
        self.assertEqual(picture,['.BLLB.BLLB.BLLB.', 'BS..SBS..SBS..SB']+['G....G....G....G']*2)
        blocks = {(0,4-i,z):c for i,line in enumerate(picture) for z,c in enumerate(line) if c!='.'}
        self.assertEqual(len(plan['blocks']),30)
        self.assertEqual(blocks,{tuple(r[:3]):r[3] for r in plan['blocks']})
        self.assertEqual(Counter(r[-1]for r in plan['blocks']),{'posts':12,'arches':18})
        self.assertEqual(plan['changes'],[])
        for x,y,z,c,phase in plan['blocks']:
            self.assertEqual(phase,'posts' if z%5==0 else 'arches')
        self.assertEqual(plan['palette']['L']['id'],'divinerpg:aqua_lamp')
        self.assertEqual(plan['palette']['G']['meta'],9)
