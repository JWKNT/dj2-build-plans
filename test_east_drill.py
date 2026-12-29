from pathlib import Path
import gzip
import json
import unittest
import xml.etree.ElementTree as ET


class EastDrill(unittest.TestCase):
    def test_separate_overlay(self):
        root = Path(__file__).parent / "foundry-service-walk" / "lantern-viaduct"
        east = json.loads((root / "laser-east.json").read_text())
        north = json.loads((root / east["extends"]).read_text())
        for name in ("bounds", "anchor", "axes", "conduitItem", "control"):
            self.assertEqual(east[name], north[name])
        self.assertEqual(east["palette"]["E"]["properties"]["facing"], "east")
        self.assertEqual(east["palette"]["U"]["properties"], {"facing": "up_x", "powered": "false"})
        positions = {tuple(r[:3]): r[3] for r in east["blocks"]}
        self.assertEqual(len(positions), len(east["blocks"]))
        self.assertFalse(set(positions) & {tuple(r[:3]) for r in north["blocks"]})
        self.assertEqual(positions.pop((68, -4, -1)), "E")
        self.assertEqual(positions.pop((69, -4, -1)), "U")
        self.assertEqual(east["beamAir"], [67, -4, -1])
        self.assertNotIn(tuple(east["beamAir"]), positions)
        cable = [(67, -1, -1), (68, -1, -1), (68, -2, -1), (68, -3, -1)]
        self.assertEqual(positions, {k: "C" for k in cable})
        steps = [east["sharedTap"], *cable, (68, -4, -1)]
        for a, b in zip(steps, steps[1:]):
            self.assertEqual(sum(abs(x-y) for x, y in zip(a,b)), 1)
        with gzip.open(root / "laser-east.nbt", "rb") as f:
            data = f.read()
        for spec in east["palette"].values():
            self.assertIn(spec["block"].encode(), data)
        self.assertEqual(round(3600/east["observation"]["twoDrillSeconds"]), 48)
        self.assertEqual(ET.parse(root / "laser-chamber.svg").getroot().tag.split("}")[-1], "svg")

    def test_south_west_pair(self):
        root = Path(__file__).parent / "foundry-service-walk" / "lantern-viaduct"
        pair = json.loads((root / "laser-pair.json").read_text())
        original, east, feed = (json.loads((root / p).read_text()) for p in pair["extends"])
        for name in ("bounds", "anchor", "axes", "conduitItem", "control"):
            self.assertEqual(pair[name], original[name])
        placed = {tuple(r[:3]): r[3] for r in pair["blocks"]}
        self.assertEqual(len(placed), 10)
        self.assertFalse(set(placed) & {tuple(r[:3]) for d in (original, east) for r in d["blocks"]})
        self.assertEqual([r for r in pair["southExistingPowerInItemBundles"] if r in feed["itemConduits"]],
                         [[66, -1, 0], [66, -1, 1]])
        self.assertFalse(set(placed) & {tuple(p) for p in feed["itemConduits"]})
        for dx, dz, machine, switch, face in [(-1, 0, "W", "U", "west"), (0, 1, "S", "V", "south")]:
            self.assertEqual(placed.pop((66+dx*2, -4, -1+dz*2)), machine)
            self.assertEqual(placed.pop((66+dx*3, -4, -1+dz*3)), switch)
            self.assertEqual(pair["palette"][machine]["properties"]["facing"], face)
            self.assertEqual(pair["palette"][switch]["properties"]["powered"], "false")
            self.assertIn([66+dx, -4, -1+dz], pair["beamAir"])
            self.assertNotIn((66+dx, -4, -1+dz), placed)
            for dy in (-2, -3):
                self.assertEqual(placed.pop((66+dx*2, dy, -1+dz*2)), "C")
        self.assertEqual(placed, {(65, -1, -1): "C", (64, -1, -1): "C"})
        with gzip.open(root / "laser-pair.nbt", "rb") as f:
            data = f.read()
        for spec in pair["palette"].values():
            self.assertIn(spec["block"].encode(), data)
        trial = pair["trial"]
        self.assertEqual(trial["bankRange"], [14, 14])
        self.assertEqual(len(trial["cycleSeconds"]), 2)
        for ticks, wall in zip(trial["cycleTicks"], trial["cycleSeconds"]):
            self.assertAlmostEqual(ticks / 20, wall, delta=trial["longestSampleGapSeconds"])
        self.assertAlmostEqual(sum(trial["cycleSeconds"]), east["observation"]["twoDrillSeconds"],
                               delta=2*trial["longestSampleGapSeconds"])
