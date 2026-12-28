import json
from pathlib import Path
import unittest


class SouthWorks(unittest.TestCase):
    def test_template(self):
        root = Path(__file__).parent / 'aster-drive-bank'
        data = json.loads((root / 'south-works.json').read_text())
        gp = data['circuit']
        self.assertEqual(gp['gross'] - gp['limit'], gp['net'])
        self.assertEqual(gp['seed'], gp['output'])
        self.assertNotIn(gp['output'], gp['inputs'])
        self.assertCountEqual([k for k in gp['template'] if k], gp['inputs'] + [gp['seed']])
        self.assertEqual(len(set(gp['inputs'])), 4)
        self.assertTrue(set(map(tuple, gp['sharedWithPower'])) <= set(map(tuple, gp['behind'])))
        placements = [point for point, item in data['positions']]
        self.assertEqual(len(placements), len(set(map(tuple, placements))))
        self.assertNotIn([16, -4, 16], placements + gp['plannedCable'])
        self.assertIn(gp['interface'], placements)
        self.assertNotIn(gp['reservedForRF'], placements + gp['plannedCable'])
        for run in [gp['behind'], gp['plannedCable'] + [gp['interface']]]:
            for a, b in zip(run, run[1:]):
                self.assertEqual(sum(abs(u-v) for u, v in zip(a,b)), 1)
