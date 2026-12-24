import json
import unittest
from pathlib import Path

class SprinklerLine(unittest.TestCase):
    def test_tap_to_heads(self):
        plan=json.loads((Path(__file__).parent/'hub-service-walk/farming/sprinkler-line.json').read_text())
        run=set(map(tuple,plan['sharedWithItem']))
        self.assertEqual(len(run),51)
        self.assertEqual(len(plan['newCells']),5)
        run.update(map(tuple,plan['newCells']))
        self.assertEqual(len(run),56)
        seen={tuple(plan['existingTap'])}
        frontier=list(seen)
        for q in frontier:
            for p in run-seen:
                if sum(abs(a-b) for a,b in zip(p,q))==1:
                    seen.add(p)
                    frontier.append(p)
        self.assertEqual(len(seen),57)
        self.assertEqual(len(plan['heads']),3)
        self.assertNotIn(plan['retired'],[h['at'] for h in plan['heads']])
        for h in plan['heads']:
            x,y,z=h['port']
            self.assertIn((x,y,z),seen)
            self.assertEqual(h['at'],[x+dict(east=1,west=-1)[h['face']],y,z])
        self.assertFalse(plan['portSettings']['extract'])
        self.assertGreater(min(plan['test']['isolatedSeconds']),plan['test']['tankSeconds'])
