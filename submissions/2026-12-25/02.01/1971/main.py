"""Integrate data ingestion and processing using function calls."""

import argparse
from pathlib import Path

from data_module import read_numbers
from processing import show_result


def main() -> None:
    """Read the input file and report errors without a traceback."""
    parser = argparse.ArgumentParser(description="Анализ чисел")
    parser.add_argument(
        "path", nargs="?",
        default=Path(__file__).with_name("numbers.txt"),
    )
    args = parser.parse_args()
    try:
        show_result(read_numbers(args.path))
    except (OSError, ValueError) as error:
        parser.exit(1, f"Ошибка: {error}\n")


if __name__ == "__main__":
    main()
