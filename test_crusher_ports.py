import json
from pathlib import Path
import unittest

class CrusherPorts(unittest.TestCase):
    def test_ore_only(self):
        base = Path(__file__).parent / "crusher-walk"
        design = json.loads((base/"coal-ports.json").read_text())
        self.assertEqual(design["export"]["filter"],"minecraft:coal_ore@0")
        self.assertEqual(design["import"]["filter"],"minecraft:coal@0")
        self.assertEqual(design["import"]["at"],[1,0,0])
        self.assertEqual(design["export"]["at"],[1,2,0])
        for k in ["export","import"]:
            self.assertEqual(design[k]["face"],"west")
        cable = design["glass"]
        self.assertEqual(len(cable),9)
        self.assertEqual(cable[-1],design["export"]["at"])
        self.assertEqual(cable[-3],design["import"]["at"])
        self.assertEqual(cable[-4],design["replaced"]["at"])
        for y in range(3):
            for z in [0,1,2]:
                self.assertNotIn([0,y,z],cable)
        steps = [design["millBus"],*cable]
        for a,b in zip(steps,steps[1:]):
            self.assertEqual(sum(abs(x-y) for x,y in zip(a,b)),1)
        for p in design["removed_cladding"]:
            self.assertIn(p["at"],cable)
        self.assertEqual(len({(tuple(t["at"]),t["face"]) for t in design["removed_cladding"]}),len(design["removed_cladding"]))
