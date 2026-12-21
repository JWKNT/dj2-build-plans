import json,unittest
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as xml

class WorksLift(unittest.TestCase):
 def setUp(self):
  self.site=Path(__file__).parent/'hub-service-walk'/'excavator'
  self.d=json.loads((self.site/'lift.json').read_text())
  self.c={(x,h,z):k for x,h,z,k in self.d['blocks']}
 def test_parts(self):
  self.assertEqual(len(self.c),len(self.d['blocks']))
  self.assertEqual(Counter(self.c.values()),self.d['counts'])
  self.assertEqual(set(self.c.values()),set(self.d['palette']))
  self.assertEqual(len(self.c),90)
  xml.parse(self.site/'lift.svg')
 def test_stops(self):
  self.assertEqual(sorted(h for (x,h,z),k in self.c.items() if k=='E'),[0,20,40,60])
  for h in self.d['landings']:
   self.assertEqual(self.c[0,h,0],'E')
   self.assertFalse(any((0,h+i,0) in self.c for i in (1,2)))
   self.assertLessEqual(sum((0,h+i,0) in self.c for i in range(1,20)),4)
 def test_enclosures(self):
  for y in (20,40):
   self.assertEqual(self.c[0,y+3,0],'L')
   for i,j in ((1,0),(-1,0),(0,1),(0,-1)):
    self.assertEqual([self.c[i,y+h,j]for h in range(4)],['L','W','W','B'])
  self.assertFalse(any((1,h,1) in self.c for h in range(61)))
  self.assertEqual(self.c[0,59,0],'S')
