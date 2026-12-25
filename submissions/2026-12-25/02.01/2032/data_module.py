"""Read finite numbers from a UTF-8 text file without side effects."""

from math import isfinite
from pathlib import Path


def parse_numbers(text: str) -> list[float]:
    """Parse whitespace-separated numbers; an empty input is an error."""
    values = [float(token) for token in text.split()]
    if not values:
        raise ValueError("Нет чисел")
    if not all(isfinite(value) for value in values):
        raise ValueError("Разрешены только конечные числа")
    return values


def read_numbers(path: str | Path) -> list[float]:
    """Read a file; propagate I/O errors to the CLI boundary."""
    return parse_numbers(Path(path).read_text(encoding="utf-8"))
