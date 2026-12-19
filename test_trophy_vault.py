import json
from pathlib import Path
import unittest


class TrophyVault(unittest.TestCase):
    def test_gallery(self):
        root = Path(__file__).parent
        plan = json.loads((root/'trophy-vault/plan.json').read_text())
        hares = json.loads((root/'golden-hares/plan.json').read_text())
        self.assertEqual(plan['anchor'], hares['anchor'])
        blocks = {tuple(b[:3]): b[3] for b in plan['blocks']}
        self.assertEqual(len(blocks), 45)
        for i in range(-3, 4):
            for j in range(-3, 4):
                radius = abs(i) + abs(j)
                key = ['L', 'P', 'P', 'W', 'E', 'E', None][radius]
                self.assertEqual(blocks.get((i-3, 4, j)), key)
        self.assertFalse(set(blocks) & {tuple(b[:3]) for b in hares['blocks']})
