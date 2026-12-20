"""The last two flights must meet the existing gallery without touching the ladder."""
from collections import Counter
import unittest
from test_service_hatch import read, SITE
from test_tower_windows import structure


class RedstoneFlight(unittest.TestCase):
    def test_exit(self):
        p = read("redstone-flight.json")
        stair = read("spiral.json")
        self.assertEqual(p["blocks"][:7], stair["blocks"][173:180])
        self.assertEqual(stair["walked_redstone_flight"], p["walk"])
        self.assertEqual([r[:4] for r in p["walk"]], [r[:4] for r in stair["blocks"][173:182]])
        self.assertEqual(p["bounds"], [[79,-121,5],[82,-113,9]])
        self.assertEqual(p["properties"]["W"]["facing"], "west")
        self.assertEqual(p["properties"]["N"]["facing"], "north")
        grid = {tuple(r[:3]):r[3] for r in p["blocks"]}
        self.assertEqual(Counter(grid.values()), dict(T=6, L=6, B=4, W=3, N=3))
        self.assertEqual(p["inventory"], Counter(
            "undergroundbiomes:igneous_stone_stairs@1" if c in "NW" else p["palette"][c] for c in grid.values()))
        keep = {tuple(r[:3]):r[3] for r in p["preserve"]}
        self.assertEqual(len(keep), 34)
        self.assertEqual(keep[82,-122,10], stair["palette"]["R"])
        self.assertEqual(sum("realmite_ore" in k for k in keep.values()), 3)
        for h in (-118,-117,-116):
            self.assertEqual(keep[80,h,9],"minecraft:ladder@3")
        for name in ("lower-return", "north-window", "cinnabar-turn", "pilot"):
            self.assertTrue(set(grid).isdisjoint(tuple(r[:3]) for r in read(name+".json")["blocks"]))
        clear = {(x,h+j,z) for x,h,z,_,_ in p["walk"][:7] for j in (1,2,3)}
        self.assertEqual(clear, set(map(tuple,p["keep_clear"])))
        self.assertTrue(set(grid).isdisjoint(clear | set(keep)))
        self.assertTrue(all(8<=r[-1]<=15 for r in p["walk"]))
        nbt = structure(SITE/"redstone-flight.nbt")
        self.assertEqual(nbt["size"],[4,9,5])
        self.assertFalse(nbt["entities"])
        for block in nbt["blocks"]:
            xyz = tuple(a+b for a,b in zip(p["bounds"][0],block["pos"]))
            c = grid.pop(xyz)
            self.assertEqual(nbt["palette"][block["state"]], {"Name":p["palette"][c].split("@")[0],
                "Properties":p["properties"][c]})
        self.assertFalse(grid)
