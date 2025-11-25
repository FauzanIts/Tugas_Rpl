"""Simple math utilities used in TBP CI demo."""

from __future__ import annotations


def add(a: float, b: float) -> float:
    """Return the sum of two numbers."""
    return a + b


def average(numbers: list[float]) -> float:
    """Return the average of a non-empty list of numbers."""
    if not numbers:
        raise ValueError("List of numbers must not be empty")
    return sum(numbers) / len(numbers)
