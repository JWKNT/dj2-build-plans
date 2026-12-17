import json
from pathlib import Path
import unittest


ROOT = Path(__file__).parent / "harbour-of-doors"


def read(name):
    return json.loads((ROOT / name).read_text())


class HarbourSigns(unittest.TestCase):
    def setUp(self):
        self.plan = read("plan.json")
        self.signs = read("signs.json")
        self.bays = read("bays.json")["bays"]
        self.shell = {(x, y, z): c for x, y, z, c, *_ in self.plan["blocks"]}

    def test_signs_fit_the_current_shell(self):
        signs = self.signs
        self.assertEqual(self.plan["revision"], signs["harbourRevision"])
        for key in ("axes", "anchor"):
            self.assertEqual(self.plan[key], signs[key])
        rows = signs["bays"] + signs["stair"]
        self.assertEqual(len(signs["stair"]), 2)
        self.assertEqual(len(rows), len({tuple(r["sign"]) for r in rows}))
        self.assertEqual(signs["materials"]["minecraft:sign"], len(rows))
        for row in rows:
            x, y, z = row["backing"]
            dz = {"north": -1, "south": 1}[row["facing"]]
            self.assertEqual(row["sign"], [x, y, z + dz])
            self.assertNotIn(tuple(row["sign"]), self.shell)
            self.assertEqual(len(row["text"]), 4)
            for line in row["text"]:
                self.assertRegex(line, r"^[A-Za-z0-9 &/-]{0,15}$")
            for bay in self.bays:
                lo, hi = bay["keep_free"]
                for key in ("sign", "backing"):
                    self.assertFalse(all(a <= n <= b for a, n, b in zip(lo, row[key], hi)))

    def test_bay_mounts_and_approaches(self):
        rows = self.signs["bays"]
        self.assertCountEqual([r["bay"] for r in rows], [b["bay"] for b in self.bays])
        self.assertEqual([r["bay"] for r in rows if r["addGranite"]], ["N8"])
        self.assertEqual(self.signs["materials"]["K"], 1)
        for r in rows:
            x, y, z = r["backing"]
            if r["addGranite"]:
                self.assertNotIn((x, y, z), self.shell)
                self.assertEqual(self.shell[x, y - 1, z], "B")
            else:
                self.assertEqual(self.shell[x, y, z], "K")
            u, v, w = r["stand"]
            self.assertIn((u, v - 1, w), self.shell)
            self.assertNotIn((u, v, w), self.shell)
            self.assertNotIn((u, v + 1, w), self.shell)
            self.assertIn(r["bay"], " ".join(r["text"]))
            self.assertEqual(r["facing"], "south" if w < 0 else "north")

    def test_active_gate_and_directory(self):
        names = {r["bay"]: r["name"] for r in self.bays}
        self.assertEqual((names["N1"], names["S1"]), ("Aether", "Iceika"))
        for stair in self.signs["stair"]:
            for line in stair["text"][1:]:
                key, name = line.split(" ", 1)
                self.assertIn(name, names[key])
        for r in self.signs["bays"]:
            if r["bay"] in ("N1", "S1"):
                self.assertIn(names[r["bay"]].upper(), r["text"])
