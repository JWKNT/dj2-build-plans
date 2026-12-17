"""Check the shared beach turn from both schematic origins."""
import json
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).parent
HARBOUR = ROOT / "harbour-of-doors"
PIER = ROOT / "lantern-pier"


def read(path):
    return json.loads(path.read_text())


def grid(path):
    return {(x, y, z): code for x, y, z, code, _ in read(path / "plan.json")["blocks"]}


class BeachTurn(unittest.TestCase):
    def test_shared_deck(self):
        shell = grid(HARBOUR)
        pier = {(x - 23, y, z - 4): c for (x, y, z), c in grid(PIER).items()}
        self.assertEqual(len(pier.keys() & shell.keys()), 137)
        for q, c in pier.items():
            if q[2] >= -13:
                self.assertEqual(shell[q], c)
        for w in (51, 55):
            for z in (-2, -6):
                for blocks in (shell, pier):
                    self.assertEqual(blocks[-w, 1, z], "B")
                    self.assertEqual(blocks[-w, 2, z], "L")

    def test_three_lanes(self):
        shell = grid(HARBOUR)
        tiles = {(x, z) for x in range(-63, -5) for z in (-5, -4, -3, 3, 4, 5)}
        tiles.update((x, z) for x in range(-54, -51) for z in range(-13, -2))
        for x, z in tiles:
            self.assertIn((x, 0, z), shell)
            for y in (1, 2):
                self.assertNotIn((x, y, z), shell)

    def test_repair_lists(self):
        shell = grid(HARBOUR)
        jobs = read(HARBOUR / "orders.json")
        self.assertEqual(jobs["revision"], read(HARBOUR / "plan.json")["revision"])
        seen = set()
        for job in jobs["orders"].values():
            self.assertEqual(job["materials"], Counter(row[3] for row in job["blocks"]))
            for x, y, z, c in job["blocks"]:
                q = x, y, z
                self.assertNotIn(q, seen)
                self.assertEqual(shell[q], c)
                seen.add(q)
        for path in (PIER, HARBOUR):
            progress = read(path / "progress.json")
            self.assertEqual(progress["revision"], read(path / "plan.json")["revision"])
            self.assertCountEqual(map(tuple, progress["checked"]), grid(path).keys())
