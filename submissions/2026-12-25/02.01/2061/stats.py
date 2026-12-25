"""PEP 8 layout and PEP 257 documentation complement each other."""

from statistics import fmean


def average(values: list[float]) -> float:
    """Return the arithmetic mean of a nonempty sequence."""
    if not values:
        raise ValueError("Sequence must not be empty")
    return fmean(values)


def spread(values: list[float]) -> float:
    """Return the range of a nonempty numeric sequence."""
    if not values:
        raise ValueError("Sequence must not be empty")
    return max(values) - min(values)
