from pathlib import Path
import json
import unittest
from xml.etree import ElementTree as ET


class Capacity(unittest.TestCase):
    def test_expansion(self):
        root = Path(__file__).parent / 'aster-drive-bank'
        net = json.loads((root / 'network.json').read_text())
        lower, upper = net['drives']
        self.assertEqual(lower['at'], net['drive'])
        self.assertEqual(lower['slots'],net['cells']['slots'])
        self.assertEqual(lower['slots'], list(range(10)))
        self.assertEqual(upper['slots'], list(range(10)))
        small = "appliedenergistics2:storage_cell_1k@0"
        large = "appliedenergistics2:storage_cell_4k@0"
        self.assertEqual(upper['cells'], [small]*10)
        self.assertEqual(lower['cells'], [small]*7 + [large, large, small])
        self.assertEqual(net['cells']['itemBySlot'], lower['cells'])
        self.assertEqual(net['lit_slots'], {'Expansion': 10, 'Original': 10})
        s = net['storageCheck']
        self.assertEqual(s['emptyBays'], 0)
        self.assertEqual(s['before'], dict(cells=17, typesUsed=1015, typesTotal=1071,
                                           bytesUsed=15123, bytesTotal=17408))
        capacities = {small: 1024, large: 4096}
        items = lower['cells'] + upper['cells']
        self.assertEqual(s['after']['cells'], len(items))
        self.assertEqual(s['after']['bytesTotal'], sum(capacities[i] for i in items))
        self.assertEqual(s['after']['typesTotal'], 63*len(items))
        self.assertEqual(s['after']['typesTotal'] - s['before']['typesTotal'], 189)
        self.assertEqual(s['after']['bytesTotal'] - s['before']['bytesTotal'], 9216)
        for key in ('bytes', 'types'):
            self.assertLess(s['after'][key+'Used'], s['after'][key+'Total'])
            self.assertGreater(s['after'][key+'Used'], 0)
        chart = ET.parse(root / 'capacity.svg')
        labels = [v.text for v in chart.findall('.//{*}text')]
        for phase in ('before', 'after'):
            m = s[phase]
            for unit in ('bytes', 'types'):
                self.assertIn(f"{m[unit+'Used']:,} / {m[unit+'Total']:,}", labels)
        for item in ('progress.json', 'plan.json'):
            self.assertEqual(json.loads((root / item).read_text())['revision'], net['revision'])
