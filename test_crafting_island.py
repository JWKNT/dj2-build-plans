"""Check access to the crafting station after removing the east post."""
import json
from pathlib import Path
from unittest import TestCase

hall = Path(__file__).parent / 'me-hub'
bench = hall / 'southwest-workshop' / 'crafting-island'


class CraftingPassage(TestCase):
    def test_open_end(self):
        plan = json.loads((bench / 'plan.json').read_text())
        equipment = json.loads((bench / 'equipment.json').read_text())
        zones = json.loads((hall / 'fit-out.json').read_text())['zones']
        cut = [r[:3] for r in plan['changes']]
        self.assertEqual(cut, [[-4,1,6],[-4,2,6]])
        self.assertEqual(zones['Crafting island']['keep_clear'],cut)
        self.assertTrue(all(q in equipment['keep_clear'] for q in cut))
        placed = {tuple(b[:3]) for b in plan['blocks']}
        self.assertEqual(len(placed),7)
        self.assertIn((-4,3,6),placed)
        self.assertTrue(placed.isdisjoint(map(tuple,equipment['keep_clear'])))
        self.assertNotIn(tuple(equipment['chest']['open_above']),placed)
        approach = equipment['side_access']
        x,h,z = approach['stand']
        self.assertEqual([x-2,h,z],equipment['station']['position'])
        self.assertEqual([x-1,h,z],cut[0])
        self.assertEqual([r[:3] for r in approach['walk']], [[-4,1,i] for i in range(4,9)])
        self.assertGreaterEqual(min(r[-1] for r in approach['walk']),8)
        for n in (1,2):
            self.assertIn('×', (bench / f'layer-{n}.svg').read_text())
