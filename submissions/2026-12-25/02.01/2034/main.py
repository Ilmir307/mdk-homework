"""Compose keyboard input and processing through explicit interfaces."""

from data_module import parse_numbers
from processing import show_result


def main() -> None:
    """Perform one user operation with boundary error handling."""
    try:
        values = parse_numbers(input("Введите числа через пробел: "))
        show_result(values)
    except (ValueError, EOFError) as error:
        print(f"Ошибка ввода: {error}")
        raise SystemExit(1) from error


if __name__ == "__main__":
    main()
