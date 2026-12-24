import unittest
from pathlib import Path
import json

ROOT = Path(__file__).parent


def load(name):
    return json.loads((ROOT / name).read_text())


class CartRetirement(unittest.TestCase):
    def test_superseded(self):
        index = load('index.json')
        active = {job['id'] for job in index['projects']}
        self.assertNotIn('harvest-unloader', active)
        plan = load('harvest-unloader/plan.json')
        self.assertEqual(plan['status'], 'Retired')
        self.assertEqual(plan['blocks'] + plan['changes'], [])
        self.assertEqual(set(plan['replacements']), {'harvest-counter', 'harvest-flumes'})
        self.assertTrue(set(plan['replacements']).issubset(active))
        self.assertFalse((ROOT / 'harvest-unloader/structure.nbt').exists())
        self.assertEqual(load('harvest-track/loop.json')['status'], 'Retired')

    def test_clearance(self):
        record = load('harvest-unloader/plan.json')
        clearance = {(x, y, 0) for x in range(-3, 1) for y in (1, 2)}
        self.assertEqual(set(map(tuple, record['clearance'])), clearance)
        for project in record['replacements']:
            plan = load(project + '/plan.json')
            self.assertEqual(plan['anchor'], record['anchor'])
            self.assertTrue(clearance.isdisjoint(tuple(row[:3]) for row in plan['blocks']))
        wiring = load('harvest-flumes/wiring.json')
        disabled = {tuple(p['at']) for p in wiring['ports']
                    if p['mode'] == 'DISABLED' and p['face'] == 'north'}
        self.assertTrue({(x, 1, 1) for x in range(-3, 1)} <= disabled)
