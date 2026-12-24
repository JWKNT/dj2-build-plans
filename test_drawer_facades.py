"""Check the removal records against the actual cable path and service faces."""
from pathlib import Path
import json
import unittest

ROOT = Path(__file__).parent / "me-hub"
DIRECTIONS = {
    "north": (0, 0, -1), "south": (0, 0, 1),
    "east": (1, 0, 0), "west": (-1, 0, 0),
    "up": (0, 1, 0), "down": (0, -1, 0),
}


class DrawerFacades(unittest.TestCase):
    def test_open_faces(self):
        plan = json.loads((ROOT / "drawer-facades.json").read_text())
        link = json.loads((ROOT / "drawer-link.json").read_text())
        for field in ("anchor", "axes"):
            self.assertEqual(plan[field], link[field])
        self.assertEqual(plan["removed_part"], "appliedenergistics2:facade@0")
        self.assertEqual(plan["texture"], "chisel:tyrian@13")
        junction = link["branch_from"]
        tunnel = link["tunnel"]["at"]
        bus = link["storage_bus"]["at"]
        path = [junction] + link["transport_extension"] + link["downstream"]
        self.assertEqual(plan["leave_open"], [junction, tunnel, bus])
        expected = [p for p in path if p not in plan["leave_open"]]
        self.assertCountEqual([r["offset"] for r in plan["runs"]], expected)
        # Two south faces abut solid trim. All the other side faces are exposed.
        frame = [[3, -1, 21], [4, -1, 21]]
        for row in plan["runs"]:
            pos = row["offset"]
            exposed = []
            for name, delta in DIRECTIONS.items():
                q = [a + b for a, b in zip(pos, delta)]
                if q not in path and q not in frame and name != "up":
                    exposed.append(name)
            self.assertCountEqual(row["faces"], exposed, pos)
            self.assertEqual(len(set(row["fitted"])), len(row["fitted"]))
            self.assertLessEqual(set(row["fitted"]), set(exposed))
        self.assertEqual(plan["panels"], 56)
        self.assertEqual(plan["fitted"], 0)
        for count, field in [("panels", "faces"), ("fitted", "fitted")]:
            self.assertEqual(plan[count], sum(len(r[field]) for r in plan["runs"]))
