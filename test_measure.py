import unittest
from measure import draw


class MapTest(unittest.TestCase):
    def setUp(self):
        self.scene = dict(xyz=[-.2, 11, 2.1], occupied=["0,2"],
                          surface={"-1,10,2":"mod:base","-1,11,1":"mod:post",
                                   "-2,10,2":"mod:tile","0,10,2":"mod:base"})

    def test_offsets(self):
        s = draw(self.scene, 1, (-2,10,2))
        self.assertIn("Feet -1 11 2", s)
        self.assertIn("East -1   Up -1   South +0", s)
        self.assertIn("[.] @  ! ", s)
        self.assertIn(" ?  #  ? ", s)

    def test_plan(self):
        plan = dict(blocks=[[1,0,0,"M","floor"], [1,1,0,"E","rail"]],
                    palette={"M":dict(id="mod:test",meta=3)})
        s = draw(self.scene, 1, (0,10,2), plan, (-1,10,2))
        self.assertIn("[!]", s)
        self.assertIn("[M]", s)
        self.assertNotIn("[E]", s)
        self.assertIn("M  mod:test@3", s)

    def test_outside(self):
        self.assertIn("outside view", draw(self.scene, 1, (1,10,2)))


if __name__ == "__main__":
    unittest.main()
