"""Geometric and graph transformations in the Cartesian plane."""

from __future__ import annotations

from math import cos, radians, sin
from typing import Callable

from a_level_maths.coordinate_geometry import Point


def translate_point(point: Point, horizontal: float = 0,
                    vertical: float = 0) -> Point:
    """Translate a point by the vector ``(horizontal, vertical)``."""
    return point[0] + horizontal, point[1] + vertical


def reflect_point(point: Point, axis: str = "x") -> Point:
    """Reflect a point in the x-axis, y-axis, origin, or line ``y=x``."""
    reflections = {
        "x": (point[0], -point[1]),
        "y": (-point[0], point[1]),
        "origin": (-point[0], -point[1]),
        "y=x": (point[1], point[0]),
    }
    if axis not in reflections:
        raise ValueError("axis must be 'x', 'y', 'origin', or 'y=x'")
    return reflections[axis]


def rotate_point(point: Point, angle_degrees: float,
                 center: Point = (0, 0)) -> Point:
    """Rotate a point anticlockwise by an angle about a centre."""
    angle = radians(angle_degrees)
    x, y = point[0] - center[0], point[1] - center[1]
    return (
        center[0] + x * cos(angle) - y * sin(angle),
        center[1] + x * sin(angle) + y * cos(angle),
    )


def enlarge_point(point: Point, scale_factor: float,
                  center: Point = (0, 0)) -> Point:
    """Enlarge or reduce a point by a scale factor about a centre."""
    return (
        center[0] + scale_factor * (point[0] - center[0]),
        center[1] + scale_factor * (point[1] - center[1]),
    )


def transform_graph_point(point: Point, horizontal_scale: float = 1,
                          vertical_scale: float = 1,
                          horizontal_translation: float = 0,
                          vertical_translation: float = 0) -> Point:
    """Map a graph point by stretches/reflections and translations.

    The corresponding transformed function is
    ``g(x) = vertical_scale*f((x-horizontal_translation)/horizontal_scale)
    + vertical_translation``.
    """
    if horizontal_scale == 0:
        raise ValueError("horizontal_scale must not be zero")
    return (
        horizontal_scale * point[0] + horizontal_translation,
        vertical_scale * point[1] + vertical_translation,
    )


def standard_graph_value(name: str, x: float) -> float:
    """Evaluate a common standard graph at ``x``."""
    functions: dict[str, Callable[[float], float]] = {
        "linear": lambda value: value,
        "quadratic": lambda value: value**2,
        "cubic": lambda value: value**3,
        "reciprocal": lambda value: 1 / value,
        "square_root": lambda value: value**0.5,
        "modulus": abs,
        "exponential": lambda value: 2**value,
    }
    if name not in functions:
        raise ValueError("unknown standard graph")
    if name == "reciprocal" and x == 0:
        raise ValueError("the reciprocal graph is undefined at zero")
    if name == "square_root" and x < 0:
        raise ValueError("the square-root graph is undefined for negative x")
    return functions[name](x)


def transformed_graph_value(function: Callable[[float], float], x: float,
                            horizontal_scale: float = 1,
                            vertical_scale: float = 1,
                            horizontal_translation: float = 0,
                            vertical_translation: float = 0) -> float:
    """Evaluate a stretched, reflected, and translated graph at ``x``."""
    if horizontal_scale == 0:
        raise ValueError("horizontal_scale must not be zero")
    original_x = (x - horizontal_translation) / horizontal_scale
    return vertical_scale * function(original_x) + vertical_translation
