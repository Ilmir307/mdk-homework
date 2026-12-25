"""Iterative factorial with a documented input contract."""


def factorial(number: int) -> int:
    """Return n! for a nonnegative integer; reject bool and nonintegers."""
    if isinstance(number, bool) or not isinstance(number, int):
        raise TypeError("Expected an integer")
    if number < 0:
        raise ValueError("Expected a nonnegative integer")
    result = 1
    for factor in range(2, number + 1):
        result *= factor
    return result


def main() -> None:
    """Read one number and display the result or a helpful error."""
    try:
        number = int(input("Введите целое неотрицательное число: "))
        print(f"{number}! = {factorial(number)}")
    except (ValueError, EOFError) as error:
        print(f"Ошибка ввода: {error}")


if __name__ == "__main__":
    main()

# Complexity: O(n) multiplications, O(1) local variables.
