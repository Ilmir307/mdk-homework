"""Pure data processing; never modify the caller's collection."""

from math import isfinite
from statistics import fmean


def summarize(values: list[float]) -> dict:
    """Return count, average and sorted values for nonempty finite input."""
    if not values or not all(isfinite(value) for value in values):
        raise ValueError("Нужен непустой набор конечных чисел")
    return {
        "count": len(values),
        "average": fmean(values),
        "sorted": sorted(values),
    }


def show_result(values: list[float]) -> None:
    """Process the input and display the report."""
    result = summarize(values)
    print(f"Количество: {result['count']}")
    print(f"Среднее: {result['average']:g}")
    print("Сортировка:", " ".join(f"{v:g}" for v in result["sorted"]))
