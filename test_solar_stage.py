import json
from pathlib import Path
import runpy
import unittest

root = Path(__file__).parent / 'aster-drive-bank'
mod = runpy.run_path(str(root/'solar_stage.py'))
stage, order, panels = (mod[k] for k in ('stage', 'order', 'panels'))


class SolarStage(unittest.TestCase):
    def test_real_order(self):
        stock = json.loads((root/'example-vi.json').read_text())
        snapshot = dict(stock)
        # The recorded orders ran before Basalz Powder was made from obsidian.
        step = stage(6, 2, stock, spare_first=True)
        self.assertEqual(stock, snapshot)
        self.assertEqual(step['supply'], {})
        o = step['nextOrder']
        self.assertEqual(o['outputUnits'], 736)
        self.assertEqual(o['before'], 2)
        self.assertEqual(o['expected'], 4)
        self.assertEqual(o['panelJobs'], dict(zip(panels[:6], [20, 16, 8, 4, 2, 2])))

    def test_eight_tier_order(self):
        stock = json.loads((root/'example-viii.json').read_text())
        before = dict(stock)
        lot = order(8, 2, stock, installed=True, osmium_stock=23, spare_first=True)
        self.assertEqual(len(lot['make']), 68)
        self.assertEqual(lot['make']['solarflux:mirror@0'], 63)
        self.assertEqual(lot['osmiumCompressor']['refinedObsidianIngots'], 16)
        step = stage(8, 2, stock, osmium_stock=23, spare_first=True)
        self.assertEqual(stock, before)
        self.assertEqual(step['supply'], {})
        self.assertEqual(step['nextOrder']['outputUnits'], 1025)
        self.assertEqual(step['nextOrder']['panelJobs'], dict(zip(panels[:8], [24, 16, 8, 4, 2, 2, 2, 2])))
        self.assertLess(stage(8, 2, stock, osmium_stock=15, spare_first=True)['nextOrder']['tier'], 8)
        del stock['enderutilities:enderpart@16']
        result = stage(8, 2, stock, osmium_stock=23, spare_first=True)
        self.assertEqual(result['supply']['enderutilities:enderpart@16'], 2)
        self.assertEqual(result['nextOrder']['tier'], 7)

    def test_empty_and_bad_limits(self):
        self.assertIsNone(stage(8, 2, {})['nextOrder'])
        self.assertRaises(ValueError, stage, 8, 2, {}, max_starters=-1)
        self.assertRaises(ValueError, stage, 8, 2, {}, max_units=0)
        self.assertRaises(ValueError, stage, 8, 2, [])

    def test_large_cpu_batch(self):
        stock = json.loads((root/'example-64k.json').read_text())
        lot = stage(6, 4, stock, max_starters=128, max_units=2655, spare_first=True)['nextOrder']
        self.assertEqual(lot['outputUnits'], 2655)
        self.assertEqual(lot['panelJobs'], dict(zip(panels[:6], [128, 64, 32, 16, 8, 4])))
        small = stage(6, 4, stock, max_starters=127, max_units=2655, spare_first=True)['nextOrder']
        self.assertLess(small['count'], 4)
        self.assertEqual(small['count'] % 2, 0)
        self.assertLess(stage(6, 4, stock, max_starters=128, max_units=2654, spare_first=True)['nextOrder']['count'], 4)

    def test_basalz_routes(self):
        powder, rod, dust = (f'thermalfoundation:material@{n}' for n in (2053, 2052, 770))
        full = order(8, 2, installed=True)
        need = full['make'][powder]
        self.assertNotIn(rod, full['supply'])
        # With plenty of cobblestone ME leaves the rods alone.
        rich = order(8, 2, {**full['supply'], rod: 99}, installed=True)
        self.assertFalse(rich['supply'])
        self.assertEqual(rich['remaining'][rod], 99)
        # Without any obsidian route, whole rods cover the powder four at a time.
        poor = dict(full['supply'])
        poor.pop('minecraft:cobblestone@0')
        base = order(8, 2, {**poor, rod: 0}, installed=True)['supply']['minecraft:cobblestone@0']
        helped = order(8, 2, {**poor, rod: 3}, installed=True)['supply']['minecraft:cobblestone@0']
        self.assertGreater(need, 12)
        self.assertGreater(base, helped)
        self.assertEqual(set(order(8, 2, {**poor, rod: 3}, installed=True)['supply']), {'minecraft:cobblestone@0'})

    def test_batches(self):
        stock = order(2, 2, installed=True)['supply']
        self.assertEqual(stage(2, 2, stock)['nextOrder']['count'], 4)
        self.assertEqual(stage(2, 2, stock, 6)['nextOrder']['count'], 6)
        self.assertIsNone(stage(2, 2, stock, 1)['nextOrder'])
        self.assertIsNone(stage(2, 2, stock, max_units=1)['nextOrder'])

    def test_all_tiers(self):
        for i, k in enumerate(panels, start=1):
            direct = mod['recipes'][k]
            stock = dict(direct['ingredients'])
            step = stage(i, direct['yieldPerOperation'], stock)
            self.assertFalse(step['supply'])
            self.assertEqual(step['nextOrder']['tier'], i)
            self.assertEqual(step['nextOrder']['panelJobs'], {k: direct['yieldPerOperation']})

    def test_first_stage_of_infinity(self):
        stock = order(13, 2, installed=True)['supply']
        first = stage(13, 2, stock)['nextOrder']
        self.assertLessEqual(first['outputUnits'], 1060)
        self.assertLessEqual(first['panelJobs'][panels[0]], 32)
        self.assertFalse(order(first['tier'], first['count'], stock, installed=True)['supply'])
