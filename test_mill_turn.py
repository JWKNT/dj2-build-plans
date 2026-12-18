import json
import unittest
from pathlib import Path

root = Path(__file__).parent


class MillTurn(unittest.TestCase):
    def test_landing(self):
        road = json.loads((root/'kiln-road'/'plan.json').read_text())
        plan = json.loads((root/'mill-turn'/'plan.json').read_text())
        passage = json.loads((root/'mill-turn'/'path.json').read_text())
        self.assertEqual(road['anchor'],plan['anchor'])
        self.assertEqual(plan['anchor'],passage['anchor'])
        grid = {tuple(r[:3]):r[3] for r in plan['blocks']}
        prior = {tuple(r[:3]):r[3] for r in road['blocks']}
        self.assertTrue(grid.keys().isdisjoint(prior))
        self.assertEqual(prior[-11,-3,-11],'A')
        self.assertEqual(grid,{(-12,-3,-11):'S',(-12,-3,-10):'A',(-11,-3,-10):'S',(-10,-3,-9):'C'})
        before = {tuple(r[:3]):r[3] for r in plan['changes']}
        self.assertEqual([before[-12,y,-11] for y in (-2,-1,0)],['C','V','V'])
        self.assertEqual(len(before),6)
        self.assertEqual(plan['palette']['V']['meta'],15)
        self.assertEqual(plan['palette']['C']['id'],'chisel:cobblestone2')
        self.assertEqual({tuple(r[:3]) for r in passage['route']},{(x,-2,z) for x in (-12,-11) for z in range(-11,-7)})
        self.assertTrue(all(8<=r[-1]<=15 for r in passage['route']))
