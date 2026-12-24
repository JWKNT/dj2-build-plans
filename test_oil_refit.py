"""Keep the shale mill and the coal drive usable during the Oilgravel refit."""
from collections import Counter
import json
from pathlib import Path
import unittest


class OilRefit(unittest.TestCase):
    def setUp(self):
        root = Path(__file__).parent / 'hub-service-walk' / 'excavator'
        self.plan = json.loads((root / 'oilgravel.json').read_text())
        self.processor = json.loads((root / 'shale.json').read_text())
        self.coal = json.loads((root / 'north.json').read_text())
        self.oil = {tuple(row[:3]) for row in self.plan['blocks']}

    def test_materials(self):
        self.assertEqual(Counter(row[3] for row in self.plan['blocks']),
                         dict(s=26, T=15, S=9, L=9, H=5, A=3, R=1))
        self.assertEqual(len(self.oil), 68)
        self.assertEqual(len(self.plan['supports']), 12)

    def test_both_machines_fit(self):
        offset = self.plan['centerFromCoalWheel']
        coal = {tuple(a - b for a, b in zip(row, offset)) for row in self.coal['blocks']}
        installed = {tuple(row[:3]) for row in self.processor['installed']}
        installed.update(tuple(row) for row in self.plan['outputPost'] + self.plan['signalPost'])
        installed.update(tuple(row) for row in self.plan['ports'].values())
        installed.update(tuple(row[:3]) for row in self.plan['console']['blocks'])
        works = self.oil | set(map(tuple, self.plan['supports']))
        self.assertFalse(works & installed)
        self.assertFalse((works | installed) & coal)
        self.assertEqual(len(works | coal), 148)
        self.assertEqual(self.plan['ports']['output'], [-5, 0, 0])
        self.assertEqual(self.processor['connections']['extract']['at'], [-6, 0, 0])
        self.assertEqual(self.processor['connections']['extract']['face'], 'east')

    def test_mill_path(self):
        blocks = {tuple(r[:3]): r[3] for r in self.processor['installed']}
        path = [(-6, 0, 0), (-6, -1, 0), (-6, -2, 0), (-6, -2, 1), (-6, -2, 2)]
        self.assertEqual([blocks[q] for q in path], ['items'] * 4 + ['shared'])
        c = self.processor['connections']
        self.assertEqual(c['filter']['allow'], ['thermalfoundation:ore_fluid@1'])
        self.assertEqual(c['products']['mode'], 'disabled')
        self.assertEqual(c['power']['at'], c['filter']['at'])
        self.assertEqual(tuple(c['power']['at']), path[-1])
        self.assertEqual(blocks[tuple(c['mvWire'][0])], 'connector')
        self.assertTrue(all((-6, level, 3) not in blocks for level in range(-3, 1)))

    def test_support_sequence(self):
        by_height = Counter(y for x, y, z in self.plan['supports'])
        self.assertEqual(by_height, {-3: 7, -2: 3, -1: 2})
        spine = self.oil | set(map(tuple, self.plan['supports']))
        for x, y, z in spine:
            if z == 0 and y > -3:
                self.assertIn((x, y - 1, z), spine)
            elif z and y == 1:
                self.assertIn((x, y - 1, z), spine)
            elif z:
                self.assertIn((x, y, 0), spine)

    def test_formed_drive_and_chest_access(self):
        proof = self.plan['refit']
        self.assertEqual(proof['drive'], {'count': 39, 'facing': 'east'})
        self.assertEqual(proof['wheel'], {'count': 29, 'facing': 'north'})
        self.assertEqual(proof['temporarySupportsRecovered'], len(self.plan['supports']))
        self.assertTrue(40 <= proof['drySeconds'] <= 49)
        x, y, z = proof['hammerFeet']
        stand = {(x, y + j, z) for j in range(-proof['hammerStandHeight'], 2)}
        self.assertFalse(stand & self.oil)
        self.assertFalse(stand & {tuple(row[:3]) for row in self.processor['installed']})
        self.assertFalse(stand & {tuple(row) for row in self.plan['outputPost']})
        self.assertEqual(self.plan['ports']['output'], [x, y, z - 2])
        self.assertEqual(self.plan['hammerBlock'], [x + 1, y, z - 2])

    def test_timed_return(self):
        live = self.plan['refit']['live']
        self.assertEqual(live['ticks'], self.plan['console']['ticks'])
        self.assertTrue(40 <= live['elapsedSecondsIncludingButton'] <= 49)
        for key in ('manualStopRestored', 'motorInactive', 'outputChestCleared'):
            self.assertIs(live[key], True)
        self.assertEqual(live['order'], ['gravel', 'bitumen', 'flint'])
        self.assertGreater(live['afterLock'][0], live['before'][0])
        for i in (1, 2):
            self.assertGreater(live['afterLock'][i], live['before'][i])
            self.assertGreater(live['afterProcessingSample'][i], live['afterLock'][i])
