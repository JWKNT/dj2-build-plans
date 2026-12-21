import json
import math
from pathlib import Path
from unittest import TestCase


class NorthExcavator(TestCase):
    def setUp(self):
        base = Path(__file__).parent / "hub-service-walk/excavator"
        self.iron = json.loads((base / "parts.json").read_text())
        self.coal = json.loads((base / "north.json").read_text())

    def test_turn(self):
        self.assertEqual(self.iron["palette"], self.coal["palette"])
        rotated = {(z, y, -x): k for x, y, z, k in self.iron["blocks"]}
        self.assertEqual(len(rotated), 68)
        self.assertEqual(len(self.coal["blocks"]), 68)
        self.assertEqual(rotated, {(x, y, z): k for x, y, z, k in self.coal["blocks"]})
        self.assertEqual(rotated[tuple(self.coal["hammerBlock"])], "H")
        self.assertEqual(rotated[1, 0, -4], "R")
        for k, (x, y, z) in self.iron["ports"].items():
            self.assertEqual(self.coal["ports"][k], [z, y, -x])
            self.assertNotIn((z, y, -x), rotated)

    def test_power(self):
        relay, tap = self.coal["supplyFromEastUpSouth"]
        self.assertLess(math.dist(relay, tap), 16)
        self.assertEqual(tap, self.coal["ports"]["power"])
        self.assertEqual(self.coal["maxRF"], self.coal["testSeconds"] * 20 * 1024)
        self.assertAlmostEqual(sum(self.coal["mix"].values()), 1.0)

    def test_drawer_flow(self):
        drawer = self.coal["drawer"]
        self.assertEqual(drawer["at"], self.coal["ports"]["output"])
        self.assertEqual(drawer["facing"], "north")
        self.assertFalse(drawer["void"])
        self.assertEqual(set(drawer["locks"]), {"LOCK_POPULATED", "LOCK_EMPTY"})
        self.assertEqual(drawer["slots"], ["minecraft:coal_ore@0", "minecraft:emerald_ore@0", "minecraft:diamond_ore@0", None])
        self.assertEqual(drawer["afterTest"][-1], 0)
        for index, ore in enumerate(["coalOre", "emeraldOre", "diamondOre"]):
            self.assertEqual(drawer["afterTest"][index] - drawer["start"][index], self.coal["withDrawer"][ore])
            self.assertLess(drawer["afterTest"][index], drawer["capacityEach"])

    def test_console(self):
        c = self.coal["console"]
        self.assertEqual(c["ticks"], 20 * c["seconds"])
        self.assertEqual(c["maxRF"], 1024 * c["ticks"])
        pad = {(x, y, z): k for x, y, z, k in c["blocks"]}
        self.assertEqual(len(pad), 17)
        self.assertEqual(set(pad.values()), set(c["palette"]))
        self.assertTrue(pad.keys().isdisjoint((x, y, z) for x, y, z, _ in self.coal["blocks"]))
        self.assertTrue(pad.keys().isdisjoint(map(tuple, self.coal["ports"].values())))
        for (x, y, z), k in pad.items():
            if k in c["topMounted"]:
                self.assertEqual(pad[x, y - 1, z], "A")
        self.assertEqual([pad[3, -1, z] for z in (-5, -4, -3)], list("TSP"))
        self.assertEqual(pad[2, 0, -4], "I")

    def test_crop_return(self):
        p = Path(__file__).parent / "hub-service-walk/farming/east-return.json"
        r = json.loads(p.read_text())
        route = [r["source"], *r["path"], r["target"]]
        self.assertEqual(len(set(map(tuple, route))), 29)
        for left, right in zip(route, route[1:]):
            self.assertEqual(math.dist(left, right), 1)
        self.assertEqual(r["servo"]["on"], route[1])
        self.assertEqual(r["servo"]["face"], "up")
        self.assertNotIn(r["leaveRedstone"], route)
        self.assertEqual(r["removeTrack"], [[x, y+1, z] for x,y,z in r["path"] if y == -3])


class RelayLadder(TestCase):
    def test_exit_and_clearance(self):
        source = Path(__file__).parent / "hub-service-walk/excavator/relay-ladder.json"
        plan = json.loads(source.read_text())
        blocks = {tuple(q): k for k, pieces in plan['parts'].items() for q in pieces}
        self.assertEqual(len(blocks), 34)
        self.assertTrue(all(blocks[0, y, -1] == 'minecraft:ladder@2' for y in range(24)))
        x, y, z = plan['exit']
        self.assertEqual(blocks[x, y-1, z], 'minecraft:glowstone@0')
        for h in (y, y + 1):
            self.assertNotIn((x, h, z), blocks)
            for a, b in ((x + 1, z), (x, z - 1)):
                self.assertEqual(blocks[a, h, b], 'chisel:tyrian@0')
        self.assertNotIn(tuple(plan['signalConnectorReservation']), blocks)
        for q in plan['preserve']['mediumVoltageRelays']:
            self.assertNotIn(tuple(q), blocks)

    def test_cutoff_bench(self):
        source = Path(__file__).parent / "hub-service-walk/excavator/cutoff-bench.json"
        plan = json.loads(source.read_text())
        blocks = {tuple(row[1:]): row[0] for row in plan["bench"]}
        self.assertEqual(len(blocks), 6)
        self.assertEqual(blocks[0, 0, 0], "redstone torch")
        self.assertEqual(blocks[0, 0, -1], "solid support")
        self.assertIn("north", blocks[0, 0, -2])
        self.assertEqual(blocks[0, 1, 0], "Tyrian 0")
        self.assertIn("east", blocks[1, 1, 0])
        self.assertEqual(blocks[0, 1, 1], "measurement point")
        self.assertEqual({(s, m) for s, m, *_ in plan["readings"]},
                         {(0, 0), (0, 1), (1, 0), (1, 1)})
        for signal, manual, power, count in plan["readings"]:
            self.assertGreater(count, 0)
            self.assertEqual(power, 0 if signal and not manual else 15)
        self.assertEqual(sum(row[3] for row in plan["readings"]), 8)

    def test_mining_access(self):
        source = Path(__file__).parent / "hub-service-walk/excavator/mining-access.json"
        plan = json.loads(source.read_text())
        r = plan["edge"]
        route = plan["walkFromBottomTread"]
        self.assertEqual(route[-1], [0, 1, -r])
        for (x, y, z), (a, b, c) in zip(route, route[1:]):
            self.assertNotEqual(x == a, z == c)
            self.assertLessEqual(abs(y - b), 1)
            if y != b:
                self.assertEqual(abs(x - a) + abs(z - c), 1)
        lights = set(map(tuple, plan["lights"]["edge"]))
        self.assertEqual(len(lights), 9)
        for x, y, z in lights:
            self.assertEqual(y, 1)
            self.assertTrue(x == -r or z == r)
            self.assertEqual(max(abs(x), abs(z)), r)
        self.assertEqual(len(plan["lights"]["west"]), 2)
        self.assertEqual(len(plan["support"]), 6)
        self.assertEqual(sum(k == plan["lights"]["material"] for *_, k in plan["support"]), 1)
