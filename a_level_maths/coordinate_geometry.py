"""Coordinate geometry in the Cartesian plane.

Examples:
    >>> distance((0, 0), (3, 4))
    5.0
    >>> line_through_points((0, 1), (2, 5))
    (2.0, 1.0)
"""

from __future__ import annotations

from math import hypot, isclose, sqrt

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


def circle_equation(center: Point, radius: float) -> tuple[float, float, float]:
    """Return ``(h, k, r)`` for the circle ``(x-h)^2 + (y-k)^2 = r^2``."""
    if radius <= 0:
        raise ValueError("radius must be positive")
    return center[0], center[1], radius


def circle_from_diameter(first: Point, second: Point) -> tuple[float, float, float]:
    """Return ``(h, k, r)`` for the circle with the given diameter endpoints."""
    center = midpoint(first, second)
    radius = distance(first, second) / 2
    if radius == 0:
        raise ValueError("diameter endpoints must be distinct")
    return center[0], center[1], radius


def point_on_circle(point: Point, center: Point, radius: float,
                    tolerance: float = 1e-9) -> bool:
    """Test whether a point lies on a circle within an absolute tolerance."""
    if radius <= 0 or tolerance < 0:
        raise ValueError("radius must be positive and tolerance non-negative")
    return isclose(distance(point, center), radius, rel_tol=0, abs_tol=tolerance)


def circle_chord_length(radius: float, distance_from_center: float) -> float:
    """Return a chord length from its perpendicular distance to the centre."""
    if radius <= 0:
        raise ValueError("radius must be positive")
    if not 0 <= distance_from_center <= radius:
        raise ValueError("distance from centre must be between zero and radius")
    return 2 * sqrt(radius**2 - distance_from_center**2)


def circle_tangent_line(center: Point, point: Point) -> tuple[float, float, float]:
    """Return ``(a, b, c)`` for the tangent line ``a*x + b*y + c = 0``."""
    a = point[0] - center[0]
    b = point[1] - center[1]
    if a == 0 and b == 0:
        raise ValueError("tangent point must not be the circle centre")
    c = -(a * point[0] + b * point[1])
    return a, b, c
