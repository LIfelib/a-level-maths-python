"""Arithmetic and geometric sequences and series.

Sequence positions are one-based, as they are commonly written in exam questions.
"""

from __future__ import annotations


def _check_position(n: int) -> None:
    if not isinstance(n, int) or isinstance(n, bool) or n < 1:
        raise ValueError("n must be a positive integer")


def arithmetic_nth_term(first: float, difference: float, n: int) -> float:
    """Return the nth term of an arithmetic sequence."""
    _check_position(n)
    return first + (n - 1) * difference


def arithmetic_sum(first: float, difference: float, n: int) -> float:
    """Return the sum of the first n terms of an arithmetic sequence."""
    _check_position(n)
    last = arithmetic_nth_term(first, difference, n)
    return n * (first + last) / 2


def geometric_nth_term(first: float, ratio: float, n: int) -> float:
    """Return the nth term of a geometric sequence."""
    _check_position(n)
    return first * ratio ** (n - 1)


def geometric_sum(first: float, ratio: float, n: int) -> float:
    """Return the sum of the first n terms of a geometric sequence."""
    _check_position(n)
    if ratio == 1:
        return first * n
    return first * (1 - ratio**n) / (1 - ratio)
