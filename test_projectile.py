import math
import unittest
from projectile import G, simulate


class FlightTests(unittest.TestCase):
    def test_vacuum_convergence(self):
        exact = 25**2 / G
        errors = [abs(simulate(45, 25, 0, step).x[-1] - exact) for step in (0.01, 0.001)]
        self.assertLess(errors[1], errors[0])
        self.assertLess(errors[1] / exact, 0.001)

    def test_linear_drag(self):
        for k in (0.2, 9):
            f = simulate(45, 25, k)
            v = 25 / math.sqrt(2)
            t = f.t[-1]
            factor = -math.expm1(-k*t)/k
            self.assertLess(abs((v + G/k)*factor - G*t/k), 0.2)
            self.assertAlmostEqual(f.x[-1], v*factor, delta=0.05)
            self.assertEqual(f.y[-1], 0)
            self.assertGreater(min(f.y[1:-1]), 0)

    def test_vertical(self):
        self.assertEqual(max(simulate(90, 20, 0.1).x), 0)

    def test_invalid(self):
        for args in [(0,10,1), (30,-2,0), (45,20,-1), (30,float('nan'),0)]:
            with self.assertRaises(ValueError):
                simulate(*args)
