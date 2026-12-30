import json
from collections import Counter
from pathlib import Path
import unittest
root=Path(__file__).parent
def read(file):
    return json.loads((root/file).read_text())
def adjacent(p,q):
    return sum(abs(a-b)for a,b in zip(p,q))==1
class TestCrystalRouting(unittest.TestCase):
    def test_feed(self):
        r=read('empowerer/routing.json')
        chain=[r['existingTap']]+r['glassCable']+[r['interface']['at'],r['input']['at']]
        self.assertEqual(len(set(map(tuple,chain))),32)
        self.assertTrue(all(adjacent(p,q) for p,q in zip(chain,chain[1:])))
        self.assertTrue(r['interface']['blocking'])
        self.assertEqual(r['interface']['face'],'north')
        self.assertEqual(chain[-1],[chain[-2][0],chain[-2][1],chain[-2][2]-1])
        wires=set(map(tuple,r['itemConduit']))
        self.assertFalse(wires&set(map(tuple,chain)))
        old={tuple(p[:3])for p in read('empowerer/equipment.json')['parts'] if p[-1]=='cord'}
        self.assertEqual(len(wires&old),17)
        self.assertEqual(wires-old,{(0,0,0)})
        for x,y,z in chain[-2:]:
            self.assertIn((x-1,y,z),wires)
    def test_filters(self):
        r=read('empowerer/routing.json')
        f=r['filters']
        outputs=r['interface']['patternOutputs']
        rules=read('aster-drive-bank/recursive-orders.json')['recipes']
        pool=[k for row in f.values()for k in row['accept']]
        self.assertEqual(len(pool),30)
        self.assertEqual(len(set(pool)),27)
        self.assertEqual(Counter(pool).most_common(1), [('actuallyadditions:item_solidified_experience@0', 4)])
        for v in f.values():
            self.assertEqual(v['item'], 'enderio:item_advanced_item_filter@0')
            self.assertEqual(len(v['accept']), len(set(v['accept'])))
        self.assertTrue(all(v['insertChannel']==r['input']['extractChannel'] for v in f.values()))
        self.assertNotEqual(f['center']['insertChannel'],f['center']['extractChannel'])
        self.assertEqual(f['center']['extractChannel'],r['interface']['receiveChannel'])
        self.assertEqual(outputs,[v['result']for v in r['tests']])
        for i,k in enumerate(outputs):
            self.assertEqual(rules[k]['ingredients'],Counter(v['accept'][i] for v in f.values()))
            t=r['tests'][i]
            self.assertEqual(t['after']-t['before'],t['count'])
