"""The proposed route must clear existing structures and keep the ore landing."""
import unittest
from collections import Counter
from test_service_hatch import SITE, read
from test_tower_windows import structure


class LowerFlights(unittest.TestCase):
    def test_route(self):
        s = read("spiral.json")
        b = s["blocks"]
        self.assertEqual(b[130:135], [
            [78, -92, 6, "B", "landing"], [79, -92, 6, "W", "step"],
            [80, -93, 6, "W", "step"], [81, -94, 6, "L", "landing"],
            [82, -94, 6, "P", "preserve"]])
        self.assertIn(".ore.lead.", s["palette"]["P"])
        self.assertEqual(s["properties"]["P"], {"type": "black_granite"})
        self.assertEqual(b[153][:3], [83, -105, 6])
        self.assertEqual(b[164][:3], [80, -110, 12])
        self.assertEqual(b[180], [82, -122, 10, "R", "preserve"])
        reserved = {(x, h+j, z) for x, h, z, c, role in b[131:-3]
                    for j in range(-1 if role == "step" else 0, 4)}
        self.assertEqual(len(reserved), 49 * 4 + 30)
        for name in ("pilot", "reliquary-feed", "riser-chamber", "lower-return",
                     "landing", "passage", "quartz-pass", "ladder-arch"):
            plan = read(name + ".json")
            for key in ("blocks", "route", "preserve"):
                self.assertTrue(reserved.isdisjoint(tuple(r[:3]) for r in plan.get(key, [])), name)
        self.assertTrue(all((x, z) not in {(80, 8), (80, 9)} for x, h, z in reserved))
        counts = Counter("undergroundbiomes:igneous_stone_stairs@1" if t == "step"
                         else s["palette"][c] for x, h, z, c, t in b if t != "preserve")
        self.assertEqual(counts, s["inventory"])
        nbt = structure(SITE / "spiral.nbt")
        self.assertEqual(nbt["size"], [8, 124, 7])
        grid = {tuple(r[:3]): r[3] for r in b}
        for block in nbt["blocks"]:
            q = tuple(a + d for a, d in zip(s["bounds"][0], block["pos"]))
            c = grid.pop(q)
            self.assertEqual(nbt["palette"][block["state"]],
                             {"Name": s["palette"][c].split("@")[0], "Properties": s["properties"][c]})
        self.assertFalse(grid)
