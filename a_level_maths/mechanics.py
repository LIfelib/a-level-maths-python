"""Constant-acceleration mechanics (SUVAT) equations."""

from __future__ import annotations

from math import sqrt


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


def acceleration_from_velocities(initial_velocity: float, final_velocity: float,
                                 time: float) -> float:
    """Calculate ``a = (v-u)/t`` for positive elapsed time."""
    if time <= 0:
        raise ValueError("time must be positive")
    return (final_velocity - initial_velocity) / time


def time_from_velocities(initial_velocity: float, final_velocity: float,
                         acceleration: float) -> float:
    """Calculate ``t = (v-u)/a`` when acceleration is non-zero."""
    if acceleration == 0:
        raise ValueError("acceleration must be non-zero")
    time = (final_velocity - initial_velocity) / acceleration
    if time < 0:
        raise ValueError("the given velocities and acceleration imply negative time")
    return time


def acceleration_from_displacement(initial_velocity: float, displacement: float,
                                   time: float) -> float:
    """Calculate acceleration from ``s = ut + at^2/2`` for positive time."""
    if time <= 0:
        raise ValueError("time must be positive")
    return 2 * (displacement - initial_velocity * time) / time**2


def final_velocity_from_displacement(initial_velocity: float, acceleration: float,
                                     displacement: float) -> tuple[float, ...]:
    """Return real solutions to ``v^2 = u^2 + 2as`` in ascending order."""
    squared_velocity = initial_velocity**2 + 2 * acceleration * displacement
    if squared_velocity < 0:
        raise ValueError("the given values do not produce a real final velocity")
    speed = sqrt(squared_velocity)
    if speed == 0:
        return (0.0,)
    return (-speed, speed)


def segment_gradients(points: tuple[tuple[float, float], ...]) -> tuple[float, ...]:
    """Return gradients between consecutive ``(time, quantity)`` graph points."""
    if len(points) < 2:
        raise ValueError("at least two graph points are required")
    gradients = []
    for (time1, value1), (time2, value2) in zip(points, points[1:]):
        if time2 <= time1:
            raise ValueError("graph times must be strictly increasing")
        gradients.append((value2 - value1) / (time2 - time1))
    return tuple(gradients)


def area_under_graph(points: tuple[tuple[float, float], ...],
                     absolute: bool = False) -> float:
    """Integrate a piecewise-linear graph given ``(time, value)`` points."""
    if len(points) < 2:
        raise ValueError("at least two graph points are required")
    area = 0.0
    for (time1, value1), (time2, value2) in zip(points, points[1:]):
        if time2 <= time1:
            raise ValueError("graph times must be strictly increasing")
        width = time2 - time1
        if absolute and value1 * value2 < 0:
            zero_time = time1 + width * abs(value1) / (abs(value1) + abs(value2))
            area += abs(value1) * (zero_time - time1) / 2
            area += abs(value2) * (time2 - zero_time) / 2
        else:
            trapezoid = (value1 + value2) * width / 2
            area += abs(trapezoid) if absolute else trapezoid
    return area


def travel_graph_totals(velocity_time_points: tuple[tuple[float, float], ...]
                        ) -> tuple[float, float]:
    """Return ``(displacement, distance)`` from piecewise-linear velocity data."""
    return (
        area_under_graph(velocity_time_points),
        area_under_graph(velocity_time_points, absolute=True),
    )
