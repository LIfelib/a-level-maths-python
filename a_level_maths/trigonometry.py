"""Triangle trigonometry using degrees for angles."""

from __future__ import annotations

from math import cos, radians, sin, sqrt


def _check_angle(angle_degrees: float) -> None:
    if not 0 < angle_degrees < 180:
        raise ValueError("a triangle angle must be between 0 and 180 degrees")


def sine_rule_side(known_side: float, known_angle_degrees: float,
                   target_angle_degrees: float) -> float:
    """Find a side using a/sin(A) = b/sin(B)."""
    _check_angle(known_angle_degrees)
    _check_angle(target_angle_degrees)
    if known_angle_degrees + target_angle_degrees >= 180:
        raise ValueError("the two angles must sum to less than 180 degrees")
    if known_side <= 0:
        raise ValueError("side lengths must be positive")
    return known_side * sin(radians(target_angle_degrees)) / sin(
        radians(known_angle_degrees)
    )


def cosine_rule_side(first_side: float, second_side: float,
                     included_angle_degrees: float) -> float:
    """Find the third side using c^2 = a^2 + b^2 - 2ab cos(C)."""
    _check_angle(included_angle_degrees)
    if first_side <= 0 or second_side <= 0:
        raise ValueError("side lengths must be positive")
    squared = (
        first_side**2
        + second_side**2
        - 2 * first_side * second_side * cos(radians(included_angle_degrees))
    )
    return sqrt(max(0.0, squared))
