"""Vector operations for vectors of any non-zero dimension."""

from __future__ import annotations

from math import acos, degrees, sqrt

Vector = tuple[float, ...]


def _check_dimensions(first: Vector, second: Vector) -> None:
    if not first or len(first) != len(second):
        raise ValueError("vectors must have the same non-zero dimension")


def add(first: Vector, second: Vector) -> Vector:
    """Add two vectors of equal dimension."""
    _check_dimensions(first, second)
    return tuple(a + b for a, b in zip(first, second))


def dot_product(first: Vector, second: Vector) -> float:
    """Calculate the scalar product of two vectors."""
    _check_dimensions(first, second)
    return sum(a * b for a, b in zip(first, second))


def magnitude(vector: Vector) -> float:
    """Calculate a vector's magnitude."""
    if not vector:
        raise ValueError("vector must have at least one component")
    return sqrt(sum(component**2 for component in vector))


def angle_degrees(first: Vector, second: Vector) -> float:
    """Return the smaller angle between two non-zero vectors in degrees."""
    _check_dimensions(first, second)
    denominator = magnitude(first) * magnitude(second)
    if denominator == 0:
        raise ValueError("angle is undefined for a zero vector")
    cosine = max(-1.0, min(1.0, dot_product(first, second) / denominator))
    return degrees(acos(cosine))
