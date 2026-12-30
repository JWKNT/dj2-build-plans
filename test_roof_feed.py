import json
from math import dist
from pathlib import Path
import unittest


class RoofFeed(unittest.TestCase):
    def setUp(self):
        self.root = Path(__file__).parent / "me-hub"
        self.feed = json.loads((self.root / "roof-feed.json").read_text())

    def test_connectors_cannot_overload_the_wire(self):
        limits, feed = self.feed["limits"], self.feed
        self.assertEqual(len(feed["connectors"]), limits["max_connectors_on_relay"])
        self.assertLessEqual(len(feed["connectors"]) * limits["connector_FE_per_tick"], limits["wire_FE_per_tick"])
        into = [w["start"] for w in feed["wires"] if w["end"] == feed["relay"]]
        self.assertEqual(sorted(into), sorted(feed["connectors"]))

    def test_run_is_continuous(self):
        run = self.feed["run"]
        self.assertEqual(len(run), 15)
        self.assertEqual(len({tuple(p) for p in run}), 15)
        for a, b in zip(run, run[1:]):
            self.assertEqual(sum(abs(i - j) for i, j in zip(a, b)), 1)
        for c in self.feed["connectors"]:
            self.assertEqual(sum(abs(i - j) for i, j in zip(c, run[-1])), 1)
        for row in self.feed["opened"]:
            self.assertIn(row["at"], run)

    def test_spans_fit_the_wire_length(self):
        for w in self.feed["wires"]:
            self.assertLessEqual(dist(w["start"], w["end"]), 16)


if __name__ == "__main__":
    unittest.main()
