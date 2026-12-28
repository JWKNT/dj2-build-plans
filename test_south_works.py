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
        self.assertNotIn([16, -4, 16], placements + gp['cable'])
        self.assertIn(gp['interface'], placements)
        rf = data['rf']
        self.assertIn(rf['crafter'], placements)
        self.assertNotIn(rf['crafter'], gp['cable'])
        self.assertEqual(rf['interface'], gp['interface'])
        self.assertEqual(rf['crafter'][1], gp['interface'][1]+1)
        self.assertEqual(rf['rear'][2], rf['crafter'][2]+1)
        self.assertIn(gp['output'], rf['inputs'])
        self.assertEqual(len(rf['inputs']), 3)
        self.assertTrue(rf['selfFeed'])
        trial = rf['trial']
        cycles = trial['GP'][0]-trial['GP'][1]
        self.assertEqual(cycles, trial['wear'][1]-trial['wear'][0])
        self.assertEqual(cycles * rf['count'], sum(trial['requests']))
        self.assertEqual(cycles * rf['count'], trial['RF'][1]-trial['RF'][0])
        for run in [gp['behind'], gp['cable'] + [gp['interface']]]:
            for a, b in zip(run, run[1:]):
                self.assertEqual(sum(abs(u-v) for u, v in zip(a,b)), 1)

        buffer, crafter, outlet = gp['connections']
        self.assertEqual(buffer['insert'], crafter['extract'])
        self.assertEqual(buffer['extract'], crafter['insert'])
        self.assertEqual(buffer['extract'], outlet['insert'])
        self.assertNotEqual(buffer['insert'], buffer['extract'])
        self.assertIsNone(outlet['extract'])
        self.assertGreater(crafter['priority'], outlet['priority'])
        self.assertEqual(crafter['count'], gp['limit'])
        self.assertEqual(crafter['allowed'], gp['seed'])
        self.assertEqual(crafter['filter'], gp['filter'])
        self.assertTrue(buffer['always'] and crafter['always'])
        self.assertEqual(len(gp['cable']), 3)
        self.assertTrue(set(map(tuple, gp['cable'])).isdisjoint(map(tuple, placements)))

        jobs = gp['orders']
        self.assertEqual([job['request'] for job in jobs], [1, 4, 1])
        for job in jobs:
            self.assertEqual(job['after'] - job['before'], job['request'])
        self.assertEqual(set(jobs[-1]['made']) | set(jobs[-1]['storage']),
                         set(gp['inputs']) | {gp['output'], 'minecraft:diamond@0', 'actuallyadditions:item_misc@5'})
