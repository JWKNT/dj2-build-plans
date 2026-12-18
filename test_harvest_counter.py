import gzip
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).parent / 'harvest-counter'


class HarvestCounter(unittest.TestCase):
    def test_drawers_and_panels(self):
        plan, filters = (json.loads((ROOT / f'{name}.json').read_text())
                         for name in ('plan', 'filters'))
        for key in ('revision', 'anchor', 'axes'):
            self.assertEqual(plan[key], filters[key])
        cells = {tuple(r[:3]): r[3] for r in plan['blocks']}
        self.assertEqual(len(cells), 23)
        self.assertEqual([cells[x, 1, -1] for x in range(-3, 4)], list('SSSOSSS'))
        self.assertNotIn((0, 0, 0), cells)
        self.assertTrue(all((x, -1, 0) not in cells for x in range(-3, 4)))
        self.assertEqual([cells[x, 0, 0] for x in (-1, 1)], ['W', 'W'])
        self.assertEqual(plan['palette']['W']['properties'],
                         dict(block='full1', facing='north', variant='oak'))
        self.assertEqual({tuple(r['offset']): r['item'] for r in filters['drawers']
                          if r['locked'] and r['face'] == 'north'},
                         {(-1, 0, 0): 'minecraft:wheat@0', (1, 0, 0): 'minecraft:wheat_seeds@0'})
        self.assertEqual([r['controller_test_delta'] for r in filters['drawers']], [2, 2])
        data = gzip.decompress((ROOT / 'structure.nbt').read_bytes())
        self.assertIn(b'storagedrawers:basicdrawers', data)
        self.assertNotIn(b'minecraft:wheat', data)
