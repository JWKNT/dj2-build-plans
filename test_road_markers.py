"""Check road posts against rails and directions against the entry frame."""
import json
import unittest
from test_service_hatch import SITE, read
from test_tower_windows import structure


class RoadMarkers(unittest.TestCase):
    def test_posts_and_labels(self):
        frame = {tuple(r[:3]) for r in read("hatch.json")["blocks"]}
        for name in ("road-markers", "hatch-labels"):
            plan = read(name + ".json")
            cells = {tuple(r[:3]): r[3] for r in plan["blocks"]}
            labels = {tuple(r[:3]): r[3] for r in plan.get("labels", [])}
            self.assertEqual(len(cells), len(plan["blocks"]))
            self.assertFalse(frame.intersection(cells))
            if labels:
                self.assertEqual(set(labels), set(cells))
                for y, heading in ((3, "A"), (2, "B FARM")):
                    self.assertIn((79, y, 7), frame)
                    self.assertEqual(labels[79, y, 6][0], heading)
                    self.assertIn((79, y, 9), frame)
                    self.assertEqual(plan["properties"][cells[79, y, 10]], {"facing": "south"})
                self.assertEqual(labels[79, 3, 10], ["HATCH B", "STAIR EXIT -63", "GALLERY -122", "SOUTH TO LOCK"])
                self.assertEqual(labels[79, 2, 10], ["AIRLOCK", "OUTER S21", "INNER S23", "KEEP INNER SHUT"])
                self.assertEqual(plan["inventory"], {"minecraft:sign@0": 4})
                self.assertEqual(len(labels), 4)
            else:
                self.assertEqual(cells, {(x, y, z): "X" if y == 2 else "L"
                                         for x in (27, 44, 62) for y in (2, 3) for z in (-4, 4)})
            nbt = structure(SITE / (name + ".nbt"))
            self.assertEqual(nbt["entities"], [])
            for b in nbt["blocks"]:
                q = tuple(a + v for a, v in zip(b["pos"], plan["bounds"][0]))
                c = cells.pop(q)
                self.assertEqual(nbt["palette"][b["state"]],
                                 {"Name": plan["palette"][c].split("@")[0], "Properties": plan["properties"][c]})
                if q in labels:
                    self.assertEqual(labels[q], [json.loads(b["nbt"]["Text" + str(i)])["text"] for i in range(1, 5)])
            self.assertFalse(cells)
