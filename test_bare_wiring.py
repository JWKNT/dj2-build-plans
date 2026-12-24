"""Keep retired fittings out of the construction lists."""
import json
from pathlib import Path
import unittest


class BareWiring(unittest.TestCase):
    def test_fittings(self):
        root = Path(__file__).parent
        for name in (
            'aster-foundry/gold-feed.json',
            'aster-foundry/iron-feed.json',
            'aster-foundry/ore-return.json',
            'aster-plinth/ports.json',
            'crusher-walk/coal-ports.json',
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

    def test_all_plan_records(self):
        """Historical fittings belong under removed_* even on superseded routes."""
        root = Path(__file__).parent
        def visit(value, path):
            if isinstance(value, dict):
                for key, entry in value.items():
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
                self.assertNotRegex(value.lower(), r'^[a-z0-9_]+:[a-z0-9_]*(?:facade|cover)(?:@|$)', path)

        for plan in root.rglob('*.json'):
            relative = plan.relative_to(root)
            if not any(part.startswith('.') for part in relative.parts):
                visit(json.loads(plan.read_text()), str(relative))
