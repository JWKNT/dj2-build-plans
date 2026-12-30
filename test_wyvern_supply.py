import runpy
from pathlib import Path
import unittest


order = runpy.run_path(str(Path(__file__).parent / 'aster-drive-bank/solar_order.py'))['order']
pair = {'solarflux:solar_panel_8@0': 4}
core = 'draconicevolution:wyvern_core@0'
energy = 'draconicevolution:wyvern_energy_core@0'
basic = 'draconicevolution:draconic_core@0'
ingot = 'draconicevolution:draconium_ingot@0'


class WyvernSupply(unittest.TestCase):
    def test_upgrade(self):
        result = order(9, 2, pair, installed=True)
        self.assertEqual(result['supply'][core], 2)
        self.assertEqual(result['supply'][energy], 3)
        self.assertNotIn(core, result['make'])
        self.assertNotIn(energy, result['make'])
        prep = result['wyvernPreparation']
        self.assertEqual((prep['altarRuns'], prep['mana']), (2, 500000))
        self.assertEqual((prep['laserRuns'], prep['machineTicks']), (3, 60))
        self.assertEqual((prep['machineEnergy'], prep['laserEnergy']), (1920000, 3840000))
        self.assertEqual(prep['draconicCoresToCraft'], 11)
        self.assertEqual(prep['shortfall'][ingot], 52)
        self.assertEqual(prep['shortfall']['abyssalcraft:crystalcluster@11'], 48)
        self.assertEqual(prep['shortfall']['botania:livingrock@0'], 2)

    def test_stock(self):
        stock = {**pair, core: 1, energy: 2, basic: 4, ingot: 6}
        prep = order(9, 2, stock, installed=True)['wyvernPreparation']
        self.assertEqual((prep['altarRuns'], prep['laserRuns']), (1, 1))
        self.assertEqual(prep['draconicCoresToCraft'], 1)
        self.assertEqual(prep['shortfall'][ingot], 2)
        self.assertNotIn('wyvernPreparation', order(9, 2, {**pair, core: 2, energy: 3}, installed=True))
        higher = {'solarflux:solar_panel_wyvern@0': 4}
        extra = order(10, 2, higher, upstream=True)['wyvernPreparation']
        self.assertEqual((extra['altarRuns'], extra['laserRuns']), (0, 3))
        higher['contenttweaker:photovoltaic_cell_vii@0'] = 3
        self.assertNotIn('wyvernPreparation', order(10, 2, higher, upstream=True))
        self.assertNotIn('wyvernPreparation', order(8, 2, installed=True))
