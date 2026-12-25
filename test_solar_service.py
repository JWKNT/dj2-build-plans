import json
from pathlib import Path
import unittest
from xml.etree import ElementTree as ET

class TestSolarService(unittest.TestCase):
    def test_transfer(self):
        d=json.loads((Path(__file__).parent/'solar-court/equipment.json').read_text())['isotopes']
        a,b,c=d['parts']
        x,y,z=a['at']
        self.assertEqual((a['face'],b['at'],c['at']),('east',[x+1,y,z],[x+1,y+1,z]))
        self.assertEqual((b['face'],b['west'],b['east']),('north',d['infuserGui']['right'],d['infuserGui']['left']))
        self.assertEqual(b['west'],a['output'])
        t=d['firstBatchMb']
        self.assertEqual(t['fuelCollected'],t['deuteriumIn']*2)
        self.assertEqual(t['lithiumIn'],t['deuteriumIn']+t['tritiumRemaining'])

    def test_service_plan(self):
        root=Path(__file__).parent/'solar-court'
        svg=ET.parse(root/'service.svg')
        parts=[t.text for t in svg.iter('{http://www.w3.org/2000/svg}text')]
        for label in 'AMWTFCIV':
            self.assertEqual(parts.count(label),1)
