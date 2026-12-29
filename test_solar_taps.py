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
        self.assertEqual(plan["status"], "proposal")
        live = roof["current"]
        self.assertEqual(plan["preserved"], live["panels"] + live["taps"])
        blocks = {(x, y, z): kind for x, y, z, kind, _ in plan["blocks"]}
        self.assertEqual(len(blocks), 8)
        for x in (0, 1):
            for z in (-3, -2):
                self.assertEqual(blocks[x, 12, z], "C")
                self.assertEqual(blocks[x, 13, z], "P")
        self.assertEqual(plan["tapsFEperTick"], 4 * live["connectionLimitFEperTick"])
        self.assertEqual(plan["combinedCapacityFE"], 2 * live["combinedStorageFE"])
        self.assertEqual(plan["peakFEperTick"], 2 * live["combinedPeakFEperTick"])
        self.assertGreaterEqual(live["secondCycle"]["ticks"], 24000)
        packed = gzip.decompress((root / "four-taps.nbt").read_bytes())
        for details in plan["palette"].values():
            self.assertIn(details["block"].encode(), packed)
