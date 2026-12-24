import unittest
import json
from pathlib import Path

class MillRoute(unittest.TestCase):
    def test_separation(self):
        base = Path(__file__).parent / "hub-service-walk/excavator"
        spec = json.loads((base/"mill-route.json").read_text())
        trunk = json.loads((base/spec["source"]).read_text())
        self.assertEqual(spec["origin"], trunk["origin"])
        self.assertEqual(spec["axes"], trunk["axes"])
        self.assertEqual(spec["attach"], trunk["original"]["cable"][-1])
        self.assertEqual(spec["drawerBus"], trunk["original"]["drawerBus"])
        route = [spec["attach"], *spec["lay"], spec["close"], spec["millCorner"]]
        self.assertEqual(len(route), 42)
        self.assertEqual(len(set(map(tuple, route))), len(route))
        other = trunk["carrier"] + trunk["new"]["cable"] + [trunk["new"]["join"], trunk["new"]["next"]]
        def distance(a, b):
            return sum(abs(x-y) for x, y in zip(a, b))
        for i, pos in enumerate(route):
            self.assertNotIn(pos, [spec["separate"], spec["keepOpen"]])
            self.assertTrue(all(distance(pos, q)>1 for q in other))
            self.assertEqual([j for j, q in enumerate(route) if distance(pos, q)==1],
                             [j for j in (i-1, i+1) if j in range(len(route))])
        self.assertEqual(spec["keepOpen"], trunk["airGap"])
        self.assertEqual(spec["separate"][::2], spec["millCorner"][::2])
        self.assertLess(spec["separate"][1], spec["millCorner"][1])
        self.assertEqual(distance(spec["millBus"],spec["millCorner"]),6)

    def test_hall_terminal(self):
        folder = Path(__file__).parent / "hub-service-walk/farming"
        d = json.loads((folder / "hall-terminal.json").read_text())
        main = json.loads((folder / d["source"]).read_text())
        for key in ("axes", "origin", "millBus"):
            self.assertEqual(main[key], d[key])
        self.assertEqual(d["cable"], main["glass"])
        path = [d["millBus"], *d["via"], d["tap"], *d["path"]]
        self.assertEqual(len(d["path"]), 8)
        self.assertEqual(len(set(map(tuple, path))), len(path))
        for a, b in zip(path, path[1:]):
            self.assertEqual(sum(abs(x-y) for x,y in zip(a,b)), 1)
        x, y, z = path[-1]
        self.assertEqual([x, y-1, z], d["lamp"])
        self.assertEqual(d["channels"] + d["spare"], 8)
        self.assertEqual(d["face"], "south")
        self.assertEqual(d["covers"] + d["facades"], [])
