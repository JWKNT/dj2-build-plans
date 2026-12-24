"""Keep retired fittings out of the construction lists."""
import gzip
import json
import re
from pathlib import Path
import unittest


# Match registry IDs in a palette, in block entity data or in a parts list.
# The JSON walk skips historical removed_* records.
FITTING = re.compile(r'[a-z0-9_.-]+:[a-z0-9_./-]*?(?:facade|cover)(?=[^a-z]|$)', re.I)


class BareWiring(unittest.TestCase):
    def test_fitting_ids(self):
        for item in ('appliedenergistics2:facade@0', 'enderio:block_conduit_facade',
                     'thermaldynamics:cover', 'integrateddynamics:facade_block'):
            self.assertRegex(item, FITTING)
        for block in ('chisel:tyrian@11', 'minecraft:stone', 'enderio:block_conduit_bundle'):
            self.assertNotRegex(block, FITTING)

    def test_structure_downloads(self):
        root = Path(__file__).parent
        for template in root.rglob('*.nbt'):
            relative = template.relative_to(root)
            if any(part.startswith('.') for part in relative.parts):
                continue
            with self.subTest(template=str(relative)):
                raw = gzip.decompress(template.read_bytes())
                self.assertIn(b'palette', raw)
                # Registry names are ASCII. Preserve separators between NBT fields.
                self.assertNotRegex(raw.decode('latin1'), FITTING)

    def test_fittings(self):
        root = Path(__file__).parent
        for name in (
            'aster-foundry/gold-feed.json',
            'aster-foundry/iron-feed.json',
            'aster-foundry/ore-return.json',
            'aster-plinth/ports.json',
            'crusher-walk/coal-ports.json',
            'east-machine-gallery/counter-conduits.json',
            'hub-service-walk/excavator/cinnabar-plan.json',
            'hub-service-walk/excavator/drawer-link.json',
            'hub-service-walk/excavator/fleet.json',
            'hub-service-walk/excavator/magnetite.json',
            'hub-service-walk/excavator/mill-route.json',
            'hub-service-walk/excavator/parts.json',
            'hub-service-walk/farming/cutoffs.json',
            'hub-service-walk/farming/slime-collector.json',
            'me-hub/console.json',
            'me-hub/east-counter.json',
        ):
            with self.subTest(name=name):
                plan = json.loads((root / name).read_text())
                self.assertEqual(plan['wiring']['covers'], [])
                self.assertEqual(plan['wiring']['facades'], [])
                self.assertNotIn('installed_facades', plan)
                self.assertNotIn('covers', plan)
                self.assertNotIn('facades', plan)

    def test_gallery_bundles(self):
        folder = Path(__file__).parent / 'east-machine-gallery'
        plan = json.loads((folder / 'counter-conduits.json').read_text())
        machine = json.loads((folder / 'ninefold-equipment.json').read_text())
        self.assertEqual(plan['anchor'], machine['anchor'])
        self.assertEqual(plan['axes'], machine['axes'])
        self.assertEqual(plan['block'], 'enderio:block_conduit_bundle@0')
        actual = {tuple(r['at']): r['types'] for r in plan['fittings']}
        self.assertEqual(len(actual), len(plan['fittings']))
        expected = {(x, 1, -7): ['ItemConduit'] for start in (65, 69, 73, 77)
                    for x in (start, start+1)}
        for x in range(75, 80):
            expected[x, -120, 22] = ['EnderLiquidConduit']
            if x >= 77:
                expected[x, -120, 22].append('ItemConduit')
        for x, h in [(77, -121), (81, -121), (80, -119), (81, -119)]:
            expected[x, h, 22] = ['ItemConduit']
        self.assertEqual(actual, expected)

    def test_all_plan_records(self):
        """Historical fittings belong under removed_* even on superseded routes."""
        root = Path(__file__).parent
        def visit(value, path):
            if isinstance(value, dict):
                for key, entry in value.items():
                    self.assertNotRegex(key, FITTING, path)
                    if key.startswith('removed_'):
                        continue
                    here = f'{path}.{key}'
                    if key.lower() in ('cover', 'covers', 'facade', 'facades',
                                       'facadespernetwork', 'installed_facades', 'installed_covers'):
                        self.assertFalse(entry, here)
                    visit(entry, here)
            elif isinstance(value, list):
                for index, entry in enumerate(value):
                    visit(entry, f'{path}[{index}]')
            elif isinstance(value, str):
                self.assertNotRegex(value, FITTING, path)

        for plan in root.rglob('*.json'):
            relative = plan.relative_to(root)
            if not any(part.startswith('.') for part in relative.parts):
                visit(json.loads(plan.read_text()), str(relative))
