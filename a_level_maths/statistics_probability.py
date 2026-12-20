"""Descriptive statistics and discrete probability."""

from __future__ import annotations

from math import comb, erf, sqrt


def mean(values: tuple[float, ...]) -> float:
    """Return the arithmetic mean of a non-empty collection."""
    if not values:
        raise ValueError("at least one value is required")
    return sum(values) / len(values)


def population_variance(values: tuple[float, ...]) -> float:
    """Return population variance, dividing by the number of observations."""
    average = mean(values)
    return sum((value - average) ** 2 for value in values) / len(values)


def binomial_probability(trials: int, successes: int, probability: float) -> float:
    """Calculate P(X = successes) for a binomial random variable."""
    if not isinstance(trials, int) or isinstance(trials, bool) or trials < 0:
        raise ValueError("trials must be a non-negative integer")
    if not isinstance(successes, int) or isinstance(successes, bool) or not 0 <= successes <= trials:
        raise ValueError("successes must be an integer between 0 and trials")
    if not 0 <= probability <= 1:
        raise ValueError("probability must be between 0 and 1")
    return comb(trials, successes) * probability**successes * (
        1 - probability
    ) ** (trials - successes)


def normal_cdf(value: float, mean_value: float = 0,
               standard_deviation: float = 1) -> float:
    """Return P(X <= value) for a normal distribution."""
    if standard_deviation <= 0:
        raise ValueError("standard deviation must be positive")
    z_score = (value - mean_value) / (standard_deviation * sqrt(2))
    return (1 + erf(z_score)) / 2
