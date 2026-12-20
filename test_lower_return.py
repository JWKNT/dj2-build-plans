import unittest
from test_service_hatch import SITE, read
from test_tower_windows import structure


class LowerReturn(unittest.TestCase):
    def test_return(self):
        plan = read("lower-return.json")
        stair = read("spiral.json")
        cells = {tuple(r[:3]): r[3] for r in plan["blocks"]}
        self.assertEqual(len(cells), 10)
        self.assertEqual(stair["blocks"][166], [82, -122, 10, "R", "preserve"])
        self.assertEqual(stair["palette"]["R"], "undergroundbiomes:igneous_stone_divinerpg_realmite_ore@1")
        self.assertNotIn(stair["palette"]["R"], stair["inventory"])
        self.assertEqual(cells[81, -122, 10], "E")
        self.assertFalse(cells.keys() & set(map(tuple, stair["keep_clear"])))
        self.assertFalse(cells.keys() & {tuple(r[:3]) for r in read("pilot.json")["blocks"]})
        self.assertFalse(cells.keys() & {tuple(r[:3]) for r in plan["preserve"]})
        self.assertEqual(plan["foot_light"][:3], [r[:3] + [n] for r, n in zip(stair["blocks"][166:], (14, 13, 12))])
        self.assertTrue(all(n >= 8 for *_, n in plan["foot_light"]))
        for x, h, z, *_ in stair["blocks"][166:]:
            for j in (1, 2, 3):
                self.assertIn([x, h+j, z], plan["keep_clear"])
        nbt = structure(SITE / "lower-return.nbt")
        self.assertEqual(nbt["entities"], [])
        for b in nbt["blocks"]:
            pos = tuple(a + v for a, v in zip(b["pos"], plan["bounds"][0]))
            c = cells.pop(pos)
            self.assertEqual(nbt["palette"][b["state"]],
                             {"Name": plan["palette"][c].split("@")[0], "Properties": plan["properties"][c]})
        self.assertFalse(cells)
