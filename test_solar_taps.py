from pathlib import Path
import gzip
import json
import unittest


class SolarTaps(unittest.TestCase):
    def test_square(self):
        root = Path(__file__).parent / "aster-drive-bank"
        plan = json.loads((root / "four-taps.json").read_text())
        roof = json.loads((root / "solar-roof.json").read_text())
        self.assertEqual(plan["origin"], roof["origin"])
        self.assertEqual(plan["axes"], roof["axes"])
        self.assertEqual(plan["status"], "four taps installed, four panels running")
        ports = {tuple(row["at"]): row for row in plan["verifiedConnections"]}
        self.assertEqual(len(ports), 4)
        for (x, y, z), row in ports.items():
            self.assertTrue(row["panelAbove"])
            self.assertIn("east" if x == 0 else "west", row["links"])
            self.assertIn("north" if z == -2 else "south", row["links"])
        self.assertIn("down", ports[1, 12, -3]["links"])
        self.assertIn("east", ports[1, 12, -2]["links"])
        live = roof["current"]
        survey = live["engineSurvey"]
        self.assertGreaterEqual(survey["ticks"], 24000)
        self.assertGreater(survey["nightSamples"], 0)
        self.assertGreater(survey["readings"], survey["nightSamples"])
        self.assertEqual(survey["activeSamples"], [0, 0])
        self.assertEqual(survey["redstoneDisabledSamples"], [survey["readings"]]*2)
        self.assertEqual((survey["low"], survey["high"]), (14, 14))
        pair = roof["pair"]
        self.assertEqual(plan["preserved"], pair["panels"] + pair["taps"])
        self.assertEqual(set(map(tuple, live["taps"])), set(ports))
        self.assertEqual(live["panels"], [[x, y+1, z] for x, y, z in live["taps"]])
        self.assertEqual(live["skyVisible"], [True]*4)
        self.assertEqual(live["tapsFEperTick"], plan["tapsFEperTick"])
        self.assertEqual(live["combinedStorageFE"], 2 * pair["combinedStorageFE"])
        self.assertEqual(live["combinedPeakFEperTick"], 2 * pair["combinedPeakFEperTick"])
        blocks = {(x, y, z): kind for x, y, z, kind, _ in plan["blocks"]}
        self.assertEqual(len(blocks), 8)
        for x in (0, 1):
            for z in (-3, -2):
                self.assertEqual(blocks[x, 12, z], "C")
                self.assertEqual(blocks[x, 13, z], "P")
        self.assertEqual(plan["tapsFEperTick"], 4 * live["connectionLimitFEperTick"])
        self.assertEqual(plan["combinedCapacityFE"], live["combinedStorageFE"])
        self.assertEqual(plan["peakFEperTick"], live["combinedPeakFEperTick"])
        self.assertGreaterEqual(pair["secondCycle"]["ticks"], 24000)
        packed = gzip.decompress((root / "four-taps.nbt").read_bytes())
        for details in plan["palette"].values():
            self.assertIn(details["block"].encode(), packed)
