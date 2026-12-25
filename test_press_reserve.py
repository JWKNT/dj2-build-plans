"""Reconcile the five press deliveries with both workbench orders."""
import json
from collections import Counter
from pathlib import Path
import unittest


class PressReserve(unittest.TestCase):
    def test_reserve(self):
        order = json.loads((Path(__file__).parent / 'heavy-machinery' / 'reserve-order.json').read_text())
        stock = Counter(order['additionalInputs'])
        metal = Counter()
        lines = Counter()
        for job in order['pressOrder']:
            item, count = job['input']
            product, quantity = job['output']
            metal[item] += count
            lines[job['press']] += quantity
            self.assertEqual(count, quantity * (4 if job['press'] == '02' else 1))
            stock[product] += quantity
        self.assertEqual(lines, {'01': 20, '02': 6, '04': 20})
        self.assertEqual(metal, {'minecraft:iron_ingot@0': 16,
                                 'thermalfoundation:material@129': 24,
                                 'thermalfoundation:material@160': 24})
        self.assertEqual(stock['minecraft:planks@2'], 12)
        for recipe in order['workbench']:
            self.assertEqual([len(row) for row in recipe['grid']], [3, 3, 3])
            for row in recipe['grid']:
                for item in filter(None, row):
                    stock[item] -= recipe['crafts']
                    self.assertGreaterEqual(stock[item], 0, item)
            product, quantity = recipe['output']
            stock[product] += quantity
        self.assertEqual(+stock, order['result'])
        self.assertEqual(+stock, {'minecraft:piston@0': 8, 'enderio:item_material@0': 3})
