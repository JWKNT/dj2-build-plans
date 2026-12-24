import gzip
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).parent / 'harvest-counter'


class HarvestCounter(unittest.TestCase):
    def test_drawers_and_beam(self):
        plan, filters = (json.loads((ROOT / f'{name}.json').read_text())
                         for name in ('plan', 'filters'))
        for key in ('revision', 'anchor', 'axes'):
            self.assertEqual(plan[key], filters[key])
        cells = {tuple(r[:3]): r[3] for r in plan['blocks']}
        self.assertEqual(len(cells), 23)
        self.assertEqual([cells[x, 1, -1] for x in range(-3, 4)], list('BSBLBSB'))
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

    def test_clear_service_space(self):
        plan = json.loads((ROOT / 'plan.json').read_text())
        cells = {tuple(r[:3]): r[3] for r in plan['blocks']}
        self.assertEqual(plan['changes'], [])
        self.assertEqual(set(plan['palette']), set('BLSMW'))
        self.assertEqual(plan['palette']['S']['id'], 'chisel:tyrian')
        self.assertEqual(plan['palette']['S']['meta'], 15)
        for x in range(-3, 4):
            for y in (1, 2):
                self.assertNotIn((x, y, 0), cells)
            for y in (-1, 0):
                self.assertNotIn((x, y, -1), cells)
        wires = json.loads((ROOT.parent / 'harvest-flumes' / 'wiring.json').read_text())
        self.assertEqual(wires['anchor'], plan['anchor'])
        self.assertFalse(set(cells).intersection(map(tuple, wires['points'])))
        data = gzip.decompress((ROOT / 'structure.nbt').read_bytes())
        for block in (b'rail', b'hopper', b'trapdoor', b'facade', b'cover', b'conduit', b'minecraft:air'):
            self.assertNotIn(block, data)

    def test_lower_filters(self):
        slots = json.loads((ROOT / 'filters.json').read_text())['lower']
        self.assertEqual(len(slots), 8)
        self.assertTrue(all(s['locked'] and s['face'] == 'north' for s in slots))
        by_slot = {(tuple(s['offset']), s['slot']): s for s in slots}
        self.assertEqual(len(by_slot), 8)
        wiring = json.loads((ROOT.parent / 'harvest-flumes' / 'wiring.json').read_text())
        for x, color in ((-1, 'brown'), (1, 'purple')):
            self.assertEqual(by_slot[(x, -1, 0), 0]['item'], wiring['feeds'][color][0])
        self.assertEqual([by_slot[(3, -1, 0), j]['item'] for j in range(2)],
                         ['roots:moonglow_leaf@0', 'roots:moonglow_seed@0'])
