"""Read the sign text from each block entity in the service route overlay."""
import json
import unittest
from test_service_hatch import SITE, read
from test_tower_windows import structure


class ForkSigns(unittest.TestCase):
    def test_route(self):
        p = read('fork-signs.json')
        nbt = structure(SITE / 'fork-signs.nbt')
        labels = {tuple(q[:3]): q[3] for q in p['labels']}
        self.assertEqual(set(labels), {(76,-5,8), (77,2,3)})
        self.assertEqual(nbt['size'], [2,8,6])
        self.assertEqual(len(nbt['blocks']), 2)
        self.assertIn([77,2,4,'B','marker'], read('rail-caps.json')['blocks'])
        actual = {}
        for b in nbt['blocks']:
            q = tuple(a+b for a,b in zip(b['pos'], p['bounds'][0]))
            tile = b['nbt']
            self.assertEqual(tile['id'], 'minecraft:sign')
            actual[q] = [json.loads(tile['Text'+str(i)])['text'] for i in range(1,5)]
            state = nbt['palette'][b['state']]
            if q == (77,2,3):
                self.assertEqual(state, dict(Name='minecraft:wall_sign', Properties=dict(facing='north')))
            else:
                self.assertEqual(state, dict(Name='minecraft:standing_sign', Properties=dict(rotation='14')))
        self.assertEqual(actual, labels)
        self.assertEqual(actual[77,2,3][-1], 'CLOSE HATCH A')
