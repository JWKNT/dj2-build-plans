import json
from pathlib import Path
import unittest


class ThroughRoutes(unittest.TestCase):
    def test_openings(self):
        for slug, width, length, height, changes in [
            ('trophy-vault', 6, 6, 3, 7), ('kiln-bench', 3, 8, 3, 13)
        ]:
            root = Path(__file__).parent / slug
            doc = json.loads((root/'passage.json').read_text())
            plan = json.loads((root/'plan.json').read_text())
            self.assertEqual(doc['anchor'], plan['anchor'])
            self.assertEqual(len(doc['changes']), changes)
            self.assertEqual(doc['clear_height'], height)
            points = doc['passage']
            xs, ys, zs, light = map(set, zip(*points))
            self.assertEqual((len(xs), len(ys), len(zs)), (width, 1, length))
            self.assertEqual(max(xs)-min(xs)+1, width)
            self.assertEqual(max(zs)-min(zs)+1, length)
            self.assertEqual(len({tuple(q[:3]) for q in points}), width*length)
            self.assertGreaterEqual(min(light), 10)
            envelope = {(x,y+h,z) for x,y,z,_ in points for h in range(height)}
            self.assertTrue(all(tuple(c['offset']) not in envelope or c['after']=='minecraft:air' for c in doc['changes']))
            if 'sign' in doc:
                self.assertIn(doc['sign']['offset'], [c['offset'] for c in doc['changes'] if 'wall_sign' in c['after']])
