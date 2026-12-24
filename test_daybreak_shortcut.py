from pathlib import Path
import unittest,json

class Shortcut(unittest.TestCase):
    plan=json.loads((Path(__file__).parent/'hub-service-walk/thermal/shortcut.json').read_text())
    def test_lanes(self):
        t={(x,y,z):c for x,y,z,c,_ in self.plan['blocks']}
        self.assertEqual(len(t),31)
        for x,z in ((10,13),(11,14)):
            lane=[(x,j-17,j)for j in range(11,14)]
            if x==11:lane.extend([(11,-4,14),(10,-4,14)])
            lane.extend([(i,6-i,z) for i in range(9,5,-1)])
            self.assertEqual([t[q]for q in lane],list('JJJ'+('LE'if x==11 else '')+'QQQQ'))
            for a,b in zip(lane,lane[1:]):
                self.assertEqual(abs(a[0]-b[0])+abs(a[2]-b[2]),1)
                self.assertIn(b[1]-a[1],(0,1))
            for i,y,j in lane:
                self.assertTrue(all((i,y+h,j)not in t for h in (1,2)))
        self.assertFalse(set(map(tuple,self.plan['keepOpen']))&t.keys())
    def test_relay_and_opening(self):
        self.assertEqual(self.plan['insulatedMV'],[[7,-3,12],[7,-3,15],[10,-2,15]])
        self.assertEqual(self.plan['relay'],self.plan['insulatedMV'][1])
        self.assertEqual(len(set(tuple(q[:3]) for q in self.plan['removeFirst'])),12)
