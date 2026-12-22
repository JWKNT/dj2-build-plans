from collections import Counter
from pathlib import Path
import json
import unittest

folder = Path(__file__).parent / 'hub-service-walk' / 'excavator'
d = json.loads((folder / 'cinnabar-plan.json').read_text())


class Cinnabar(unittest.TestCase):
    def test_geometry(self):
        cells = {tuple(v[:3]): v[3] for v in d['floor']}
        self.assertEqual(len(cells), 121)
        self.assertEqual(Counter(cells.values()), dict(g=28, c=38, s=43, l=11, b=1))
        self.assertEqual(d['chunkFromOilgravel'], [2, 2])
        self.assertEqual(d['originFromChunkNorthwestFloor'], [3, 4, 5])
        for x, h, z, k in d['machine']:
            self.assertIn(k, d['machinePalette'])
            self.assertIn(x+3, range(16))
            self.assertIn(z+5, range(16))
            self.assertIn((x,-4,z), cells)
        self.assertEqual(len(d['machine']), 68)
        self.assertEqual(len(d['landing']['extraFloor']), 3)
        for x, h, z, name in d['landing']['extraFloor']:
            self.assertEqual(name, d['floorPalette']['g'])
            self.assertEqual(cells[x, h, z], 'g')
        for x, h, z, k in d['landing']['blocks']:
            self.assertIn((x, h-1, z), cells)
        self.assertEqual(cells[0, -4, -5], 'b')
        structures = [d['machine'], d['temporary'], d['landing']['blocks'],
                      d['cutoff'], d['console']['blocks'], d['storage']['cable'],
                      d['power']['masts'], d['power']['relays'], [d['output']['at'], d['power']['motor']]]
        occupied = set(cells) - {(0, -4, -5)}
        for structure in structures:
            for v in structure:
                self.assertNotIn(tuple(v[:3]), occupied)
                occupied.add(tuple(v[:3]))

    def test_as_built(self):
        survey = d['deckSurvey']
        plug_x, plug_y, plug_z, plug = survey['plug']
        actual = Counter(d['floorPalette'][plug if (x, y, z) == (plug_x, plug_y, plug_z) else k]
                         for x, y, z, k in d['floor'])
        self.assertEqual(actual, survey['installed'])
        self.assertEqual(sum(actual.values()), survey['cells'])
        self.assertTrue(8 <= survey['minimumBlockLight'] <= survey['maximumBlockLight'] <= 15)

    def test_route(self):
        s = d['storage']
        self.assertEqual(len(s['cable']), 31)
        route = [s['tee'], *s['cable'], d['output']['at']]
        for a, b in zip(route, route[1:]):
            self.assertEqual(sum(abs(x-y) for x, y in zip(a,b)), 1)
        self.assertEqual(s['mode'], 'READ')
        self.assertEqual(set(d['output']['reserve']), {'oreRedstone', 'oreCinnabar', 'oreClathrateRedstone', None})
        self.assertFalse(d['output']['void'])
        power = d['power']
        spans = power['spans']
        self.assertEqual([v['end'] for v in spans[:3]], [*power['relays'],power['motor']])
        self.assertEqual([v['start'] for v in spans[1:3]], power['relays'])
        from math import dist
        for link, limit in zip(spans, (16,16,16,32)):
            self.assertEqual(link['length'], round(dist(link['start'], link['end']), 2))
            self.assertLessEqual(link['length'], limit)
        self.assertEqual(spans[-1]['end'], [1,-1,-7])

    def test_commissioned_return(self):
        trial = d['commissioning']
        self.assertEqual(trial['assembled'], {'excavator': 39, 'wheel': 29})
        self.assertEqual(sum(trial['assembled'].values()), len(d['machine']))
        self.assertEqual(trial['temporarySupportsRemaining'], 0)
        self.assertTrue(trial['manualStopAfterTest'])
        self.assertTrue(trial['motorAttached'])
        self.assertEqual(trial['insulatedSpans'], 3)
        self.assertEqual(trial['timerTicks'], d['console']['ticks'])
        self.assertTrue(40 <= trial['firstLiveRunSeconds'] <= 53)
        self.assertEqual(trial['firstDrawerCounts'], [3, 4, 7, 0])
        self.assertEqual(d['output']['actualItems'], [
            'thermalfoundation:ore_fluid@2', 'thaumcraft:ore_cinnabar@0',
            'minecraft:redstone_ore@0', None])
        self.assertEqual(set(d['output']['locks']), {'LOCK_EMPTY', 'LOCK_POPULATED'})
        self.assertEqual(d['storage']['mode'], 'READ')
