import json
import unittest
from pathlib import Path

folder = Path(__file__).resolve().parent / "me-hub" / "southwest-workshop"


class WestFeed(unittest.TestCase):
    def test_dedicated_run(self):
        d = json.loads((folder / "west-feed.json").read_text())
        self.assertEqual(d["controller"], [-2, 3, 2])
        self.assertEqual(d["face"], "west")
        self.assertEqual(d["cable"], "appliedenergistics2:part@16")
        self.assertEqual(d["path"], [[-3, y, 2] for y in range(3, -2, -1)]
                         + [[x, -1, 1] for x in range(-3, -14, -1)]
                         + [[-13, -1, z] for z in range(2, 8)])
        self.assertEqual(d["interface"]["at"], [-13, 0, 7])
        self.assertEqual(d["interface"]["item"], "appliedenergistics2:interface@0")
        self.assertEqual(d["covers"] + d["facades"], [])
        chain = [d["controller"]] + d["path"] + [d["interface"]["at"]]
        for i, a in enumerate(chain):
            for j, b in enumerate(chain[:i]):
                distance = sum(abs(x-y) for x, y in zip(a, b))
                self.assertGreaterEqual(distance, 1)
                self.assertEqual(distance == 1, i-j == 1)

    def test_interface_and_chest(self):
        d = json.loads((folder / "west-feed.json").read_text())
        chest = json.loads((folder / "rear-feed.json").read_text())["containers"][0]
        self.assertEqual(d["chest"], chest["position"])
        x, y, z = d["interface"]["at"]
        self.assertEqual([x, y+1, z], d["chest"])
        self.assertEqual(d["replaced"], [[-3, 0, 2], [x, y, z]])
        trial = d["test"]
        self.assertEqual(d["recovered"][trial["input"]], len(d["replaced"]))
        self.assertEqual(trial["storedAfter"]-trial["storedBefore"], trial["count"])
        self.assertEqual(trial["count"], 1)
