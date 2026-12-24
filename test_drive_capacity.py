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
        self.assertEqual(lower['slots'], list(range(7)))
        self.assertEqual(upper['slots'], list(range(10)))
        self.assertTrue(all(d['cells']==net['cells']['item'] for d in net['drives']))
        s = net['storageCheck']
        n = sum(len(d['slots']) for d in net['drives'])
        self.assertEqual(s['after']['cells'],n)
        self.assertEqual(s['emptyBays'],20-n)
        for phase,free in [('before',99),('after',225)]:
            a = s[phase]
            self.assertEqual(a['typesTotal'],63*a['cells'])
            self.assertEqual(a['bytesTotal'],1024*a['cells'])
            self.assertEqual(a['typesTotal']-a['typesUsed'],free)
            self.assertLess(a['bytesUsed'],a['bytesTotal'])

        self.assertEqual(net['lit_slots'], {'Expansion': len(lower['slots']), 'Original': len(upper['slots'])})
        self.assertEqual(s['after']['cells'] - s['before']['cells'], 2)
        self.assertEqual(s['after']['bytesTotal'] - s['after']['bytesUsed'], 6141)
        chart = ET.parse(root / 'capacity.svg')
        labels = [v.text for v in chart.findall('.//{*}text')]
        for phase in ('before', 'after'):
            m = s[phase]
            for unit in ('bytes', 'types'):
                self.assertIn(f"{m[unit+'Used']:,} / {m[unit+'Total']:,}", labels)
        for item in ('progress.json', 'plan.json'):
            self.assertEqual(json.loads((root / item).read_text())['revision'], net['revision'])
