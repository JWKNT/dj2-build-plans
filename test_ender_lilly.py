import json
from pathlib import Path
import unittest
from test_tower_windows import structure

farm = Path(__file__).resolve().parent / 'hub-service-walk' / 'farming'


class LillyBed(unittest.TestCase):
    def test_plan(self):
        doc = json.loads((farm / 'ender-lilly.json').read_text())
        self.assertEqual(doc['origin'], json.loads((farm / 'west-garden.json').read_text())['origin'])
        self.assertEqual(doc['bounds'], [[-1, -4, 9], [1, -4, 13]])
        self.assertEqual(doc['counts'], dict(T=5, E=8, L=2))
        self.assertGreaterEqual(min(doc['plantLight'] + doc['westAisleLight']), 8)
        plan = {(x, y, z): k for x, y, z, k, _ in doc['blocks']}
        self.assertEqual(len(doc['blocks']), 15)
        self.assertEqual([''.join(plan[x, -4, z] for x in range(-1, 2))
                          for z in range(9, 14)], ['LTT', 'EEE', 'ETE', 'EEE', 'LTT'])
        nbt = structure(farm / 'ender-lilly.nbt')
        self.assertEqual(nbt['size'], [3, 1, 5])
        self.assertFalse(nbt['entities'])
        for block in nbt['blocks']:
            x, y, z = block['pos']
            item = doc['palette'][plan.pop((x - 1, y - 4, z + 9))]
            self.assertEqual(nbt['palette'][block['state']],
                             {'Name': item['id'], 'Properties': item['properties']})
        self.assertFalse(plan)

    def test_station(self):
        d = json.loads((farm / "lilly-station.json").read_text())
        self.assertEqual(d["facing"], "west")
        energy, harvest = d["energy"], d["harvest"]
        a, b = energy["run"], harvest["run"]
        self.assertEqual((len(a), len(b), len(d["shared"])), (11, 10, 9))
        self.assertEqual(len(set(map(tuple, a+b))), 12)
        self.assertEqual(a[:9], b[:9])
        self.assertEqual(a[:9], d["shared"])
        self.assertEqual((d["covers"], d["facades"]), ([], []))
        for path in (a+[energy["connector"]], b+[harvest["join"]]+harvest["via"]+[harvest["inlet"], harvest["slave"]]):
            self.assertEqual(path[0], [0, 1, 0])
            for p, q in zip(path, path[1:]):
                self.assertEqual(sum(abs(x-y) for x, y in zip(p, q)), 1)
        self.assertEqual(harvest["channel"], "white")
        self.assertEqual(harvest["signal"], "IGNORE")
        self.assertGreater(min(v[1] for v in energy["wireFromConnector"]), 0)
        self.assertEqual(energy["relay"], [-18, 2, 4])
        self.assertEqual(energy["coil"], "immersiveengineering:wirecoil@7")

    def test_storage(self):
        d = json.loads((farm / "lilly-station.json").read_text())
        counter = json.loads((farm / "farm-counter.json").read_text())
        for name, key in [("plant", "extrautils2:enderlilly@0"), ("pearl", "minecraft:ender_pearl@0")]:
            drawer, = [r for r in counter["drawers"] if r["lock"] == key]
            self.assertFalse(drawer["void"])
            self.assertEqual(drawer["at"], [v + offset for v, offset in zip(d["storage"][name], [46, -5, -1])])
            if name == "plant":
                self.assertEqual(drawer["facing"], "south")
                self.assertEqual(drawer["wood"], "spruce")

    def test_viewing_floor(self):
        doc = json.loads((farm / "lilly-walk.json").read_text())
        bed = json.loads((farm / "ender-lilly.json").read_text())
        self.assertEqual(doc["origin"], bed["origin"])
        self.assertEqual(doc["counts"], dict(B=14, S=14, G=20, L=1))
        self.assertGreaterEqual(min(doc["light"]), 8)
        tiles = {(x, y, z): code for x, y, z, code, phase in doc["blocks"]}
        self.assertEqual(len(tiles), 49)
        self.assertEqual(tiles[0, 0, 11], "L")
        self.assertIn([0, -4, 11, "T", "bed"], bed["blocks"])
        self.assertEqual([(x, z) for (x, y, z), k in sorted(tiles.items()) if k == "G"],
                         [(x, z) for x in range(-4, 1) for z in (9, 10, 12, 13)])
        nbt = structure(farm / "lilly-walk.nbt")
        self.assertEqual(nbt["size"], [7, 1, 7])
        self.assertFalse(nbt["entities"])
        for block in nbt["blocks"]:
            x, y, z = block["pos"]
            key = tiles.pop((x - 5, y, z + 8))
            tile = doc["palette"][key]
            self.assertEqual(nbt["palette"][block["state"]],
                             {"Name": tile["id"], "Properties": tile["properties"]})
        self.assertFalse(tiles)

    def test_farm_station_equipment(self):
        station = json.loads((farm / "lilly-station.json").read_text())
        kit = station["equipment"]
        self.assertEqual((kit["capacitorSlot"], kit["toolSlot"]), (15, 0))
        self.assertEqual(kit["capacitor"], "enderio:item_basic_capacitor@0")
        self.assertEqual((kit["radius"], kit["capacityFE"]), (3, 1000000))
        self.assertEqual(kit["tool"], "tconstruct:mattock@0")
        self.assertTrue(kit["unbreakable"])
        self.assertCountEqual(kit["materials"], ["paper", "flint"])

    def test_east_paving(self):
        d = json.loads((farm / "east-paving.json").read_text())
        window = json.loads((farm / "lilly-walk.json").read_text())
        self.assertEqual(d["origin"], window["origin"])
        self.assertEqual(d["bounds"], [[-7, 0, -2], [1, 0, 16]])
        self.assertGreaterEqual(min(d["light"]), 8)
        self.assertEqual(d["counts"], {"T": 55, "B": 22})
        plan = {(x, y, z): k for x, y, z, k, _ in d["blocks"]}
        self.assertEqual(len(plan), 77)
        self.assertNotIn((0, 0, 0), plan)
        self.assertFalse(plan.keys() & {tuple(b[:3]) for b in window["blocks"]})
        for (x, y, z), k in plan.items():
            self.assertEqual(y, 0)
            self.assertEqual(k, "B" if z in (3, 7, 11, 15) else "T")
            self.assertEqual(d["palette"][k]["meta"], 6 if k == "B" else 7)
        for x in (-7, -6):
            for z in range(6, 17):
                self.assertIn((x, 0, z), plan)
        for x in (-1, 0):
            for z in range(1, 8):
                self.assertIn((x, 0, z), plan)
        nbt = structure(farm / "east-paving.nbt")
        self.assertEqual(nbt["size"], [9, 1, 19])
        self.assertFalse(nbt["entities"])
        for block in nbt["blocks"]:
            x, y, z = block["pos"]
            key = plan.pop((x - 7, y, z - 2))
            tile = d["palette"][key]
            self.assertEqual(nbt["palette"][block["state"]],
                             {"Name": tile["id"], "Properties": tile["properties"]})
        self.assertFalse(plan)
