"""Run representative examples from each topic: python examples.py."""

from a_level_maths.algebra import polynomial_value, solve_quadratic
from a_level_maths.calculus import differentiate_polynomial, integrate_polynomial
from a_level_maths.coordinate_geometry import distance, line_through_points
from a_level_maths.exponentials_logs import compound_growth, logarithm
from a_level_maths.mechanics import displacement_from_acceleration
from a_level_maths.numerical_methods import bisection
from a_level_maths.sequences import arithmetic_sum, geometric_nth_term
from a_level_maths.statistics_probability import binomial_probability, mean
from a_level_maths.trigonometry import cosine_rule_side
from a_level_maths.vectors import angle_degrees, dot_product


def main() -> None:
    """Print one small worked calculation per syllabus area."""
    print("Algebra:", solve_quadratic(1, -5, 6), "and f(4) =", polynomial_value((1, -3, 2), 4))
    print("Coordinate geometry: distance =", distance((0, 0), (3, 4)),
          "line y = mx + c:", line_through_points((0, 1), (2, 5)))
    print("Sequences: arithmetic sum =", arithmetic_sum(3, 2, 5),
          "geometric u_4 =", geometric_nth_term(2, 3, 4))
    print("Trigonometry: third side =", cosine_rule_side(5, 7, 60), "(length units)")
    print("Exponentials/logs: growth =", compound_growth(1000, 5, 2),
          "log_2(32) =", logarithm(32, 2))
    print("Calculus: derivative coefficients =", differentiate_polynomial((3, 0, -2)),
          "integral =", integrate_polynomial((3, 0, -2), 0, 2))
    print("Numerical methods: root of x^2 - 2 =", bisection(lambda x: x * x - 2, 1, 2))
    print("Vectors: dot product =", dot_product((1, 2), (3, 4)),
          "angle =", angle_degrees((1, 0), (0, 1)), "degrees")
    print("Statistics/probability: mean =", mean((2, 4, 6)),
          "P(X=2), X~Bin(4, 0.5) =", binomial_probability(4, 2, 0.5))
    print("Mechanics: displacement =", displacement_from_acceleration(2, 3, 4))


if __name__ == "__main__":
    main()
