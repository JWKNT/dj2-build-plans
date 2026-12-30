from pathlib import Path
import json
import math
import unittest


class DustMeter(unittest.TestCase):
    def setUp(self):
        p = Path(__file__).parent / "hub-service-walk/thermal/meter.json"
        self.d = json.loads(p.read_text())

    def test_coal_priority(self):
        oven = Path(__file__).parent / "oven-gallery/treated-wood.json"
        cells = json.loads(oven.read_text())["cells"]
        item = "minecraft:coal@0"
        keep, = [port["extractFilter"]["limit"] for cell in cells
                 for port in cell.get("ports", [])
                 if port.get("extractFilter", {}).get("item") == item]
        threshold, = [row[-1] for row in self.d["emitters"] if row[4] == item]
        self.assertGreaterEqual(threshold - 1, 3 * 9)
        self.assertGreaterEqual((keep - (threshold - 1)) // 3, 12)

    def test_branch(self):
        d = self.d
        seen = {tuple(d["tap"])}
        for q in map(tuple, d["cable"]):
            self.assertNotIn(q, seen)
            self.assertTrue(any(math.dist(q, p) == 1 for p in seen))
            seen.add(q)
        self.assertEqual(len(seen), 21)
        self.assertIn(tuple(d["export"]["at"]), seen)
        self.assertTrue(seen.isdisjoint((x,y,z) for x,y,z,k in d["panel"]))
        for x,y,z,k in d["remove"]:
            self.assertIn((x,y,z), seen)

    def test_signals(self):
        d = self.d
        p = {(x,y,z): k for x,y,z,k in d["panel"]}
        self.assertEqual([p[x,-8,8] for x in range(9,12)], ["relay","timer","nand"])
        for x,y,z,face,*_ in d["emitters"]:
            self.assertIn([x,y,z], d["cable"])
            dx,dz = {"west":(-1,0),"north":(0,-1),"south":(0,1)}[face]
            self.assertEqual(p[x+dx,y,z+dz], "nand")
        x,y,z = d["export"]["at"]
        self.assertEqual(p[x,y-1,z], "relay")

    def test_order(self):
        bus = self.d["export"]
        self.assertEqual(set(bus["cards"]), {"Capacity","Redstone"})
        self.assertEqual((bus["mode"],bus["order"]), ("SIGNAL_PULSE","ROUNDROBIN"))
        fuel,bit,_ = [row[4] for row in self.d["emitters"]]
        sequence = [v for v in bus["slots"] if v]
        self.assertEqual(len(bus["slots"]), 5)
        self.assertEqual(sequence*2, [fuel,fuel,fuel,bit]*2)
        self.assertEqual(8*self.d["intervalTicks"], 28*20)

    def test_live_controls(self):
        d = self.d
        self.assertEqual(len(d["panel"]), 4)
        p = {role: (x,y,z) for x,y,z,role in d["panel"]}
        x,y,z = p["timer"]
        self.assertEqual(p["lever"], (x,y,z+1))
        self.assertEqual(p["relay"], (x-1,y,z))
        self.assertEqual(p["nand"], (x+1,y,z))
        self.assertEqual(d["face"], "west")
        for part in ("lever", "timer", "nand"):
            self.assertEqual(d["mount"][part], "ceiling")
        self.assertEqual(d["mount"]["gateRotation"], 1)
        self.assertEqual(d["mount"]["gateSide"], 1)
        self.assertEqual(d["mount"]["gateShape"], 0)
        self.assertEqual([row[-2:] for row in d["emitters"]],
                         [["at least",28],["at least",9],["below",512]])
        self.assertEqual(d["export"]["speedCards"], 0)
        self.assertEqual(d["export"]["face"], "up")
        bx,by,bz = d["export"]["at"]
        self.assertEqual(d["export"]["chest"], [bx,by+1,bz])
        for pulses, coal, bitumen in d["verification"]["isolatedTests"]:
            self.assertEqual(coal+bitumen, pulses)
            self.assertEqual(bitumen, pulses//4)
