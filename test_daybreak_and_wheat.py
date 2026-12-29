import json
from pathlib import Path
import unittest


class ServiceConnections(unittest.TestCase):
    root = Path(__file__).parent / "hub-service-walk"

    def test_me_return(self):
        room = json.loads((self.root / "thermal/layout.json").read_text())
        branch = room["dustImport"]
        path = [tuple(branch["source"])] + list(map(tuple, branch["path"]))
        self.assertEqual(path[:3], [(14, -1, 4), (14, -1, 5), (15, -1, 5)])
        self.assertEqual(len(set(path)), 13)
        self.assertEqual(len(path), 13)
        for a, b in zip(path, path[1:]):
            self.assertEqual(sum(abs(x-y) for x, y in zip(a, b)), 1)
        # Anchors separate the terminal from the two longer routes.
        stop = branch["separator"]
        self.assertEqual(stop["at"], [15, -1, 4])
        self.assertEqual(stop["face"], "south")
        self.assertEqual(stop["part"], "appliedenergistics2:part@120")
        self.assertNotIn((17, -1, 5), path)
        self.assertTrue(all(x > 15 for x, _, _ in path[3:]))
        north = branch["northSeparator"]
        self.assertEqual(north, dict(stop, face="north"))
        outputs = branch["outputs"]
        self.assertEqual(outputs["south"]["load"], 8)
        terminal = branch["terminal"]
        self.assertEqual(tuple(terminal["at"]), path[-2])
        self.assertEqual(terminal["face"], "south")
        self.assertEqual(terminal["part"], "appliedenergistics2:part@360")
        self.assertEqual(terminal["up"], outputs["south"]["load"])
        self.assertEqual(terminal["down"], terminal["up"] - 1)
        self.assertEqual(outputs["east"]["load"], 1)
        self.assertEqual(outputs["north"]["load"], 8)
        self.assertFalse(outputs["north"]["reserved"])
        junction = json.loads((self.root / "thermal" / branch["junction"]).read_text())
        self.assertEqual(outputs["east"]["path"], junction["separateInput"]["terminalPath"])
        self.assertEqual(sum(junction["endpoints"]["ore"].values()), outputs["north"]["load"])
        routes = {"south": path[1:]}
        for face in ("north", "east"):
            route = list(map(tuple, outputs[face]["path"]))
            for a, b in zip([path[0]] + route, route):
                self.assertEqual(sum(abs(x-y) for x,y in zip(a,b)), 1)
            routes[face] = route
        routes["north"].append(tuple(outputs["north"]["stub"]))
        for face, route in routes.items():
            bus = outputs[face]
            self.assertEqual(len(bus["consumers"]), bus["load"])
            self.assertLessEqual(bus["load"] + len(bus.get("reserved", [])), 8)
            for p in route:
                self.assertNotIn(list(p), branch["keepClear"])
                self.assertNotEqual(list(p), branch["infill"]["at"])
        for side in ("north", "south"):
            adjacent = [(p,q) for p in routes["east"] for q in routes[side]
                        if sum(abs(x-y) for x,y in zip(p,q)) <= 1]
            self.assertEqual(adjacent, [(tuple(stop["at"]), routes[side][1])])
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
