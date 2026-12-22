import math
import unittest

from a_level_maths.algebra import (
    Interval,
    add_surds,
    combine_indices,
    divide_polynomials,
    evaluate_index,
    factor_theorem_remainder,
    is_polynomial_factor,
    multiply_surds,
    polynomial_value,
    power_of_power,
    satisfies_inequality_2d,
    simplify_surd,
    solve_linear,
    solve_linear_inequality,
    solve_quadratic,
    solve_quadratic_inequality,
)
from a_level_maths.calculus import differentiate_polynomial, integrate_polynomial
from a_level_maths.coordinate_geometry import (
    circle_chord_length,
    circle_equation,
    circle_from_diameter,
    circle_tangent_line,
    distance,
    line_through_points,
    midpoint,
    point_on_circle,
)
from a_level_maths.exponentials_logs import compound_growth, logarithm
from a_level_maths.mechanics import (
    displacement_from_acceleration,
    displacement_from_velocity,
    acceleration_from_displacement,
    acceleration_from_velocities,
    area_under_graph,
    final_velocity,
    final_velocity_from_displacement,
    segment_gradients,
    time_from_velocities,
    travel_graph_totals,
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
    box_plot_summary,
    cumulative_frequency_points,
    frequency_polygon_points,
    histogram_frequency_densities,
    mean,
    normal_cdf,
    population_variance,
    sample_without_replacement,
    stratified_sample,
    systematic_sample,
)
from a_level_maths.trigonometry import cosine_rule_side, sine_rule_side
from a_level_maths.vectors import add, angle_degrees, dot_product, magnitude
from a_level_maths.transformations import (
    enlarge_point,
    reflect_point,
    rotate_point,
    standard_graph_value,
    transform_graph_point,
    transformed_graph_value,
    translate_point,
)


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

    def test_indices_surds_polynomial_division_and_factor_theorem(self):
        self.assertEqual(combine_indices(3, 2, 4), (3, 6))
        self.assertEqual(combine_indices(5, 3, 1, "divide"), (5, 2))
        self.assertEqual(power_of_power(2, 3, 2), (2, 6))
        self.assertEqual(evaluate_index(16, 0.5), 4)
        self.assertEqual(evaluate_index(2, -3), 0.125)
        with self.assertRaises(ValueError):
            evaluate_index(0, -1)
        with self.assertRaises(ValueError):
            evaluate_index(-2, 0.5)

        self.assertEqual(simplify_surd(2, 12), (4, 3))
        self.assertEqual(add_surds(1, 8, 2, 2), (4, 2))
        self.assertEqual(multiply_surds(3, 2, 2, 8), (24, 1))
        with self.assertRaises(ValueError):
            add_surds(1, 2, 1, 3)

        quotient, remainder = divide_polynomials((1, 0, 0, -1), (1, -1))
        self.assertEqual(quotient, (1, 1, 1))
        self.assertEqual(remainder, (0.0,))
        self.assertEqual(factor_theorem_remainder((1, -3, 2), 1), 0)
        self.assertTrue(is_polynomial_factor((1, -3, 2), 1))
        self.assertFalse(is_polynomial_factor((1, -3, 2), 0))
        with self.assertRaises(ValueError):
            divide_polynomials((1, 2), (0, 0))

    def test_linear_quadratic_and_two_variable_inequalities(self):
        self.assertEqual(
            solve_linear_inequality(-2, 4, ">="),
            (Interval(None, 2, False, True),),
        )
        self.assertEqual(
            solve_quadratic_inequality(1, -5, 6, "<="),
            (Interval(2, 3, True, True),),
        )
        self.assertEqual(
            solve_quadratic_inequality(-1, 0, 1, ">"),
            (Interval(-1, 1),),
        )
        self.assertEqual(
            solve_quadratic_inequality(1, 0, 1, "<"),
            (),
        )
        self.assertEqual(
            solve_quadratic_inequality(1, 0, 0, ">="),
            (Interval(None, None),),
        )
        self.assertEqual(
            solve_quadratic_inequality(1, 0, 0, ">"),
            (Interval(None, 0), Interval(0, None)),
        )
        self.assertEqual(
            solve_quadratic_inequality(1, 0, 0, "<="),
            (Interval(0, 0, True, True),),
        )
        self.assertEqual(
            solve_quadratic_inequality(0, -2, 4, ">="),
            (Interval(None, 2, False, True),),
        )
        self.assertTrue(satisfies_inequality_2d(1, -1, 0, "<=", 2, 3))
        self.assertFalse(satisfies_inequality_2d(1, -1, 0, "<", 2, 2))
        with self.assertRaises(ValueError):
            solve_linear_inequality(1, 2, "=")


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

    def test_circle_equations_and_geometry(self):
        self.assertEqual(circle_equation((2, -1), 5), (2, -1, 5))
        self.assertEqual(circle_from_diameter((0, 0), (6, 8)), (3, 4, 5))
        self.assertTrue(point_on_circle((3, 4), (0, 0), 5))
        self.assertFalse(point_on_circle((0, 0), (0, 0), 5))
        self.assertEqual(circle_chord_length(5, 3), 8)
        self.assertEqual(circle_tangent_line((0, 0), (1, 0)), (1, 0, -1))
        with self.assertRaises(ValueError):
            circle_tangent_line((0, 0), (0, 0))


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

    def test_remaining_kinematic_and_travel_graph_calculations(self):
        self.assertEqual(acceleration_from_velocities(2, 14, 4), 3)
        self.assertEqual(time_from_velocities(2, 14, 3), 4)
        self.assertEqual(acceleration_from_displacement(2, 32, 4), 3)
        self.assertEqual(final_velocity_from_displacement(2, 3, 4), (-math.sqrt(28), math.sqrt(28)))
        self.assertEqual(segment_gradients(((0, 0), (2, 10), (4, 10))), (5, 0))
        points = ((0, 2), (2, -2))
        self.assertEqual(travel_graph_totals(points), (0, 2))
        self.assertEqual(area_under_graph(((0, 0), (2, 4)), absolute=True), 4)
        with self.assertRaises(ValueError):
            segment_gradients(((1, 0), (1, 2)))
        with self.assertRaises(ValueError):
            time_from_velocities(1, 2, 0)

    def test_sampling_and_statistical_diagram_data(self):
        population = tuple(range(10))
        self.assertEqual(
            sample_without_replacement(population, 4, seed=7),
            sample_without_replacement(population, 4, seed=7),
        )
        self.assertEqual(systematic_sample(population, 3, start=0), (0, 3, 6))
        stratified = stratified_sample(
            {"A": (1, 2, 3), "B": (4, 5, 6)},
            {"A": 2, "B": 1},
            seed=3,
        )
        self.assertEqual(len(stratified["A"]), 2)
        self.assertEqual(len(stratified["B"]), 1)

        classes = ((0, 10, 20), (10, 30, 40))
        self.assertEqual(
            histogram_frequency_densities(classes),
            ((0, 10, 2), (10, 30, 2)),
        )
        self.assertEqual(cumulative_frequency_points(classes), ((10, 20), (30, 60)))
        self.assertEqual(frequency_polygon_points(classes), ((5, 20), (20, 40)))
        self.assertEqual(box_plot_summary((5, 1, 3, 2, 4)), (1, 1.5, 3, 4.5, 5))
        with self.assertRaises(ValueError):
            sample_without_replacement((1, 2), 3)
        with self.assertRaises(ValueError):
            histogram_frequency_densities(((2, 1, 4),))


class TransformationTests(unittest.TestCase):
    def test_geometric_and_graph_transformations(self):
        self.assertEqual(translate_point((1, 2), 3, -1), (4, 1))
        self.assertEqual(reflect_point((2, 3), "y=x"), (3, 2))
        self.assertEqual(reflect_point((2, 3), "origin"), (-2, -3))
        rotated = rotate_point((1, 0), 90)
        self.assertAlmostEqual(rotated[0], 0)
        self.assertAlmostEqual(rotated[1], 1)
        self.assertEqual(enlarge_point((3, 4), 2, center=(1, 1)), (5, 7))
        self.assertEqual(
            transform_graph_point((2, 4), 2, 3, 1, 4),
            (5, 16),
        )
        self.assertEqual(standard_graph_value("quadratic", -3), 9)
        self.assertEqual(
            transformed_graph_value(lambda x: x**2, 5, 2, 3, 1, 4),
            16,
        )
        with self.assertRaises(ValueError):
            standard_graph_value("reciprocal", 0)
        with self.assertRaises(ValueError):
            transform_graph_point((1, 2), horizontal_scale=0)


if __name__ == "__main__":
    unittest.main()
