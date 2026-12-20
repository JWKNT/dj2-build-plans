"""Verify the sign at the start of the Ninefold route, including its in-game text."""
import json
import unittest

from test_service_hatch import SITE, read
from test_tower_windows import structure


class NinefoldTurn(unittest.TestCase):
    def test_route_sign(self):
        plan = read('ninefold-turn.json')
        self.assertEqual(plan['anchor'], read('hatch-labels.json')['anchor'])
        self.assertEqual(plan['bounds'], [[15, 2, 3], [15, 2, 3]])
        self.assertEqual(plan['inventory'], {'minecraft:sign@0': 1})
        lines = ['NINEFOLD', 'EAST ROAD 63m', 'BETWEEN FIRES', 'FARM HATCH B']
        self.assertEqual(plan['labels'], [[15, 2, 3, lines]])
        nbt = structure(SITE / 'ninefold-turn.nbt')
        self.assertEqual(nbt['size'], [1, 1, 1])
        self.assertEqual(nbt['entities'], [])
        block, = nbt['blocks']
        self.assertEqual(block['pos'], [0, 0, 0])
        self.assertEqual(nbt['palette'][block['state']], {
            'Name': 'minecraft:wall_sign', 'Properties': {'facing': 'west'}})
        text = [json.loads(block['nbt'][f'Text{i}'])['text'] for i in range(1, 5)]
        self.assertEqual(text, lines)

    def test_return_sign(self):
        plan = read('return-sign.json')
        self.assertEqual(plan['anchor'], read('hatch-labels.json')['anchor'])
        self.assertEqual(plan['bounds'], [[17, 4, 3], [17, 4, 3]])
        self.assertEqual(plan['inventory'], {'minecraft:sign@0': 1})
        lines = ['ME TERMINAL', 'PAST THE MILLS', 'ON THE LEFT', 'LOOK BACK']
        self.assertEqual(plan['labels'], [[17, 4, 3, lines]])
        nbt = structure(SITE / 'return-sign.nbt')
        self.assertEqual(nbt['size'], [1, 1, 1])
        self.assertEqual(nbt['entities'], [])
        block, = nbt['blocks']
        self.assertEqual(block['pos'], [0, 0, 0])
        self.assertEqual(nbt['palette'][block['state']], {
            'Name': 'minecraft:wall_sign', 'Properties': {'facing': 'east'}})
        text = [json.loads(block['nbt'][f'Text{i}'])['text'] for i in range(1, 5)]
        self.assertEqual(text, lines)
