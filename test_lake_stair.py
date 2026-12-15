"""Offline tests for the companion's single-tread staircase helper."""
import contextlib
import io
import unittest
from lake_stair import station, walk

SITE = {"x": 100, "z": 200}

class Client:
    def __init__(self):
        self.state = dict(isolated=True, continuous=True, inWorld=True, name="Builder",
                          dimension=0, screen="", reason="", hp=20, food=17, moving=False,
                          ground=True, ladder=False, xyz=(78.5,126,203.5))
        self.light = 11
        self.moves = []
        self.freeze = False
        self.cancelled = False

    def call(self, op, *args):
        if op == "state":
            return self.state.copy()
        if op == "base":
            self.bounds = args
            return
        if op == "block-light":
            return self.light
        if op == "shop-flight":
            x,y,z = args
            if self.freeze:
                self.state["moving"] = True
            else:
                self.state["xyz"] = (x+.5, y, z+.5)
            self.moves.append(args)
            return "Stair"
        if op == "cancel":
            self.cancelled = True
            return
        raise AssertionError(op)

class Trip(unittest.TestCase):
    def travel(self, client, end):
        with contextlib.redirect_stdout(io.StringIO()):
            return walk(client.call, SITE, "Builder", end, sleep=lambda _: None)

    def test_return(self):
        c = Client()
        self.assertEqual(station(SITE, 1), (79,126,203))
        self.assertEqual(station(SITE, 63), (141,64,203))
        for end in (1,26,63,0):
            self.assertEqual(self.travel(c, end), end)
        self.assertEqual(c.moves, [station(SITE,i) for i in [*range(1,64),*range(62,-1,-1)]])

    def test_wrong_position_and_client(self):
        for key,bad in (("isolated",False),("screen","Menu"),("moving",True),("food",13),
                        ("name","Other"),("hp",19),("xyz",(78.5,126,204.5)),("ground",False),
                        ("ladder",True),("continuous",False),("dimension",1),("reason","Paused")):
            c = Client()
            c.state[key] = bad
            with self.assertRaises(RuntimeError):
                self.travel(c, 1)
            self.assertFalse(c.moves)

    def test_range_and_light(self):
        c = Client()
        for goal in (-1,64):
            with self.assertRaises(ValueError):
                self.travel(c, goal)
        c.light = 7
        with self.assertRaises(RuntimeError):
            self.travel(c, 1)
        self.assertFalse(c.moves)

    def test_timeout(self):
        c = Client()
        c.freeze = True
        with self.assertRaises(RuntimeError):
            self.travel(c, 2)
        self.assertEqual(len(c.moves),1)
        self.assertTrue(c.cancelled)

if __name__ == "__main__":
    unittest.main()
