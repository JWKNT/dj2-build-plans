from pathlib import Path
import json
import unittest


class Capacity(unittest.TestCase):
    def test_expansion(self):
        root = Path(__file__).parent / 'aster-drive-bank'
        net = json.loads((root / 'network.json').read_text())
        lower, upper = net['drives']
        self.assertEqual(lower['at'], net['drive'])
        self.assertEqual(lower['slots'],net['cells']['slots'])
        self.assertEqual(lower['slots'], list(range(5)))
        self.assertEqual(upper['slots'], list(range(10)))
        self.assertTrue(all(d['cells']==net['cells']['item'] for d in net['drives']))
        s = net['storageCheck']
        n = sum(len(d['slots']) for d in net['drives'])
        self.assertEqual(s['after']['cells'],n)
        self.assertEqual(s['emptyBays'],20-n)
        for phase,free in [('before',12),('after',144)]:
            a = s[phase]
            self.assertEqual(a['typesTotal'],63*a['cells'])
            self.assertEqual(a['bytesTotal'],1024*a['cells'])
            self.assertEqual(a['typesTotal']-a['typesUsed'],free)
            self.assertLess(a['bytesUsed'],a['bytesTotal'])
