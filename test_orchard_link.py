import json
import unittest
from pathlib import Path

folder = Path(__file__).parent
court = folder / 'cactus-court'
link = json.loads((court / 'return.json').read_text())
original = json.loads((court / 'plan.json').read_text())
counter = json.loads((folder / 'hub-service-walk/farming/farm-counter.json').read_text())


def distance(a, b):
    return sum(abs(i-j) for i,j in zip(a,b))


class OrchardLink(unittest.TestCase):
    def test_route(self):
        self.assertEqual(link['anchor'], original['anchor'])
        self.assertEqual(link['axes'], original['axes'])
        path = [link['chest'], *link['route'], link['attach']]
        self.assertEqual(len(set(map(tuple, path))), 40)
        self.assertTrue(all(distance(a,b) == 1 for a,b in zip(path,path[1:])))
        self.assertEqual(link['replace'][:3], path[1])
        palette = {k: f"{v['id']}@{v['meta']}" for k,v in original['palette'].items()}
        blocks = {tuple(r[:3]):palette[r[3]] for r in original['blocks']}
        self.assertEqual(blocks[tuple(path[1])], link['replace'][3])
        self.assertEqual(blocks[tuple(path[0])], 'minecraft:chest@2')
        self.assertEqual(link['item'], 'enderio:item_item_conduit@0')
        self.assertEqual(link['filter']['at'], path[1])
        self.assertEqual(link['filter']['extract'], 'white')
        self.assertFalse(link['filter']['insert'] or link['filter']['oreDict'])
        self.assertTrue(link['filter']['matchMeta'])
        self.assertFalse(link['channelsAdded'] or link['covers'] or link['facades'])

    def test_path(self):
        tiles = {tuple(row[:3]):row[3] for row in link['walk']}
        self.assertEqual(len(tiles), 27)
        lamps = [q for q,v in tiles.items() if v == 'chisel:glowstone1@15']
        self.assertEqual(len(lamps), 6)
        for x,y,z in tiles:
            self.assertFalse(any([x,y+i,z] in link['route'] for i in (1,2)))
            self.assertLessEqual(min(distance((x,y,z),p) for p in lamps), 3)

    def test_receiver(self):
        receiver = link['counter']
        self.assertEqual(receiver['origin'],counter['origin'])
        self.assertEqual(receiver['axes'],counter['axes'])
        self.assertEqual([receiver['lock']],link['filter']['whitelist'])
        self.assertEqual(receiver['lock'],'minecraft:cactus@0')
        self.assertTrue(receiver['lockEmpty'] and receiver['void'])
        egg, = [r for r in counter['drawers'] if r['lock']=='minecraft:egg@0']
        x,y,z = egg['at']
        self.assertEqual(receiver['drawer'],[x-1,y,z])
        self.assertEqual(receiver['foot'],[x-1,y-1,z])
        for k in ('wood','block','facing'):
            self.assertEqual(receiver[k],egg[k])
        self.assertNotIn(receiver['drawer'],[r['at'] for r in counter['drawers']])

    def test_completed_deck(self):
        walk = json.loads((court / 'service-walk.json').read_text())
        self.assertEqual(walk['anchor'], link['anchor'])
        self.assertEqual(walk['axes'], link['axes'])
        self.assertEqual(walk['clear'], link['guard'])
        deck = {(x,y,z):walk['palette'][k] for x,y,z,k,_ in walk['blocks']}
        self.assertEqual(len(deck),131)
        for x,y,z,k in link['walk']:
            self.assertEqual(deck[x,y,z],k)
        self.assertFalse(set(deck) & set(map(tuple,link['route'])))
        self.assertNotIn(tuple(walk['clear']),deck)
        self.assertEqual(list(deck.values()).count('chisel:glass@9'),40)
        self.assertEqual(list(deck.values()).count('chisel:tyrian@13'),13)

    def test_no_open_edges(self):
        walk = json.loads((court / 'service-walk.json').read_text())
        p = [tuple(walk['clear'])] + list(map(tuple,walk['lane']))
        self.assertEqual(len(p),26)
        self.assertEqual(len(set(p)),26)
        self.assertTrue(all(distance(a,b)==1 for a,b in zip(p,p[1:])))
        self.assertEqual(len(walk['light']),25)
        self.assertGreaterEqual(min(walk['light']),8)
        blocks = {tuple(r[:3]) for r in walk['blocks']}
        conduit = set(map(tuple,link['route']))
        for x,y,z in p[1:]:
            self.assertIn((x,y-1,z),blocks)
            for h in (y,y+1):
                self.assertNotIn((x,h,z),blocks | conduit)
            for dx,dz in ((0,1),(0,-1),(1,0),(-1,0)):
                self.assertIn((x+dx,y,z+dz), blocks | set(p))
        x,y,z=p[-1]
        self.assertEqual([x,y+6,z],link['chest'])
