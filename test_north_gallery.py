"""Check that the gallery, both overlays and the landing use matching stone."""
from collections import Counter
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).parent
GALLERY = ROOT / 'hub-drawer-gallery'


def read(p):
    return json.loads(p.read_text(encoding='utf8'))


class NorthGallery(unittest.TestCase):
    def test_palette(self):
        expected = {'A': 'atum:limestone@0',
                    'K': 'undergroundbiomes:igneous_stone@1',
                    'L': 'chisel:glowstone1@15'}
        for folder in (GALLERY, ROOT / 'aster-north-landing'):
            plan = read(folder / 'plan.json')
            counts = Counter(row[3] for row in plan['blocks'])
            for code, key in expected.items():
                entry = plan['palette'][code]
                self.assertEqual(f"{entry['id']}@{entry['meta']}", key)
                self.assertEqual(entry['count'], counts[code])
        star = read(GALLERY / 'north-star.json')
        for code, key in expected.items():
            self.assertEqual(star['palette'][code], key)
        self.assertEqual(Counter(row[3] for row in star['frame']), {'K': 9, 'A': 4})
        self.assertEqual(star['panel']['counts'], {'C': 260, 'L': 128})
        for code, n in star['panel']['counts'].items():
            self.assertEqual(''.join(star['panel']['rows']).count(code), n)

    def test_metals(self):
        overlay = read(GALLERY / 'metals.json')
        shell = read(GALLERY / 'plan.json')
        counts = Counter(c for x, h, z, c, phase in shell['blocks']
                         if -z in overlay['floor_depths'])
        self.assertEqual(counts, overlay['shell_counts'])
        caps = {tuple(r['at']): r['cap'] for r in overlay['positions'] if 'cap' in r}
        self.assertEqual(caps, {(x, 4, z): 'atum:limestone@0'
                                for x in (-4, 4) for z in (-25, -28)})
