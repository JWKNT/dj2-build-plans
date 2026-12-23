"""Check surveyed equipment and preserve the one open landing."""
import unittest
from xml.etree import ElementTree
from test_service_hatch import SITE, read
from test_tower_windows import structure


class Production(unittest.TestCase):
    def test_coordinates(self):
        p=read('ninefold-live.json')
        self.assertEqual(p['anchor'],read('ninefold-equipment.json')['anchor'])
        self.assertEqual(p['landing'],[80,-122,25])
        plots={(x,y,z) for x,y,z,n in p['bed_and_foot_light'] if 0<=n<=3}
        self.assertEqual(plots,{(x,-122,z) for x in range(80,85) for z in range(25,34)}-{tuple(p['landing'])})
        cells={(x,y,z):c for x,y,z,c,_ in p['blocks']}
        self.assertEqual(len(cells),16)
        self.assertEqual({q for q,c in cells.items() if c=='B'}, {(79,-122,z) for z in range(26,34)})
        self.assertEqual(cells[79,-121,25],'M')
        self.assertEqual(cells[79,-120,25],'T')
        for z in (26,29,32):
            self.assertEqual(cells[85,-121,z],'F')
            self.assertEqual(cells[84,-120,z],'L')
        self.assertEqual(p['states']['B']['facing'],'north')
        self.assertEqual(p['states']['F']['facing'],'west')
        self.assertEqual(p['states']['M']['facing'],'south')
        self.assertTrue(all(p['states'][i]['powered']=='true' for i in 'LFMT'))
        self.assertEqual(ElementTree.parse(SITE/'ninefold-live.svg').getroot().get('role'),'img')
        data=structure(SITE/'ninefold-live.nbt')
        self.assertEqual(data['size'],[7,3,9])
        self.assertEqual(len(data['blocks']),len(cells))
        seen={}
        for v in data['blocks']:
            q=tuple(i+j for i,j in zip(v['pos'],p['bounds'][0]))
            seen[q]=data['palette'][v['state']]
        self.assertEqual(seen,{q:{'Name':p['palette'][c].split('@')[0],'Properties':p['states'][c]} for q,c in cells.items()})

    def test_masher_service(self):
        p=read('ninefold-live.json')
        m=p['masher_service']
        x,y,z=m['at']
        self.assertIn([x,y,z,'M','masher'],p['blocks'])
        self.assertEqual(m['rear_covers'],[[x,y,z-1],[x,y,z-2]])
        self.assertEqual(m['stand'],[x,y-1,z-3])
        self.assertEqual(m['material'],'undergroundbiomes:igneous_cobble@1')
        self.assertEqual(m['slots'],[[0,'mob_grinding_utils:saw_upgrade@0',3,'Sharpness'],
                                     [1,'mob_grinding_utils:saw_upgrade@1',2,'Looting']])
