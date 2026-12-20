"""Polynomial differentiation and definite integration.

Coefficients are ordered by descending power; for example (3, 0, -2) represents
3x^2 - 2.
"""

from __future__ import annotations


def differentiate_polynomial(coefficients: tuple[float, ...]) -> tuple[float, ...]:
    """Return coefficients of the derivative in descending-power order."""
    degree = len(coefficients) - 1
    derivative = tuple(coefficient * (degree - index)
                       for index, coefficient in enumerate(coefficients[:-1]))
    return derivative or (0.0,)


def integrate_polynomial(coefficients: tuple[float, ...],
                         lower: float, upper: float) -> float:
    """Evaluate the definite integral of a polynomial between two bounds."""
    degree = len(coefficients)
    total = 0.0
    for index, coefficient in enumerate(coefficients):
        power = degree - index
        total += coefficient * (upper**power - lower**power) / power
    return total
