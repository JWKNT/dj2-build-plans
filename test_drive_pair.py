import json
import unittest
import xml.etree.ElementTree as xml
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).parent / 'hub-service-walk/excavator'

def read(name):
    return json.loads((ROOT / name).read_text())

class DrivePair(unittest.TestCase):
    def test_layers(self):
        pair = read('drive-pair.json')
        cells = {tuple(q[:3]): q[3] for q in pair['cells']}
        self.assertEqual(len(cells), 80)
        for plan in pair['centers']:
            bay = read(plan)
            self.assertEqual(pair['hammer'], bay['hammer'])
            self.assertEqual(pair['operator'], bay['landing']['operatorFeet'])
            self.assertEqual(cells, {tuple(q[:3]): q[3] for q in bay['machine']} |
                             {tuple(q): 'd' for q in bay['temporary']})
            self.assertEqual(pair['formedPalette'], bay['machinePalette'])
        placed = pair['placementPalette']
        self.assertEqual(set(placed.items()) - set(pair['formedPalette'].items()),
                         {('d', 'minecraft:dirt@0'), ('S', 'thermalfoundation:storage_alloy@0')})
        self.assertEqual(Counter(placed[t] for t in cells.values() if t != 'd'), pair['partsPerWheel'])
        self.assertEqual(sum(pair['partsPerWheel'].values()), 68)
        self.assertEqual(pair['partsPerWheel'][placed['S']], 9)
        self.assertEqual(pair['temporaryPerBuild']['installed'], list(cells.values()).count('d'))
        svg = xml.parse(ROOT / 'drive-pair.svg')
        labels = [t.text for t in svg.iter('{http://www.w3.org/2000/svg}text')]
        self.assertEqual(Counter(t for t in labels if t in placed), Counter(cells.values()) + Counter(placed.keys()))

    def test_common_supply(self):
        pair = read('drive-pair.json')
        self.assertEqual(pair['maxConcurrentRuns'], 1)
        self.assertEqual(pair['centers'], {'magnetite.json': [0,0,0], 'cinnabar-plan.json': [37,0,0]})
        occupied = set()
        for name, offset in pair['centers'].items():
            bay = read(name)
            self.assertEqual(bay['console']['ticks'], pair['timerTicks'])
            start = bay['power']['spans'][0]['start']
            self.assertEqual([a+b for a,b in zip(start, offset)], pair['supplyFromMagnetite'])
            for row in pair['cells']:
                pos = tuple(x+y for x,y in zip(row, offset))
                self.assertNotIn(pos, occupied)
                occupied.add(pos)
        self.assertEqual(len(occupied), 160)

    def test_new_drive(self):
        proof = read('magnetite.json')['secondDrive']
        self.assertEqual((proof['excavatorParts'], proof['bucketWheelParts']), (39, 29))
        self.assertEqual(proof['temporarySupportsRemaining'], 0)
        self.assertEqual(proof['placement'], 'drive-pair.json')
        for k in ('motorConnected','busActive','upgradedDrawer','manualStopAfterTest'):
            self.assertTrue(proof[k])
        batch = proof['firstBatch']
        self.assertEqual(batch['floorCellsUnchanged'], len(read('magnetite.json')['footprint']))
        self.assertEqual(batch['before'], [0]*4)
        self.assertEqual(batch['after'], [14, 0, 0, 0])
        self.assertTrue(42 <= batch['seconds'] < 54)
        self.assertGreaterEqual(proof['light']['min'], 8)
