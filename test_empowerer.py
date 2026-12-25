import json,unittest
from pathlib import Path
from collections import Counter
from xml.etree import ElementTree
root=Path(__file__).parent/'empowerer'
deck=json.loads((root/'deck.json').read_text())
line=json.loads((root/'equipment.json').read_text())
surface={(x,y,z):name for x,y,z,name,_ in deck['blocks']}
parts={(x,y,z):name for x,y,z,name in line['parts']}
def connected(seed,pts):
    seen={seed}
    while True:
        more={p for p in pts if any(sum(abs(i-j) for i,j in zip(p,q))==1 for q in seen)}
        if more<=seen:return seen
        seen.update(more)
class TestDaybreak(unittest.TestCase):
    def test_plan(self):
        self.assertEqual(len(surface),len(deck['blocks']))
        self.assertEqual(len(parts),len(line['parts']))
        self.assertFalse(surface.keys() & parts.keys())
        self.assertEqual(Counter(surface.values()),deck['counts'])
        self.assertEqual(deck['hubOffset'],line['hubOffset'])
        self.assertTrue(all(k not in repr([deck,line]) for k in ('facade','cover','thermaldynamics')))
        ElementTree.parse(root/'plan.svg')
    def test_power(self):
        feed=tuple(line['tap'])
        wire={p for p in parts if parts[p]=='cord'}
        self.assertEqual(len(wire),29)
        self.assertSetEqual(connected(feed,wire),wire|{feed})
        self.assertEqual(parts[0,1,0],'center')
        stations={(x,z) for (x,h,z),k in parts.items() if k=='stand' and h==1}
        self.assertEqual(stations,{(-3,0),(3,0),(0,-3),(0,3)})
        self.assertTrue(all((x,0,z) in wire for x,z in stations))
    def test_walk(self):
        floor={(x,z) for x in range(-4,5) for z in range(-4,5) if (x,0,z) in surface and (x,1,z) not in parts}
        self.assertEqual(len(floor),76)
        self.assertEqual(connected((-4,1),floor),floor)
        self.assertTrue(all((x,y,z) not in surface and (x,y,z) not in parts for x,z in floor for y in (1,2)))
        self.assertEqual([surface[-5,0,z] for z in (0,1)],['step','step'])
