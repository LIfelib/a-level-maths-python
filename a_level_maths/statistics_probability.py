"""Descriptive statistics and discrete probability."""

from __future__ import annotations

from math import comb, erf, sqrt
from random import Random
from typing import Mapping, Optional, Sequence, TypeVar

T = TypeVar("T")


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


def sample_without_replacement(population: Sequence[T], sample_size: int,
                               seed: Optional[int] = None) -> tuple[T, ...]:
    """Draw a reproducible simple random sample without replacement."""
    if not isinstance(sample_size, int) or isinstance(sample_size, bool):
        raise ValueError("sample_size must be an integer")
    if not 0 <= sample_size <= len(population):
        raise ValueError("sample_size must be between zero and population size")
    return tuple(Random(seed).sample(list(population), sample_size))


def systematic_sample(population: Sequence[T], sample_size: int,
                      start: float = 0) -> tuple[T, ...]:
    """Select evenly spaced items, with a start offset within one sampling interval."""
    if not isinstance(sample_size, int) or isinstance(sample_size, bool):
        raise ValueError("sample_size must be an integer")
    if not 0 <= sample_size <= len(population):
        raise ValueError("sample_size must be between zero and population size")
    if sample_size == 0:
        if start != 0:
            raise ValueError("start must be zero for an empty sample")
        return ()
    interval = len(population) / sample_size
    if not 0 <= start < interval:
        raise ValueError("start must be within one sampling interval")
    return tuple(
        population[int(start + index * interval)]
        for index in range(sample_size)
    )


def stratified_sample(strata: Mapping[str, Sequence[T]],
                      sample_sizes: Mapping[str, int],
                      seed: Optional[int] = None) -> dict[str, tuple[T, ...]]:
    """Draw the requested simple random sample from each named stratum."""
    if set(strata) != set(sample_sizes):
        raise ValueError("sample_sizes must specify every stratum exactly once")
    rng = Random(seed)
    result = {}
    for name, members in strata.items():
        size = sample_sizes[name]
        if not isinstance(size, int) or isinstance(size, bool):
            raise ValueError("each stratum sample size must be an integer")
        if not 0 <= size <= len(members):
            raise ValueError("stratum sample size must be within its population size")
        result[name] = tuple(rng.sample(list(members), size))
    return result


def _validate_classes(classes: Sequence[tuple[float, float, float]]) -> None:
    if not classes:
        raise ValueError("at least one class is required")
    previous_upper = None
    for lower, upper, frequency in classes:
        if upper <= lower:
            raise ValueError("each class upper boundary must exceed its lower boundary")
        if frequency < 0:
            raise ValueError("frequencies must not be negative")
        if previous_upper is not None and lower < previous_upper:
            raise ValueError("classes must be ordered and must not overlap")
        previous_upper = upper


def histogram_frequency_densities(
    classes: Sequence[tuple[float, float, float]]
) -> tuple[tuple[float, float, float], ...]:
    """Return ``(lower boundary, upper boundary, frequency density)`` for classes."""
    _validate_classes(classes)
    return tuple(
        (lower, upper, frequency / (upper - lower))
        for lower, upper, frequency in classes
    )


def cumulative_frequency_points(
    classes: Sequence[tuple[float, float, float]]
) -> tuple[tuple[float, float], ...]:
    """Return upper class boundaries and their cumulative frequencies."""
    _validate_classes(classes)
    cumulative = 0.0
    points = []
    for _, upper, frequency in classes:
        cumulative += frequency
        points.append((upper, cumulative))
    return tuple(points)


def frequency_polygon_points(
    classes: Sequence[tuple[float, float, float]]
) -> tuple[tuple[float, float], ...]:
    """Return class midpoints and frequencies for a frequency polygon."""
    _validate_classes(classes)
    return tuple(((lower + upper) / 2, frequency)
                 for lower, upper, frequency in classes)


def _median(sorted_values: Sequence[float]) -> float:
    middle = len(sorted_values) // 2
    if len(sorted_values) % 2:
        return sorted_values[middle]
    return (sorted_values[middle - 1] + sorted_values[middle]) / 2


def box_plot_summary(values: Sequence[float]
                     ) -> tuple[float, float, float, float, float]:
    """Return min, lower quartile, median, upper quartile, and max.

    Quartiles are medians of the lower and upper halves; for an odd-sized
    sample the overall median is excluded from both halves.
    """
    if not values:
        raise ValueError("at least one value is required")
    ordered = sorted(values)
    middle = len(ordered) // 2
    lower_half = ordered[:middle]
    upper_half = ordered[middle + 1:] if len(ordered) % 2 else ordered[middle:]
    lower_quartile = _median(lower_half) if lower_half else ordered[0]
    upper_quartile = _median(upper_half) if upper_half else ordered[-1]
    return ordered[0], lower_quartile, _median(ordered), upper_quartile, ordered[-1]
