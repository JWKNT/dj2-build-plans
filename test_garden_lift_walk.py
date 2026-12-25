"""Check both landings and the combined public walk map."""
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as XML
import json
import unittest


ROOT = Path(__file__).resolve().parent
NAMES = ("works-stone-walk", "cobbleworks-crossing", "middle-hall-landing", "garden-lift-walk")


def plan(key):
    return json.loads((ROOT / key / "plan.json").read_text())


class WalkSurvey(unittest.TestCase):
    def setUp(self):
        self.plans = list(map(plan, NAMES))
        self.grid = {}
        for name, doc in zip(NAMES, self.plans):
            self.assertEqual(doc["anchor"], self.plans[0]["anchor"])
            self.assertEqual(doc["axes"], ["east", "up", "south"])
            for x, y, z, key, phase in doc["blocks"]:
                self.assertEqual(y, 0)
                self.assertNotIn((x, z), self.grid)
                self.grid[x, z] = key
            self.assertEqual(name, doc["project"])

    def test_landing(self):
        self.assertEqual(Counter(row[3] for row in self.plans[2]["blocks"]), {"L":3, "P":34, "A":8})
        self.assertEqual({x for x in range(-11, -1) if self.grid.get((x, 44))=="L"}, {-11,-7,-3})
        for z in range(41, 46):
            self.assertEqual(self.grid[-9, z], "A")
        for z in [41, 43, 44]:
            self.assertEqual(self.grid[-5, z], "A")

    def test_alcove(self):
        self.assertEqual(Counter(row[3] for row in self.plans[3]["blocks"]), {"L":5, "P":54, "A":13})
        for z, bands in [(38, {-2,0,1,2,3}), (42, {0,1,2,3,4,6,7,8})]:
            self.assertEqual({x for x in range(-2,9) if self.grid.get((x,z))=="A"}, bands)
        for pos in [(-6,40),(-5,40),(-5,42),(-2,42),(-7,45),(-6,45),(-5,45),
                    (2,43),(4,38),(7,44),(0,43),(4,43)]:
            self.assertNotIn(pos, self.grid)
        for pos in [(7,42),(7,43),(8,43),(6,43),(6,44)]:
            self.assertIn(pos, self.grid)

    def test_recut(self):
        for doc, count, strokes in zip(self.plans[2:], [40,45], [54,64]):
            self.assertEqual(len(doc["changes"]),count)
            self.assertEqual(len({tuple(row[:3]) for row in doc["changes"]}),count)
            moves = 0
            for x, y, z, old, note in doc["changes"]:
                new = self.grid[x,z]
                self.assertNotEqual(old,new)
                a,b = [doc["palette"][k] for k in [old,new]]
                self.assertEqual(a["id"], "chisel:cobblestone")
                self.assertEqual(a["id"],b["id"])
                moves += abs(a["meta"]-b["meta"])
            self.assertEqual(moves,strokes)

    def test_walk_map(self):
        self.assertEqual(len(self.grid),225)
        svg = XML.parse(ROOT / NAMES[-1] / "walks.svg")
        cells = {(int(r.get("x")), int(r.get("y"))) for r in svg.findall(".//{*}rect")
                 if r.get("width")=="25" and int(r.get("x"))<605}
        all_points = set(self.grid) | {(-5,42),(7,44),(2,43),(4,38)}
        self.assertEqual(cells,{(62+27*(x+11),134+27*(z-22)) for x,z in all_points})
