import json
from pathlib import Path
from unittest import TestCase
from xml.etree import ElementTree

class OuterSurvey(TestCase):
    def test_grid(self):
        root = Path(__file__).parent / 'hub-service-walk' / 'excavator'
        outer = json.loads((root / 'outer-cores.json').read_text())
        near = json.loads((root / outer['base']).read_text())
        self.assertEqual(near['anchor'], outer['anchor'])
        self.assertEqual(near['axes'], outer['axes'])
        rows = outer['records'] + near['records']
        points = {tuple(r['position']):r for r in rows}
        self.assertEqual(len(rows), 50)
        self.assertEqual(len(points), 50)
        self.assertEqual(points[3,-4]['name'], 'Certus Quartz')
        self.assertEqual(points[-3,2]['name'], 'Yellorium')
        self.assertNotIn('Quartzite', [r['name'] for r in rows])
        self.assertEqual(sum(r.get('atSampling')==38400 for r in outer['records']), 24)
        for row in outer['records']:
            self.assertAlmostEqual(sum(row['mix'].values()), 1.0)
        svg = ElementTree.parse(root / 'outer-survey.svg')
        labels = {(int(n.get('x')),int(n.get('y'))):n.text for n in svg.iter('{http://www.w3.org/2000/svg}text')}
        for (x,z), r in points.items():
            name = r['name']
            self.assertEqual(labels[(125+(x+4)*103,165+(z+5)*61)], 'Certus' if name=='Certus Quartz' else name)
