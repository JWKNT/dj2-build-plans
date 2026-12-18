import json
from pathlib import Path
import unittest


class Hares(unittest.TestCase):
    def test_pairs(self):
        root = Path(__file__).parent / 'golden-hares'
        faces = json.loads((root/'faces.json').read_text())
        blocks = json.loads((root/'plan.json').read_text())['blocks']
        self.assertEqual(len(faces), 4)
        self.assertEqual({tuple(f['offset']) for f in faces}, {tuple(b[:3]) for b in blocks})
        for f in faces:
            lamp = f['face'] == 'up'
            self.assertEqual(len(f['rows']),16)
            for row in f['rows']:
                self.assertEqual(len(row), 16)
                self.assertLessEqual(set(row), set('EL'))
            self.assertEqual(''.join(f['rows']).count('E' if lamp else 'L'), 64)
        self.assertEqual(faces[0]['rows'], [s[::-1] for s in faces[2]['rows']])
        self.assertEqual(faces[1]['rows'], faces[3]['rows'][::-1])
