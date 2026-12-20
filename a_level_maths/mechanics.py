"""Constant-acceleration mechanics (SUVAT) equations."""

from __future__ import annotations


def displacement_from_velocity(initial_velocity: float, final_velocity: float,
                               time: float) -> float:
    """Calculate s = (u + v)t/2 for constant acceleration."""
    if time < 0:
        raise ValueError("time must not be negative")
    return (initial_velocity + final_velocity) * time / 2


def final_velocity(initial_velocity: float, acceleration: float,
                   time: float) -> float:
    """Calculate v = u + at."""
    if time < 0:
        raise ValueError("time must not be negative")
    return initial_velocity + acceleration * time


def displacement_from_acceleration(initial_velocity: float, acceleration: float,
                                   time: float) -> float:
    """Calculate s = ut + at^2/2."""
    if time < 0:
        raise ValueError("time must not be negative")
    return initial_velocity * time + acceleration * time**2 / 2
