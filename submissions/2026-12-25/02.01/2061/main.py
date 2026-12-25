"""Compose documented, type-annotated utility functions."""

from factorial import factorial
from stats import average


def main() -> None:
    """Demonstrate the module APIs."""
    print("5! =", factorial(5))
    print("Среднее =", average([2, 4, 6]))


if __name__ == "__main__":
    main()
