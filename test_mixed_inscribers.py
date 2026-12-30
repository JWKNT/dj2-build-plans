import json
import unittest
from pathlib import Path

folder = Path(__file__).resolve().parent / "me-hub" / "southwest-workshop"


class InscriberFeed(unittest.TestCase):
    def setUp(self):
        self.d = json.loads((folder / "rear-feed.json").read_text())

    def test_connections(self):
        west, east = self.d["containers"]
        self.assertEqual(west["extract"], "red")
        self.assertNotIn("selector", west)
        self.assertEqual(east["insert"], "blue")
        self.assertEqual([west["position"], east["position"]], [[-13,1,7], [-8,1,7]])
        self.assertEqual(self.d["wiring"], {"covers": [], "facades": []})
        self.assertEqual([row["position"] for row in self.d["line"]],
                         [[x,1,7] for x in range(-12,-8)])
        for row in self.d["line"]:
            self.assertEqual(row["id"], "enderio:item_item_conduit")
            face = row["north"]
            self.assertEqual((face["insert"], face["extract"]), ("red","blue"))
            self.assertEqual(face["redstone"], "always active")
            self.assertEqual(face["filter"], {
                "slot": "insert", "item": "enderio:item_basic_item_filter@0",
                "allow": [face["material"]], "matchMetadata": True, "oreDictionary": False,
            })

    def test_trial(self):
        ae = "appliedenergistics2:material@"
        trial = self.d["mixed_trial"]
        self.assertEqual([r["input"] for r in trial],
                         [ae+"5", "minecraft:gold_ingot@0", ae+"10", "minecraft:diamond@0"])
        self.assertEqual([r["input"] for r in trial],
                         [r["north"]["material"] for r in self.d["line"]])
        self.assertEqual([r["plate"] for r in trial], [ae+i for i in ("19","15","13","14")])
        self.assertEqual([r["output"] for r in trial], [ae+i for i in ("20","18","16","17")])
        for key in ("quantity", "received"):
            self.assertEqual([r[key] for r in trial], [3,1,1,1])

    def test_second_batch(self):
        rows = self.d["second_trial"]
        for key in ("quantity", "received"):
            self.assertEqual([r[key] for r in rows], [8,1,1,6])
        for key in ("input", "output"):
            self.assertEqual([r[key] for r in rows], [r[key] for r in self.d["mixed_trial"]])

    def test_instructions_match_installed_feed(self):
        plan = json.loads((folder / "plan.json").read_text())
        note = plan["notes"][-1]
        self.assertIn(note, (folder / "README.md").read_text())
        self.assertIn("west chest",note)
        self.assertIn("east chest",note)
        self.assertNotIn("selector",note)
        machines = json.loads((folder / "machines.json").read_text())["machines"]
        self.assertIn("rear-feed.json", machines["status"])
        self.assertEqual(machines["cells"], [[x,1,6] for x in range(-12,-7)])
        self.assertEqual(machines["roles_west_to_east"],
                         ["silicon","logic","calculation","engineering","assembly"])
        import xml.etree.ElementTree as ET
        drawing = ET.parse(folder / "rear-feed.svg")
        words = list(drawing.getroot().itertext())
        for term in ("6 inputs","6 prints","Redstone","West chest","East chest"):
            self.assertIn(term,words)
        self.assertIn("rear-feed.svg", (folder / "rear-feed.md").read_text())

    def test_rear_labels_and_cards(self):
        setup = self.d["acceleration"]
        self.assertEqual(setup["card"], "appliedenergistics2:material@30")
        self.assertEqual(setup["slots"], [0,1])
        self.assertEqual(setup["count_per_machine"], len(setup["slots"]))
        machines = json.loads((folder / "machines.json").read_text())["machines"]
        self.assertEqual(setup["machines"], [machines["cells"][i] for i in (0,4)])
        self.assertEqual(setup["processors"], ["Logic","Calculation","Engineering"])
        guide = (folder / "rear-feed.md").read_text()
        for seconds in setup["mixed_trial_seconds"]:
            self.assertGreater(seconds,0)
            self.assertIn(f"{seconds:.2f}", guide)
        labels = self.d["south_labels"]
        self.assertEqual(labels["face"], "south")
        beam = json.loads((folder / "plan.json").read_text())["blocks"]
        self.assertEqual([row["at"] for row in labels["signs"]],[[x,4,7] for x in (-13,-10,-7)])
        for row in labels["signs"]:
            x,y,z = row["at"]
            self.assertIn([x,y,z-1,"E","beam"],beam)
            self.assertEqual(len(row["lines"]),4)
            self.assertTrue(all(0<len(line)<=15 for line in row["lines"]))

    def test_underfloor_geometry(self):
        spec = self.d["assembly"]
        machine = spec["machine"]["at"]
        power, switch = spec["power"], spec["switch"]
        line = spec["line"]["positions"]
        east = self.d["containers"][1]["position"]
        self.assertEqual(machine, [-8,-2,7])
        self.assertEqual(line, [[-8,0,7],[-8,-1,7],[-7,-1,7],[-7,-2,7],[-7,-3,7],[-8,-3,7]])
        self.assertEqual(switch["rest"], "off")
        self.assertEqual(switch["at"], [-7,1,7])
        self.assertEqual(switch["support"], [-7,0,7])
        self.assertEqual(spec["machine"]["facing"], "west")
        self.assertEqual(power["at"], [-8,-2,6])
        for path in ([east]+line, [switch["at"],switch["support"],line[0]],
                     [power["tap"],power["at"],machine]):
            for a,b in zip(path,path[1:]):
                self.assertEqual(sum(abs(v-w) for v,w in zip(a,b)), 1)
        cells = line + [machine, power["at"], switch["at"], switch["support"]]
        self.assertEqual(len(set(map(tuple,cells))),len(cells))
        for x,y,z in cells:
            self.assertGreaterEqual(y,-3)
            self.assertLess(z,8)
            self.assertNotIn([x,y,z], [row["position"] for row in self.d["line"]])
            self.assertNotIn([x,y,z], [row["position"] for row in self.d["containers"]])

    def test_assembly_routing(self):
        assembly = self.d["assembly"]
        chest, top, side, bottom = assembly["line"]["ports"]
        self.assertEqual((chest["insert"],chest["extract"],chest["redstone"]),
                         ("blue","green","requires signal"))
        self.assertEqual((side["extract"],side["redstone"]), ("blue","always active"))
        self.assertEqual([p["position"] for p in (chest, top, side, bottom)],
                         [assembly["line"]["positions"][i] for i in (0,1,3,5)])
        self.assertEqual([p["face"] for p in (chest, top, side, bottom)],
                         ["up","down","west","up"])
        outputs = [row["output"] for row in self.d["mixed_trial"]]
        for port, allowed in [(top, outputs[1:]+["contenttweaker:printed_methodolgy_circuit@0","contenttweaker:printed_operation_circuit@0"]),(side,["minecraft:redstone@0"]),(bottom,outputs[:1])]:
            self.assertEqual(port["insert"],"green")
            self.assertEqual(port["filter"]["slot"],"insert")
            self.assertCountEqual(port["filter"]["allow"],allowed)
            self.assertTrue(port["filter"]["matchMetadata"])
            self.assertFalse(port["filter"]["oreDictionary"])
        trial = assembly["trial"]
        self.assertEqual(trial["prints"], [3,1,1,1])
        self.assertEqual(trial["redstone"], sum(trial["quantities"]))
        self.assertEqual(trial["quantities"],[1,1,1])
        self.assertEqual(trial["outputs"],["appliedenergistics2:material@"+str(i) for i in (22,23,24)])
        label = self.d["south_labels"]["signs"][-1]["lines"]
        self.assertIn("OFF",label[1])
        self.assertIn("ON",label[2])

    def test_lower_acceleration(self):
        kit = self.d["assembly"]["acceleration"]
        self.assertEqual(kit["card"],self.d["acceleration"]["card"])
        self.assertEqual(kit["slots"],[0,1])
        before, after = kit["assembly_seconds"]
        self.assertGreater(before,after)
        self.assertGreater(after,0)
        notes = (folder / "rear-feed.md").read_text().split("### Automatic assembly speed")[-1]
        for seconds in (before, after):
            self.assertIn(f"{seconds:.2f} seconds", notes)
