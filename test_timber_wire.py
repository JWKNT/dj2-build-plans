import json
from pathlib import Path
from unittest import TestCase


class TimberWire(TestCase):
    def test_farm_reference(self):
        root = Path(__file__).parent / "hub-service-walk" / "farming"
        plan = json.loads((root / 'west-terraces.json').read_text())
        line = json.loads((root / 'timber-wire.json').read_text())
        for k in ("origin", "axes"):
            self.assertEqual(line[k], plan[k])
        west,north,east,south = plan['area_bounds_inclusive_xzXZ']['Timber']
        x,y,z = line["knownObstruction"]
        self.assertEqual(z, north)
        self.assertTrue(west <= x <= east)
        self.assertEqual(line["from"], [0,y,north-1])
        self.assertEqual(line["to"], [west,y,north+6])
        # The projected centerline meets the east/south corner of the trim cell.
        self.assertEqual(x + z + 1, sum(line['from'][::2]))
        self.assertEqual(x + z + 1, sum(line['to'][::2]))
