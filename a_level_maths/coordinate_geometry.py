"""Coordinate geometry in the Cartesian plane.

Examples:
    >>> distance((0, 0), (3, 4))
    5.0
    >>> line_through_points((0, 1), (2, 5))
    (2.0, 1.0)
"""

from __future__ import annotations

from math import hypot

Point = tuple[float, float]


def distance(first: Point, second: Point) -> float:
    """Find the distance between two Cartesian points."""
    return hypot(second[0] - first[0], second[1] - first[1])


def midpoint(first: Point, second: Point) -> Point:
    """Find the midpoint of two Cartesian points."""
    return ((first[0] + second[0]) / 2, (first[1] + second[1]) / 2)


def line_through_points(first: Point, second: Point) -> tuple[float, float]:
    """Return (gradient, y-intercept) for the line through two points.

    A vertical line has no finite gradient and raises ValueError.
    """
    dx = second[0] - first[0]
    if dx == 0:
        if second[1] == first[1]:
            raise ValueError("two distinct points are required to define a line")
        raise ValueError("a vertical line has no finite gradient")
    gradient = (second[1] - first[1]) / dx
    return gradient, first[1] - gradient * first[0]
