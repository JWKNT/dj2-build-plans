import importlib.util
import json
from pathlib import Path
import unittest


class MeMenu(unittest.TestCase):
    def setUp(self):
        self.root = Path(__file__).parent / "aster-drive-bank"
        spec = importlib.util.spec_from_file_location("me_menu", self.root / "menu.py")
        self.menu = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.menu)

    def test_menu_matches_recipe_ledger(self):
        recipes = json.loads((self.root / "recursive-orders.json").read_text())["recipes"]
        listed = [row[1] for group in self.menu.rows().values() for row in group]
        self.assertEqual(sorted(listed), sorted(recipes))
        self.assertEqual((self.root / "menu.md").read_text(), self.menu.render())

    def test_raw_stock_has_no_pattern(self):
        recipes = json.loads((self.root / "recursive-orders.json").read_text())["recipes"]
        self.assertFalse({key for _, key, _ in self.menu.raw()} & set(recipes))

    def test_solar_order_follows_tiers(self):
        names = [row[0] for row in self.menu.rows()["Solar panels"]]
        self.assertEqual(names[:3], ["Solar Panel I", "Solar Panel II", "Solar Panel III"])
        self.assertEqual(names[12], "Solar Panel of Infinity")
        self.assertEqual(names[-1], "Photovoltaic Cell XI")


if __name__ == "__main__":
    unittest.main()
