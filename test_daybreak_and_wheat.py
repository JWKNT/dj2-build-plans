import json
from pathlib import Path
import unittest


class ServiceConnections(unittest.TestCase):
    root = Path(__file__).parent / "hub-service-walk"

    def test_me_return(self):
        room = json.loads((self.root / "thermal/layout.json").read_text())
        branch = room["dustImport"]
        path = [tuple(branch["source"])] + list(map(tuple, branch["path"]))
        self.assertEqual(path[0], (17, -1, 4))
        self.assertEqual(len(set(path)), 12)
        self.assertEqual(len(path), 12)
        for a, b in zip(path, path[1:]):
            self.assertEqual(sum(abs(x-y) for x, y in zip(a, b)), 1)
        # No link to the tunnel carrier at E15 or any point farther west.
        self.assertTrue(all(x > 15 for x, _, _ in path))
        x, h, z = path[-1]
        self.assertEqual(branch["face"], "west")
        self.assertEqual([x-1, h, z], room["returnLine"]["output"]["at"])
        self.assertEqual(branch["target"], [x-1, h, z])
        self.assertEqual(branch["channels"], 1)

    def test_bed(self):
        bed = json.loads((self.root / "farming/pilot.json").read_text())
        crops = {tuple(p) for p in bed["crops"]}
        self.assertEqual(len(crops), 19)
        self.assertIn((1, 0, -3), crops)
        self.assertEqual({(x, h-1, z) for x, h, z in crops}, set(map(tuple, bed["farmland"])))
        self.assertFalse(crops.intersection(map(tuple, bed["pilot"].values())))
        for x, h, z in crops:
            self.assertEqual(h, 0)
            self.assertLessEqual(max(abs(x), abs(z)), bed["station"]["radius"])
            self.assertLessEqual(max(abs(x-1), abs(z-1)), 4)
        self.assertEqual(bed["station"]["east"], "PUSH")
        self.assertEqual(bed["pilot"]["birch 1x2 facing east"], [1, 0, 0])
        self.assertEqual(bed["insulatedMVroute"][-2:], [[3, 3, -1], bed["pilot"]["MV connector"]])
