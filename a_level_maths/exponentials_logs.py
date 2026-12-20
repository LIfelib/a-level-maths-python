"""Exponential growth and logarithms."""

from __future__ import annotations

from math import log


def compound_growth(principal: float, annual_rate_percent: float,
                    years: float, compounds_per_year: int = 1) -> float:
    """Calculate A = P(1 + r/n)^(nt), with r entered as a percentage."""
    if principal < 0:
        raise ValueError("principal must not be negative")
    if annual_rate_percent <= -100:
        raise ValueError("annual rate must be greater than -100 percent")
    if years < 0:
        raise ValueError("years must not be negative")
    if not isinstance(compounds_per_year, int) or isinstance(compounds_per_year, bool) or compounds_per_year < 1:
        raise ValueError("compounds_per_year must be a positive integer")
    rate = annual_rate_percent / 100
    return principal * (1 + rate / compounds_per_year) ** (compounds_per_year * years)


def logarithm(value: float, base: float) -> float:
    """Calculate log_base(value), requiring value > 0 and base > 0, base != 1."""
    if value <= 0:
        raise ValueError("logarithm value must be positive")
    if base <= 0 or base == 1:
        raise ValueError("logarithm base must be positive and not equal to 1")
    return log(value, base)
