import json
import math
import unittest
from pathlib import Path


class Magnetite(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        d = Path(__file__).parent / 'hub-service-walk/excavator'
        cls.site = json.loads((d / 'magnetite.json').read_text())
        cls.coal = json.loads((d / 'north.json').read_text())

    def test_structure(self):
        m = self.site
        self.assertEqual(m['machine'], self.coal['blocks'])
        self.assertEqual(m['console'], self.coal['console'])
        self.assertEqual(m['temporary'], self.coal['supports'])
        self.assertEqual(m['console']['ticks'], 840)
        self.assertEqual(m['directions']['stop'], 'east')
        parts = m['machine'] + m['console']['blocks'] + m['cutoff']
        occupied = {tuple(p[:3]) for p in parts}
        self.assertEqual(len(occupied), 68+17+7)
        self.assertFalse(occupied.intersection(map(tuple,m['temporary'])))
        for x,y,z in [r[:3] for r in m['machine']] + [m['output']['at']]:
            u,h,v = m['originFromMagnetiteNorthwestFloor']
            self.assertTrue(0<=x+u<16 and 0<=z+v<16)
            self.assertGreater(y+h, 0)

    def test_deck(self):
        m = self.site
        deck = set(map(tuple,m['footprint']))
        self.assertEqual(len(deck),85)
        self.assertEqual(sum(m['initialDeck'].values()),85)
        lamps = set(map(tuple,m['lighting']['lamps']))
        self.assertEqual(len(lamps), 8)
        self.assertTrue(lamps < deck)
        self.assertIn((m['operator'][0],-4,m['operator'][2]), lamps)
        for p in m['machine'] + m['temporary'] + m['console']['blocks']:
            self.assertIn((p[0],-4,p[2]), deck-lamps)

    def test_routes(self):
        m = self.site
        power = m['power']
        for span,limit in zip(power['spans'],[16,16,32]):
            distance = math.dist(span['start'],span['end'])
            self.assertAlmostEqual(distance,span['length'],places=2)
            self.assertLess(distance,limit)
        cable = m['storage']
        path = [cable['tee']] + cable['cable'] + [m['output']['at']]
        self.assertEqual(len(set(map(tuple,path))),29)
        for a,b in zip(path,path[1:]):
            self.assertEqual(math.dist(a,b),1)
        self.assertEqual([p for p in cable['cable'] if p in m['footprint']], cable['replaceDeck'])

    def test_works_split(self):
        path = Path(__file__).parent / 'hub-service-walk/excavator/works-split.json'
        fork = json.loads(path.read_text())
        first, second = fork['original'], fork['new']
        self.assertEqual(first['face'], 'south')
        self.assertEqual(second['face'], 'west')
        self.assertEqual(first['controllerInput'], {'at': [-5,3,-13], 'face':'up'})
        self.assertEqual(second['controllerInput'], {'at': [-4,3,-13], 'face':'up'})
        self.assertNotEqual(first['controllerInput'], second['controllerInput'])
        a = first['cable'] + [first['drawerBus']]
        b = second['cable'] + [second['join'],second['next']]
        self.assertEqual(len(second['cable']),11)
        for line in (fork['carrier'], [first['at']]+a, [second['at']]+b):
            self.assertEqual(len(set(map(tuple,line))),len(line))
            for cell,other in zip(line,line[1:]):
                self.assertEqual(math.dist(cell,other),1)
        for x in a:
            for y in b:
                self.assertGreater(math.dist(x,y),1)
        self.assertNotIn(fork['airGap'],a+b+fork['carrier'])
        self.assertEqual(math.dist(fork['airGap'],a[-2]),1)
        self.assertEqual(math.dist(fork['airGap'],b[-2]),1)

    def test_hammer_clearance(self):
        site = self.site
        x,y,z = site['hammer']['block']
        self.assertEqual(site['hammer']['face'], 'north')
        self.assertIn([x,y,z],[r[:3] for r in site['machine']])
        self.assertEqual(site['hammer']['clearFirst'],[x,y,z-1])
        self.assertEqual(site['output']['at'],site['hammer']['clearFirst'])
        self.assertEqual(site['commissioning']['removedParts'],len(site['machine']))

    def test_landing(self):
        d = self.site
        plan = d['landing']
        deck = set(map(tuple,d['footprint']))
        extension = {tuple(q[:3]) for q in plan['extraFloor']}
        self.assertEqual(len(extension),3)
        self.assertFalse(deck & extension)
        blocks = {tuple(q[:3]):q[3] for q in plan['blocks']}
        self.assertEqual(len(blocks),9)
        self.assertTrue(all((x,y-1,z) in deck|extension for x,y,z in blocks))
        for x in (4,5,6):
            self.assertIn('stairs',blocks[x,-3,-5])
        self.assertEqual(plan['stairs'],'south')
        x,y,z = plan['operatorFeet']
        self.assertEqual(plan['approach'],[x,y-1,z-2])
        self.assertEqual(blocks[x,y-1,z],'chisel:glowstone1@15')
        fixed=d['machine']+d['cutoff']+d['console']['blocks']
        self.assertFalse(set(blocks)&{tuple(p[:3])for p in fixed})
        self.assertEqual(d['commissioning']['driveParts'] + d['commissioning']['wheelParts'],68)

    def test_timed_output(self):
        info = self.site['commissioning']
        self.assertTrue(info['motorConnected'] and info['driveMoved'] and info['busActive'])
        run = info['firstRun']
        self.assertTrue(run['stopped'] and info['restartTest']['manualStopHeld'])
        self.assertEqual(run['floorChecked'],len(self.site['footprint']))
        self.assertGreaterEqual(run['startBankSignal'],12)
        self.assertGreaterEqual(run['secondsIncludingButton'],info['timerTicks']/20)
        self.assertEqual(run['slotsAfter'][2:],[0,0])
        for i in (0,1):
            self.assertGreater(run['slotsAfter'][i],run['slotsBefore'][i])
