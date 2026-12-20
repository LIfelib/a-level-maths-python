"""Root-finding methods for continuous functions."""

from __future__ import annotations

from collections.abc import Callable


def bisection(function: Callable[[float], float], lower: float, upper: float,
              tolerance: float = 1e-10, max_iterations: int = 1000) -> float:
    """Approximate a root in [lower, upper] using the bisection method."""
    if tolerance <= 0:
        raise ValueError("tolerance must be positive")
    if max_iterations < 1:
        raise ValueError("max_iterations must be positive")
    f_lower = function(lower)
    f_upper = function(upper)
    if f_lower == 0:
        return lower
    if f_upper == 0:
        return upper
    if f_lower * f_upper > 0:
        raise ValueError("function values at the bounds must have opposite signs")

    for _ in range(max_iterations):
        middle = (lower + upper) / 2
        f_middle = function(middle)
        if f_middle == 0 or (upper - lower) / 2 <= tolerance:
            return middle
        if f_lower * f_middle < 0:
            upper, f_upper = middle, f_middle
        else:
            lower, f_lower = middle, f_middle
    raise RuntimeError("bisection did not converge within max_iterations")


def newton_raphson(function: Callable[[float], float],
                   derivative: Callable[[float], float], initial_guess: float,
                   tolerance: float = 1e-10,
                   max_iterations: int = 100) -> float:
    """Approximate a root with Newton-Raphson, raising if it cannot converge."""
    if tolerance <= 0:
        raise ValueError("tolerance must be positive")
    if max_iterations < 1:
        raise ValueError("max_iterations must be positive")
    estimate = initial_guess
    for _ in range(max_iterations):
        value = function(estimate)
        if abs(value) <= tolerance:
            return estimate
        slope = derivative(estimate)
        if slope == 0:
            raise ValueError("derivative is zero at the current estimate")
        next_estimate = estimate - value / slope
        if abs(next_estimate - estimate) <= tolerance:
            if abs(function(next_estimate)) <= tolerance:
                return next_estimate
        estimate = next_estimate
    raise RuntimeError("Newton-Raphson did not converge within max_iterations")
