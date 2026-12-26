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

    def test_installed_feed(self):
        root = Path(__file__).parent / "hub-service-walk" / "farming"
        old = json.loads((root / "timber-wire.json").read_text())
        self.assertEqual(old["status"], "retired")
        d = json.loads((root / old["replacement"]).read_text())
        returns = json.loads((root / d["branch"]).read_text())
        for k in ("origin", "axes"):
            self.assertEqual(d[k], returns[k])
        self.assertIn(d["trunk"][0], returns["birch"])
        self.assertEqual(len(d["trunk"]), 19)
        self.assertEqual(d["sower"]["at"], [-19,-2,32])
        self.assertEqual(d["lamp"]["at"], [-19,-1,32])
        self.assertEqual(d["gatherer"]["at"], [-17,0,32])
        self.assertEqual(d["station"]["at"], [0,0,32])
        paths = [
            d["trunk"] + d["gathererBranch"] + [d["gatherer"]["at"]],
            d["trunk"] + d["gathererBranch"][:2] + d["sowerBranch"] + [d["sower"]["at"]],
            d["trunk"][:2] + d["stationBranch"] + d["birchCable"] + [d["station"]["at"]],
            [d["sower"]["at"]] + d["acaciaCable"] + [d["gatherer"]["at"]]
        ]
        for path in paths:
            self.assertEqual(len(set(map(tuple, path))), len(path))
            for a, b in zip(path, path[1:]):
                self.assertEqual(sum(abs(x-y) for x,y in zip(a,b)), 1)
            self.assertTrue(all(p not in path for p in (old["from"],old["to"],*d["planting"])))
