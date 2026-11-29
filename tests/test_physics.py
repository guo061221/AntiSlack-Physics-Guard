import unittest
from antislack.physics import Body2D


class TestPhysics(unittest.TestCase):
    def test_coulomb_repulsion_pushes_away(self):
        b = Body2D(200.0, 200.0)
        dist = b.apply_coulomb_repulsion(180.0, 200.0, strength=120000.0, radius=250.0)
        self.assertLess(dist, 25.0)
        self.assertGreater(b.vx, 0.0)

    def test_wall_bounce(self):
        b = Body2D(5.0, 100.0, vx=-20.0, vy=0.0)
        bounced = b.step_and_bounce(20.0, 20.0, 500.0, 500.0)
        self.assertTrue(bounced)
        self.assertGreaterEqual(b.x, 20.0)
        self.assertGreater(b.vx, 0.0)


if __name__ == "__main__":
    unittest.main()
