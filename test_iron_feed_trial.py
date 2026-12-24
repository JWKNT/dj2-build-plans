import json
from pathlib import Path
import unittest

DIR = Path(__file__).resolve().parent / 'aster-foundry'


class IronFeedTrial(unittest.TestCase):
    def test_pairing(self):
        bench = json.loads((DIR / 'feed-trial.json').read_text())
        self.assertEqual(bench['east'], {'mode': 'INPUT', 'signal': 'ON'})
        self.assertEqual(bench['west']['stock'], [1, 1])
        self.assertEqual(bench['countOrder'], ['minecraft:sand@0', 'minecraft:iron_ore@0'])
        self.assertCountEqual([r['start'][1] for r in bench['runs']], [1, 1, 2, 2])
        for r in bench['runs']:
            with self.subTest(run=r):
                totals = map(sum, zip(r['drawer'], r['chest'], r['removed']))
                self.assertEqual(list(totals), r['start'])
                self.assertEqual(r['first'], [1, 1])
                self.assertEqual(r['signal'], 0)
                if r['start'][1] == 2:
                    self.assertEqual(r['removed'], r['first'])
                    self.assertEqual(r['chest'], [0, 1])
                    self.assertEqual(r['recheck'], r['chest'])
                    self.assertGreater(r['recheckTicks'], 180)
                else:
                    self.assertEqual(r['chest'], r['first'])

    def test_live_feed(self):
        feed = json.loads((DIR / 'iron-feed.json').read_text())['duct']
        self.assertEqual(feed['down'], 'Filter, stock 1 per item')
        servo = feed['servo']
        self.assertEqual((servo['item'], servo['mode'], servo['pull'], servo['delayTicks']),
                         ('thermaldynamics:servo@3', 'HIGH', 1, 10))
