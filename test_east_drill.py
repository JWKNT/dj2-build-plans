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
