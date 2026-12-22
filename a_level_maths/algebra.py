"""Algebra and functions.

Examples:
    >>> solve_linear(2, 3)
    -1.5
    >>> polynomial_value((1, -3, 2), 4)  # x^2 - 3x + 2 at x = 4
    6.0
"""

from __future__ import annotations

from cmath import sqrt
from dataclasses import dataclass
from math import sqrt as real_sqrt
from typing import Optional


@dataclass(frozen=True)
class Interval:
    """A real interval; ``None`` denotes an unbounded endpoint."""

    lower: Optional[float]
    upper: Optional[float]
    include_lower: bool = False
    include_upper: bool = False


def combine_indices(base: float, first_power: float, second_power: float,
                    operation: str = "multiply") -> tuple[float, float]:
    """Combine like bases using the product or quotient index law."""
    if operation not in ("multiply", "divide"):
        raise ValueError("operation must be 'multiply' or 'divide'")
    if operation == "divide" and base == 0:
        raise ValueError("cannot divide powers of zero")
    power = first_power + second_power if operation == "multiply" else first_power - second_power
    return base, power


def power_of_power(base: float, power: float, outer_power: float) -> tuple[float, float]:
    """Return the base and combined exponent for ``(base**power)**outer_power``."""
    return base, power * outer_power


def evaluate_index(base: float, exponent: float) -> float:
    """Evaluate a real power, rejecting undefined or non-real cases."""
    if base == 0 and exponent <= 0:
        raise ValueError("zero cannot be raised to a non-positive power")
    if base < 0 and not float(exponent).is_integer():
        raise ValueError("a negative base requires an integer exponent")
    return float(base**exponent)


def simplify_surd(coefficient: int, radicand: int) -> tuple[int, int]:
    """Return ``(a, b)`` for the simplified expression ``a*sqrt(b)``."""
    if (
        not isinstance(coefficient, int)
        or isinstance(coefficient, bool)
        or not isinstance(radicand, int)
        or isinstance(radicand, bool)
    ):
        raise ValueError("coefficient and radicand must be integers")
    if radicand < 0:
        raise ValueError("radicand must not be negative")
    if radicand == 0 or coefficient == 0:
        return 0, 0

    outside = 1
    inside = 1
    remainder = radicand
    factor = 2
    while factor * factor <= remainder:
        exponent = 0
        while remainder % factor == 0:
            remainder //= factor
            exponent += 1
        outside *= factor ** (exponent // 2)
        if exponent % 2:
            inside *= factor
        factor = 3 if factor == 2 else factor + 2
    return coefficient * outside, inside * remainder


def add_surds(first_coefficient: int, first_radicand: int,
              second_coefficient: int, second_radicand: int) -> tuple[int, int]:
    """Add like surds and return a simplified ``(coefficient, radicand)``."""
    first = simplify_surd(first_coefficient, first_radicand)
    second = simplify_surd(second_coefficient, second_radicand)
    if first[0] == 0:
        return second
    if second[0] == 0:
        return first
    if first[1] != second[1]:
        raise ValueError("only like surds can be added")
    return simplify_surd(first[0] + second[0], first[1])


def multiply_surds(first_coefficient: int, first_radicand: int,
                   second_coefficient: int, second_radicand: int) -> tuple[int, int]:
    """Multiply surds and return a simplified ``(coefficient, radicand)``."""
    first = simplify_surd(first_coefficient, first_radicand)
    second = simplify_surd(second_coefficient, second_radicand)
    return simplify_surd(first[0] * second[0], first[1] * second[1])


def divide_polynomials(dividend: tuple[float, ...],
                       divisor: tuple[float, ...]
                       ) -> tuple[tuple[float, ...], tuple[float, ...]]:
    """Return quotient and remainder for descending-power polynomial coefficients."""
    if not dividend or not divisor:
        raise ValueError("polynomials must have at least one coefficient")
    dividend_values = list(dividend)
    divisor_values = list(divisor)
    while len(dividend_values) > 1 and dividend_values[0] == 0:
        dividend_values.pop(0)
    while len(divisor_values) > 1 and divisor_values[0] == 0:
        divisor_values.pop(0)
    if all(coefficient == 0 for coefficient in divisor_values):
        raise ValueError("divisor polynomial must not be zero")
    if len(dividend_values) < len(divisor_values):
        return (0.0,), tuple(dividend_values)

    quotient = [0.0] * (len(dividend_values) - len(divisor_values) + 1)
    remainder = dividend_values[:]
    for index in range(len(quotient)):
        factor = remainder[index] / divisor_values[0]
        quotient[index] = factor
        for offset, coefficient in enumerate(divisor_values):
            remainder[index + offset] -= factor * coefficient
    if len(divisor_values) == 1:
        remainder = [0.0]
    else:
        remainder = remainder[-(len(divisor_values) - 1):]
    if all(abs(coefficient) < 1e-12 for coefficient in remainder):
        remainder = [0.0]
    return tuple(quotient), tuple(remainder)


def factor_theorem_remainder(coefficients: tuple[float, ...], root: float) -> float:
    """Return the remainder when dividing by ``x - root``."""
    if not coefficients:
        raise ValueError("a polynomial must have at least one coefficient")
    return polynomial_value(coefficients, root)


def is_polynomial_factor(coefficients: tuple[float, ...], root: float,
                         tolerance: float = 1e-12) -> bool:
    """Return whether ``x - root`` is a factor within the given tolerance."""
    if tolerance < 0:
        raise ValueError("tolerance must not be negative")
    return abs(factor_theorem_remainder(coefficients, root)) <= tolerance


def _validate_relation(relation: str) -> None:
    if relation not in ("<", "<=", ">", ">="):
        raise ValueError("relation must be one of '<', '<=', '>', '>='")


def _relation_holds(value: float, relation: str) -> bool:
    return {
        "<": value < 0,
        "<=": value <= 0,
        ">": value > 0,
        ">=": value >= 0,
    }[relation]


def solve_linear_inequality(coefficient: float, constant: float,
                            relation: str) -> tuple[Interval, ...]:
    """Solve ``coefficient*x + constant relation 0`` as real intervals."""
    _validate_relation(relation)
    if coefficient == 0:
        return (Interval(None, None),) if _relation_holds(constant, relation) else ()

    boundary = -constant / coefficient
    if coefficient < 0:
        relation = {"<": ">", "<=": ">=", ">": "<", ">=": "<="}[relation]
    if relation in ("<", "<="):
        return (Interval(None, boundary, include_upper=relation == "<="),)
    return (Interval(boundary, None, include_lower=relation == ">="),)


def _merge_intervals(intervals: list[Interval]) -> tuple[Interval, ...]:
    merged: list[Interval] = []
    for interval in intervals:
        if not merged:
            merged.append(interval)
            continue
        previous = merged[-1]
        touches = previous.upper == interval.lower
        if previous.upper is None or interval.lower is None:
            touches = True
        if touches and (previous.include_upper or interval.include_lower):
            merged[-1] = Interval(
                previous.lower,
                interval.upper,
                previous.include_lower,
                interval.include_upper,
            )
        else:
            merged.append(interval)
    return tuple(merged)


def solve_quadratic_inequality(a: float, b: float, c: float,
                               relation: str) -> tuple[Interval, ...]:
    """Solve ``a*x**2 + b*x + c relation 0`` as real intervals."""
    _validate_relation(relation)
    if a == 0:
        return solve_linear_inequality(b, c, relation)

    discriminant = b * b - 4 * a * c
    if discriminant < 0:
        return (Interval(None, None),) if _relation_holds(a, relation) else ()
    if discriminant == 0:
        roots = [-b / (2 * a)]
    else:
        root = real_sqrt(discriminant)
        roots = sorted(((-b - root) / (2 * a), (-b + root) / (2 * a)))
    if len(roots) == 2 and roots[0] == roots[1]:
        roots.pop()

    intervals: list[Interval] = []
    boundaries: list[Optional[float]] = [None, *roots, None]
    for index in range(len(boundaries) - 1):
        lower, upper = boundaries[index], boundaries[index + 1]
        sample = upper - 1 if lower is None else lower + 1 if upper is None else (lower + upper) / 2
        value = (a * sample + b) * sample + c
        if _relation_holds(value, relation):
            intervals.append(Interval(lower, upper))
    if relation in ("<=", ">="):
        intervals.extend(Interval(root, root, True, True) for root in roots)
    intervals.sort(
        key=lambda item: (
            float("-inf") if item.lower is None else item.lower,
            float("inf") if item.upper is None else item.upper,
        )
    )
    return _merge_intervals(intervals)


def satisfies_inequality_2d(x_coefficient: float, y_coefficient: float,
                            constant: float, relation: str,
                            x: float, y: float) -> bool:
    """Test whether ``(x, y)`` satisfies ``ax + by + c relation 0``."""
    _validate_relation(relation)
    return _relation_holds(x_coefficient * x + y_coefficient * y + constant, relation)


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
