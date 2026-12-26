import json
from pathlib import Path
from unittest import TestCase


class SouthBoard(TestCase):
    def test_machine_index(self):
        room = json.loads((Path(__file__).parent / 'hub-service-walk/thermal/layout.json').read_text())
        board = room['southSignboard']
        self.assertEqual(board['backing'][1:4], room['southPower']['displaySupport'][:3])
        self.assertEqual([b['at'] for b in board['backing']], [[x, -2, 16] for x in range(11, 16)])
        machines = {m['at'][0]: m['role'] for m in room['stations'] if m['at'][1:] == [-6, 16]}
        self.assertEqual([machines[x] for x in range(9, 16)],
                         ['Alloy Smelter', 'Alloy Smelter', 'Soul Binder', "Slice\'N\'Splice",
                          'Metallurgic Infuser', 'SAG Mill', 'Pulverizer'])
        self.assertEqual(len(board['signs']), 3)
        for item, support, expected in zip(board['signs'], board['backing'][::2], [
                ['ALLOYS', '9-10 Smelters', '11 Soul Binder'],
                ['ASSEMBLY', '12 Splicer', '13 Infuser'],
                ['MILLING', '14 SAG Mill', '15 Pulverizer']]):
            self.assertEqual(item['face'], 'north')
            self.assertEqual(item['at'], [support['at'][0], -2, 15])
            self.assertEqual(support['block'], 'chisel:tyrian@11')
            self.assertEqual(item['lines'], [expected[0], '- - - + - - -', *expected[1:]])
            self.assertTrue(all(len(line) <= 15 for line in item['lines']))

    def test_separate_alloy_outputs(self):
        room = json.loads((Path(__file__).parent / 'hub-service-walk/thermal/layout.json').read_text())
        machines = {tuple(m['at']): m for m in room['stations']}
        tray = machines[9, -6, 16]['output']
        self.assertEqual((tray['face'], tray['mode'], tray['otherFaces']), ('up', 'PUSH', 'NONE'))
        self.assertEqual(tray['at'], [9, -5, 16])
        self.assertEqual(tray['label'], [9, -5, 15])
        self.assertEqual(tray['keepLidClear'], [9, -4, 16])
        self.assertEqual(tray['neighbor']['at'], [8, -5, 16])
        self.assertEqual(tray['neighbor']['east'], 'NONE')
        self.assertEqual(tray['trial']['chestSlot'], 0)
        self.assertEqual(machines[10, -6, 16]['output'], {'mode': 'manual', 'slot': 3})
