from collections import Counter
import json
from pathlib import Path
import unittest


class Glazing(unittest.TestCase):
    def test_courts_and_openings(self):
        folder = Path(__file__).parent
        def plan(name):
            return json.loads((folder / name / 'plan.json').read_text())
        def cells(doc, key):
            return {tuple(row[:3]) for row in doc['blocks'] if row[3] == key}
        nursery = plan('nursery')
        cactus = plan('cactus-court')
        orchard = plan('nursery/orchard-walk')
        walk = plan('nursery/cactus-walk')
        latest = json.loads((folder / 'nursery/glazing.json').read_text())
        for doc in (nursery, cactus, orchard, walk):
            self.assertEqual(latest['anchor'], doc['anchor'])
        self.assertEqual(latest['palette'], {'N':'chisel:glowstone1@15', 'G':'chisel:glass@9'})
        cuts = set()
        for key, doc in [('north', orchard), ('south', walk)]:
            removed = {tuple(q[:3]) for q in doc['changes'] if q[3]=='V'}
            self.assertEqual(removed, set(map(tuple, latest['preserve'][key])))
            self.assertEqual(len(removed), 4)
            cuts.update(removed)
        self.assertEqual(cells(latest, 'G'), (cells(nursery,'G') - cuts) | cells(cactus,'G'))
        self.assertEqual(cells(latest, 'N'), cells(nursery,'H'))
        self.assertEqual(Counter(q[4] for q in latest['blocks']), {'nursery':51, 'cactus':24, 'lamps':4})
        self.assertEqual(len(set(tuple(q[:3]) for q in latest['blocks'])),79)
        self.assertFalse(cells(latest,'G') & cells(walk,'S'))
