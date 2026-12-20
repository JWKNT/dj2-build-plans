import json
import unittest
from pathlib import Path

GALLERY = Path(__file__).resolve().parent / "east-machine-gallery"


class SmeltingFactory(unittest.TestCase):
    def setUp(self):
        self.equipment = json.loads((GALLERY / "equipment.json").read_text())
        self.station = self.equipment["stations"][2]

    def test_ports(self):
        station = self.station
        self.assertEqual(station["name"], "Basic Smelting Factory")
        self.assertEqual(station["parallel_slots"], 3)
        self.assertEqual(station["machine"], [74, 1, -6])
        self.assertEqual(station["ducts"][-1], [74, 1, -7])
        self.assertEqual(station["item_faces"][station["item_input"]], "Input")
        self.assertEqual(station["item_faces"]["east"], "Output")
        self.assertTrue(station["auto_eject"])
        self.assertEqual(station["power_input"], "down")
        self.assertEqual(self.equipment["power"]["idle"][2],
                         {"east": 74, "energy": 300000, "capacity": 300000})

    def test_transfer(self):
        trial = self.station["trial"]
        self.assertEqual(trial["input"], "minecraft:sand@0")
        self.assertEqual(trial["output"], "minecraft:glass@0")
        self.assertEqual(sum(trial["batches"]), trial["input_count"])
        self.assertEqual(trial["input_count"], trial["output_count"])
        self.assertTrue(trial["output_recovered"])
        self.assertEqual(self.station["previous_trial"]["name"], "Energized Smelter")
        self.assertIn("12 glass recovered", (GALLERY / "README.md").read_text())
