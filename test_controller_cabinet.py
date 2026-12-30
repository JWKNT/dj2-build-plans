import json
from pathlib import Path
import unittest


class ControllerCabinet(unittest.TestCase):
    def setUp(self):
        root = Path(__file__).parent / "me-hub"
        self.plan = json.loads((root / "controller-cabinet.json").read_text())
        self.feed = json.loads((root / "roof-feed.json").read_text())
        self.blocks = {tuple(b["at"]): b["block"] for b in self.plan["blocks"]}

    def test_every_position_is_used_once(self):
        self.assertEqual(len(self.blocks), len(self.plan["blocks"]))
        taken = set(self.blocks) | {tuple(p) for p in self.plan["shelf"]["row"]}
        machines = {tuple(m["at"]) for m in self.plan["machines"]}
        self.assertFalse(taken & machines)
        self.assertFalse(taken & {tuple(p) for p in self.plan["keep_free"]})

    def test_moved_cable_stays_behind_the_wall(self):
        old, new = (self.plan["moved_cable"][k] for k in ("from", "to"))
        for a, b in zip(new, new[1:]):
            self.assertEqual(sum(abs(i - j) for i, j in zip(a, b)), 1)
        self.assertFalse({tuple(p) for p in new} & set(self.blocks))
        self.assertTrue({tuple(p) for p in old if p[1] > 0} <= set(self.blocks))

    def test_shelf_rests_on_the_rim(self):
        for x, y, z in self.plan["shelf"]["row"]:
            self.assertIn((x, y - 1, z), self.blocks)

    def test_lower_cell_matches_the_roof_feed(self):
        cell = [m["at"] for m in self.plan["machines"] if m["item"] == self.feed["cells"]["item"]]
        self.assertEqual(cell, [self.feed["cells"]["controller"]["at"]])


if __name__ == "__main__":
    unittest.main()
