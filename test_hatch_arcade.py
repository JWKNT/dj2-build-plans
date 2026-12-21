"""Match the walking route to the structure, the two hatch signs and the map."""
from collections import Counter
from xml.etree import ElementTree as ET
import unittest
from test_service_hatch import SITE, read
from test_tower_windows import structure


class HatchArcade(unittest.TestCase):
    def setUp(self):
        self.p = read("hatch-arcade.json")
        self.grid = {tuple(q[:3]): q[3] for q in self.p["blocks"]}

    def test_structure(self):
        plan = self.p
        self.assertEqual(len(self.grid), 23)
        self.assertEqual(len(plan["blocks"]), 23)
        self.assertEqual(Counter(self.grid.values()), dict(S=11, B=8, L=4))
        self.assertEqual(Counter(plan["palette"][c] for c in self.grid.values()), plan["inventory"])
        self.assertEqual("".join(self.grid[x, 4, 5] for x in range(76, 85)), "BSLSBSLSB")
        nbt = structure(SITE / "hatch-arcade.nbt")
        self.assertEqual(nbt["size"], [9, 3, 5])
        self.assertFalse(nbt["entities"])
        left = self.grid.copy()
        for b in nbt["blocks"]:
            q = tuple(a+i for a, i in zip(plan["bounds"][0], b["pos"]))
            c = left.pop(q)
            self.assertEqual(nbt["palette"][b["state"]], dict(
                Name=plan["palette"][c].split("@")[0], Properties=plan["properties"][c]))
        self.assertFalse(left)

    def test_clearances(self):
        for f in ("hatch", "north-hatch", "south-lookout", "hatch-labels", "deck-screen",
                  "four-points", "fork-signs", "rail-caps", "east-frame", "plan", "spiral"):
            existing = read(f + ".json")
            self.assertEqual(self.p["anchor"], existing["anchor"])
            self.assertTrue(set(self.grid).isdisjoint(tuple(q[:3]) for q in existing["blocks"]), f)
        deck = read("plan.json")
        keys = {tuple(q[:3]): q[3] for q in deck["blocks"]}
        for x,h,z,k in self.p["supports"]:
            block = deck["palette"][keys[x,h,z]]
            self.assertEqual(block["id"] + "@" + str(block["meta"]), k)
            self.assertEqual(self.grid[x,h+1,z], "B")
        lights = {(x,y,z): n for x,y,z,n in self.p["lane_light"]}
        self.assertEqual(len(lights), 21)
        self.assertEqual((min(lights.values()), max(lights.values())), (12, 14))
        for x,y,z in lights:
            self.assertTrue(all((x,y+h,z) not in self.grid for h in range(3)))
        self.assertTrue(all((78,1,z) in lights for z in range(4,11)))
        self.assertTrue({(80,1,6), (80,1,10)}.issubset(lights))

    def test_directions(self):
        labels = {tuple(q[:3]): q[3] for f in ("fork-signs", "hatch-labels")
                  for q in read(f + ".json")["labels"]}
        self.assertEqual(labels[77,2,3], ["HATCH TOWER", "A  NEAR / HILL", "B  FAR / FARM", "CLOSE HATCHES"])
        self.assertEqual(labels[79,3,6], ["A", "HILL", "THIS SIDE", "STAIRS EAST"])
        self.assertEqual(labels[79,2,6], ["B FARM", "RIGHT AISLE", "PASS RECESS", "LEFT AT LAMPS"])
        svg = ET.parse(SITE / "hatch-arcade.svg")
        markers = [tuple(map(int, v.get("data-lamp").split(","))) for v in svg.findall(".//*[@data-lamp]")]
        self.assertEqual(markers, [(78,4,z) for z in (5,7,9)])
        self.assertTrue(all(self.grid[q] == "L" for q in markers))
