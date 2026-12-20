"""Check both the built layer and the unmined corner of the cavern."""
from collections import Counter
import unittest
from test_service_hatch import SITE, read
from test_tower_windows import structure


class IronCorner(unittest.TestCase):
    def test_iron_corner(self):
        p = read("iron-corner.json")
        spiral = read("spiral.json")
        self.assertEqual(p["walk"], spiral["walked_iron_corner"])
        self.assertEqual([r[:4] for r in p["walk"]], [r[:4] for r in spiral["blocks"][99:103]])
        self.assertEqual(spiral["blocks"][102], [82, -74, 10, "I", "preserve"])
        iron = "undergroundbiomes:igneous_stone_iron_ore@1"
        self.assertEqual(spiral["palette"]["I"], iron)
        self.assertNotIn(iron, spiral["inventory"])
        cells = {tuple(r[:3]): r[3] for r in p["blocks"]}
        keep = {tuple(r[:3]): r[3] for r in p["preserve"]}
        self.assertEqual((len(cells), len(keep)), (30, 7))
        self.assertEqual(len(p["blocks"]), len(cells))
        self.assertTrue(set(cells).isdisjoint(keep))
        self.assertTrue(set(cells).isdisjoint(tuple(r[:3]) for r in read("coal-seam.json")["blocks"]))
        self.assertTrue(set(cells).isdisjoint(map(tuple, spiral["keep_clear"])))
        self.assertEqual(Counter(cells.values()), dict(N=3, L=2, X=12, T=10, B=3))
        for q in [(83, -73, 9), (81, -72, 8), (83, -72, 8), (81, -73, 9)]:
            self.assertEqual(cells[q], "X")
        for y in (-74, -75):
            self.assertEqual(keep[82, y, 10], iron)
        for y in (-72, -73):
            self.assertEqual(keep[83, y, 10], "undergroundbiomes:igneous_stone_mekanism_oreblock@1")
        space = set()
        for x, y, z, code, light in p["walk"]:
            self.assertTrue(8 <= light <= 15)
            self.assertEqual(cells[x, y + 4, z], "T")
            space.update((x, y + i, z) for i in range(1, 4))
            if code == "N":
                self.assertEqual(cells[x, y, z], "N")
                self.assertEqual(keep[x, y - 1, z], "minecraft:dirt@0")
                self.assertEqual(p["properties"][code], spiral["properties"][code])
        self.assertEqual(set(map(tuple, p["keep_clear"])), space)
        self.assertEqual(len(space), 12)
        self.assertEqual(p["inventory"], Counter(
            "undergroundbiomes:igneous_stone_stairs@1" if c == "N" else p["palette"][c]
            for c in cells.values()))
        for name, plan, layer in (("iron-corner", p, cells),
                                  ("spiral", spiral, {tuple(r[:3]): r[3] for r in spiral["blocks"]})):
            nbt = structure(SITE / (name + ".nbt"))
            self.assertEqual(nbt["entities"], [])
            for block in nbt["blocks"]:
                q = tuple(a + b for a, b in zip(block["pos"], plan["bounds"][0]))
                code = layer.pop(q)
                self.assertEqual(nbt["palette"][block["state"]],
                                 {"Name": plan["palette"][code].split("@")[0],
                                  "Properties": plan["properties"][code]})
            self.assertFalse(layer)
