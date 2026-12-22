"""Small helper functions for cleaning and summarising data."""

from collections.abc import Hashable, Sequence
from statistics import mean, median


def remove_duplicates(items: Sequence[Hashable]) -> list:
    """Return the items without duplicates, keeping their original order."""
    return list(dict.fromkeys(items))


def fill_missing(values: Sequence[float | None], fill: float = 0) -> list[float]:
    """Return a copy of values with every None replaced by fill."""
    return [fill if value is None else value for value in values]


def normalize(values: Sequence[float]) -> list[float]:
    """Scale values to the range 0 to 1.

    Raises:
        ValueError: If values is empty.
    """
    if not values:
        raise ValueError("values must not be empty")
    low, high = min(values), max(values)
    if low == high:
        return [0.0 for _ in values]
    return [(value - low) / (high - low) for value in values]


def summarize(values: Sequence[float]) -> dict[str, float]:
    """Return the count, minimum, maximum, mean and median of values.

    Raises:
        ValueError: If values is empty.
    """
    if not values:
        raise ValueError("values must not be empty")
    return {
        "count": len(values),
        "min": min(values),
        "max": max(values),
        "mean": mean(values),
        "median": median(values),
    }
