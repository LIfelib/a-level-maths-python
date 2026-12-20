import math
import unittest

from a_level_maths.algebra import polynomial_value, solve_linear, solve_quadratic
from a_level_maths.calculus import differentiate_polynomial, integrate_polynomial
from a_level_maths.coordinate_geometry import distance, line_through_points, midpoint
from a_level_maths.exponentials_logs import compound_growth, logarithm
from a_level_maths.mechanics import (
    displacement_from_acceleration,
    displacement_from_velocity,
    final_velocity,
)
from a_level_maths.numerical_methods import bisection, newton_raphson
from a_level_maths.sequences import (
    arithmetic_nth_term,
    arithmetic_sum,
    geometric_nth_term,
    geometric_sum,
)
from a_level_maths.statistics_probability import (
    binomial_probability,
    mean,
    normal_cdf,
    population_variance,
)
from a_level_maths.trigonometry import cosine_rule_side, sine_rule_side
from a_level_maths.vectors import add, angle_degrees, dot_product, magnitude


class AlgebraTests(unittest.TestCase):
    def test_linear_and_quadratic_solutions(self):
        self.assertEqual(solve_linear(2, 3), -1.5)
        roots = solve_quadratic(1, -5, 6)
        self.assertEqual(roots, (complex(3), complex(2)))
        self.assertEqual(solve_quadratic(1, 0, 1), (1j, -1j))

    def test_polynomial_value_and_invalid_equations(self):
        self.assertEqual(polynomial_value((1, -3, 2), 4), 6)
        with self.assertRaises(ValueError):
            solve_linear(0, 1)
        with self.assertRaises(ValueError):
            solve_quadratic(0, 2, 1)


class GeometryAndSequenceTests(unittest.TestCase):
    def test_coordinate_geometry(self):
        self.assertEqual(distance((0, 0), (3, 4)), 5)
        self.assertEqual(midpoint((1, 2), (3, 6)), (2, 4))
        self.assertEqual(line_through_points((0, 1), (2, 5)), (2, 1))
        with self.assertRaises(ValueError):
            line_through_points((2, 1), (2, 5))
        with self.assertRaises(ValueError):
            line_through_points((2, 1), (2, 1))

    def test_sequences_and_series(self):
        self.assertEqual(arithmetic_nth_term(3, 2, 5), 11)
        self.assertEqual(arithmetic_sum(3, 2, 5), 35)
        self.assertEqual(geometric_nth_term(2, 3, 4), 54)
        self.assertEqual(geometric_sum(2, 1, 4), 8)
        self.assertEqual(geometric_sum(2, 3, 3), 26)
        with self.assertRaises(ValueError):
            arithmetic_nth_term(1, 2, 0)


class TrigonometryAndExponentialTests(unittest.TestCase):
    def test_triangle_rules_use_degrees(self):
        self.assertAlmostEqual(cosine_rule_side(5, 7, 60), math.sqrt(39))
        self.assertAlmostEqual(sine_rule_side(10, 30, 90), 20)
        with self.assertRaises(ValueError):
            cosine_rule_side(5, 7, 180)
        with self.assertRaises(ValueError):
            sine_rule_side(10, 100, 80)

    def test_growth_and_logarithm_domains(self):
        self.assertAlmostEqual(compound_growth(1000, 5, 2), 1102.5)
        self.assertEqual(logarithm(32, 2), 5)
        for value, base in ((0, 2), (10, 1), (10, 0)):
            with self.subTest(value=value, base=base), self.assertRaises(ValueError):
                logarithm(value, base)
        with self.assertRaises(ValueError):
            compound_growth(100, -100, 1)


class CalculusAndNumericalTests(unittest.TestCase):
    def test_polynomial_calculus(self):
        self.assertEqual(differentiate_polynomial((3, 0, -2)), (6, 0))
        self.assertEqual(differentiate_polynomial((7,)), (0.0,))
        self.assertEqual(integrate_polynomial((3, 0, -2), 0, 2), 4)

    def test_root_finding(self):
        root = bisection(lambda x: x * x - 2, 1, 2)
        self.assertAlmostEqual(root, math.sqrt(2), places=9)
        root = newton_raphson(lambda x: x * x - 2, lambda x: 2 * x, 1)
        self.assertAlmostEqual(root, math.sqrt(2), places=9)
        with self.assertRaises(ValueError):
            bisection(lambda x: x * x + 1, -1, 1)
        with self.assertRaises(ValueError):
            newton_raphson(lambda x: x * x + 1, lambda x: 0, 1)


class VectorStatisticsMechanicsTests(unittest.TestCase):
    def test_vector_operations_and_domains(self):
        self.assertEqual(add((1, 2), (3, 4)), (4, 6))
        self.assertEqual(dot_product((1, 2), (3, 4)), 11)
        self.assertEqual(magnitude((3, 4)), 5)
        self.assertAlmostEqual(angle_degrees((1, 0), (0, 1)), 90)
        with self.assertRaises(ValueError):
            dot_product((1,), (1, 2))
        with self.assertRaises(ValueError):
            angle_degrees((0, 0), (1, 0))

    def test_statistics_and_probability(self):
        self.assertEqual(mean((2, 4, 6)), 4)
        self.assertEqual(population_variance((2, 4, 6)), 8 / 3)
        self.assertEqual(binomial_probability(4, 2, 0.5), 0.375)
        self.assertEqual(normal_cdf(0), 0.5)
        with self.assertRaises(ValueError):
            mean(())
        with self.assertRaises(ValueError):
            binomial_probability(3, 4, 0.5)

    def test_constant_acceleration_equations(self):
        self.assertEqual(final_velocity(2, 3, 4), 14)
        self.assertEqual(displacement_from_velocity(2, 14, 4), 32)
        self.assertEqual(displacement_from_acceleration(2, 3, 4), 32)
        with self.assertRaises(ValueError):
            final_velocity(0, 1, -1)


if __name__ == "__main__":
    unittest.main()
