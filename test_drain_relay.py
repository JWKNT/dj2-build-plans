"""Verify the two dust turns and the direction of the isolated overflow repeater."""
import unittest
from test_service_hatch import SITE, read
from test_tower_windows import structure


class DrainTest(unittest.TestCase):
    def test_output(self):
        a = read("ninefold-equipment.json")
        xp = a["settings"]["xp"]
        cells = {(x, h, z): c for x, h, z, c, _ in a["blocks"]}
        x, h, z = xp["tank"]
        terminal = (x-1, h, z-1)
        self.assertEqual(xp["relay"]["at"], list(terminal))
        self.assertEqual(xp["drain_servo"], {"at": [x, h, z-1], "side": "south", "redstone": "high"})
        for (dx, dz), expected in {
            (0, 0): "openblocks:tank", (-1, 0): "minecraft:unpowered_comparator",
            (-1, 1): "minecraft:redstone_block", (-2, 0): "minecraft:redstone_wire",
            (-2, -1): "minecraft:redstone_wire", (-1, -1): "minecraft:unpowered_repeater",
            (0, -1): "thermaldynamics:duct_16", (1, -1): "extrautils2:trashcanfluid"
        }.items():
            self.assertEqual(a["palette"][cells[x+dx, h, z+dz]].split("@")[0], expected)
        self.assertEqual(a["properties"][cells[x-1, h, z]]["facing"], "east")
        self.assertEqual(a["properties"][cells[x-1, h, z]]["mode"], "compare")
        self.assertEqual(xp["relay"]["dry_test"]["power_at_duct"], [0, 15, 0])
        self.assertEqual(xp["relay"]["dry_test"]["reservoir_mb"], 0)
        relay = {"delay": "1", "facing": "west", "locked": "false"}
        self.assertEqual(a["properties"][cells[terminal]], relay)
        nbt = structure(SITE / "ninefold-equipment.nbt")
        wanted = [u - v for u, v in zip(terminal, a["bounds"][0])]
        states = [nbt["palette"][b["state"]] for b in nbt["blocks"] if b["pos"] == wanted]
        self.assertEqual(states, [{"Name": "minecraft:unpowered_repeater", "Properties": relay}])
        self.assertEqual(nbt["entities"], [])

    def test_live_overflow(self):
        relay = read("ninefold-equipment.json")["settings"]["xp"]["relay"]
        self.assertTrue(relay["full_tank_tested"])
        test = relay["production_test"]
        self.assertEqual(test["bottler_mb"], 160)
        self.assertEqual(len(test["cycles"]), 3)
        for before, full, after in test["cycles"]:
            self.assertEqual(full, [16000, 15])
            self.assertEqual([before[1], after[1]], [0, 0])
            self.assertLess(after[0], before[0])
            self.assertLess(before[0], full[0])
