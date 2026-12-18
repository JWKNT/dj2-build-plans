import json
from pathlib import Path
import unittest

class WinterGallery(unittest.TestCase):
    def setUp(self):
        root = Path(__file__).resolve().parent / 'winter-gallery'
        self.plan = json.loads((root / 'plan.json').read_text())
        self.progress = json.loads((root / 'progress.json').read_text())
        self.grid = {(x,y,z):(k,phase) for x,y,z,k,phase in self.plan['blocks']}
        self.assertEqual(len(self.grid),len(self.plan['blocks']))

    def test_paving(self):
        self.assertEqual(self.plan['revision'],self.progress['revision'])
        self.assertIn('paving',self.progress['completed_phases'])
        paving = {(x,0,z):('BTAAT'[z%5],'paving') for x in (0,1) for z in range(26)}
        self.assertEqual({q:r for q,r in self.grid.items() if r[1]=='paving'},paving)
        for code,meta in zip('BAT',[5,6,7]):
            material = self.plan['palette'][code]
            self.assertEqual((material['id'],material['meta']),('chisel:cobblestone',meta))
        for x,_,z in paving:
            for height in range(1,5):
                self.assertNotIn((x,height,z),self.grid)

    def test_beams(self):
        ribs = {(0,5,z) for z in range(0,26,5)}
        self.assertEqual({tuple(r[:3]) for r in self.plan['changes']},ribs)
        self.assertEqual({q for q,r in self.grid.items() if r[1]=='beams'},ribs)
        for q in ribs:
            material = self.plan['palette'][self.grid[q][0]]
            self.assertEqual(material['id'],'chisel:glowstone1' if q[2]==0 else 'divinerpg:aqua_lamp')
        self.assertEqual(self.grid[-1,2,0],('O','post'))
