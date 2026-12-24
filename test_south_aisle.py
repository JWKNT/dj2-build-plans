"""Cross-check the floor, wire posts and their parent diagrams."""
import json
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET


class SouthAisle(unittest.TestCase):
    site = Path(__file__).parent / "hub-service-walk/excavator"

    def read(self, name):
        return json.loads((self.site / (name + ".json")).read_text())

    def test_grid(self):
        a = self.read("south-aisle")
        edge = self.read("east-rail")
        for key in ("anchor", "axes", "covers", "facades"):
            self.assertEqual(a[key], edge[key])
        for key, material in a["palette"].items():
            self.assertEqual(material, edge["palette"][key])
        floor = set(map(tuple, a["floorLights"]))
        preserve = set(map(tuple, a["keepBelow"]))
        self.assertEqual(len(floor), 11)
        self.assertEqual(a["existingLight"], [11, 0, -1])
        self.assertEqual(floor, {(x, 0, z) for x in (6, 11, 17)
                                 for z in (1, 7, 13, 19)} - {(11, 0, 1)})
        self.assertTrue(all((x, -1, z) not in preserve for x, _, z in floor))
        self.assertTrue(all((5, -1, z) in preserve for z in range(24)))
        self.assertEqual(len(set(map(tuple, a["removedTorches"]))), 9)
        self.assertGreaterEqual(a["perimeterCheck"]["minLight"], 8)
        self.assertEqual(a["perimeterCheck"]["blocks"], 2100)
        s = a["survey"]
        self.assertEqual(s["clearPositions"], 510)
        bench = a["toolBench"]
        self.assertEqual(bench["stationBlock"], "tconstruct:tooltables@0")
        self.assertEqual(bench["chest"], [9, 1, 15])
        self.assertEqual(bench["station"], [10, 1, 15])
        self.assertEqual(bench["access"], [[9, 1, 14], [10, 1, 14], [8, 1, 15]])
        self.assertGreaterEqual(min(map(int, s["lightCounts"])), 8)
        self.assertEqual(sum(s["lightCounts"].values()), s["clearPositions"])
        svg = ET.parse(self.site / "south-aisle.svg")
        tiles = svg.findall(".//{*}rect[@width='20'][@height='20']")
        self.assertEqual(len(tiles), 21 * 28)
        gold = {((int(t.get("x")) - 49)//22 + 3, 0, (int(t.get("y")) - 124)//22 - 3)
                for t in tiles if t.get("fill") == "#ffbf58"}
        self.assertEqual(gold, floor)

    def test_coal_clearance(self):
        aisle = self.read("south-aisle")
        wheel = aisle["coalWheel"]
        self.assertEqual(wheel["center"], [12, 4, 2])
        expected = {(x, 0, z) for x in (11, 12, 13) for z in (1, 2, 3)}
        expected.update({(12, 0, 0), (12, 0, 4)})
        self.assertEqual(len(wheel["floor"]), 11)
        self.assertEqual({tuple(row[:3]) for row in wheel["floor"]}, expected)
        for x, _, z, key in wheel["floor"]:
            rock = "sedimentary" if z < 2 else "metamorphic"
            self.assertEqual(key, f"undergroundbiomes:{rock}_stone@4")
        lights = set(map(tuple, aisle["floorLights"]))
        lights.add(tuple(aisle["existingLight"]))
        self.assertTrue(expected.isdisjoint(lights))
        landing = self.read("landing-lights")
        self.assertEqual(landing["coalLight"], [0, 0, 19])
        self.assertEqual([11 + landing["coalLight"][0], 0, landing["coalLight"][2] - 20],
                         aisle["existingLight"])
        svg = ET.parse(self.site / "south-aisle.svg")
        outlines = svg.findall(".//{*}rect[@stroke='#ed9985']")
        self.assertEqual({((int(t.get("x"))-50)//22+3, 0, (int(t.get("y"))-125)//22-3)
                          for t in outlines}, expected)

    def test_posts(self):
        a = self.read("south-aisle")
        power = self.read("cinnabar-plan")["power"]
        posts = a["posts"]
        self.assertEqual(posts["signal"]["foot"], [19, 1, -3])
        self.assertEqual(posts["power"]["foot"], [21, 1, 16])
        self.assertEqual([posts[k]["connections"] for k in ("signal", "power")], [4, 3])
        for p in posts.values():
            self.assertEqual(p["layers"], list("BSL"))
        self.assertEqual(len(power["masts"]), len(power["mastBlocks"]))
        self.assertEqual(power["mastBlocks"][-4:], [a["palette"][k] for k in "BSL"] +
                         [posts["power"]["support"]])
        self.assertEqual(power["relayItem"], posts["power"]["connector"])
