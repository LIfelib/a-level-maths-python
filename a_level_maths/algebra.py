"""Algebra and functions.

Examples:
    >>> solve_linear(2, 3)
    -1.5
    >>> polynomial_value((1, -3, 2), 4)  # x^2 - 3x + 2 at x = 4
    6.0
"""

from __future__ import annotations

from cmath import sqrt


def solve_linear(coefficient: float, constant: float) -> float:
    """Solve coefficient*x + constant = 0."""
    if coefficient == 0:
        raise ValueError("coefficient must be non-zero")
    return -constant / coefficient


def solve_quadratic(a: float, b: float, c: float) -> tuple[complex, complex]:
    """Return both roots of ax^2 + bx + c = 0, including complex roots."""
    if a == 0:
        raise ValueError("a must be non-zero for a quadratic")
    discriminant = b * b - 4 * a * c
    root = sqrt(discriminant)
    denominator = 2 * a
    return (-b + root) / denominator, (-b - root) / denominator


def polynomial_value(coefficients: tuple[float, ...], x: float) -> float:
    """Evaluate a polynomial whose coefficients are ordered by descending power."""
    value = 0.0
    for coefficient in coefficients:
        value = value * x + coefficient
    return value
