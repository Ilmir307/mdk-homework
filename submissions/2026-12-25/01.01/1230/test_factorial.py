"""Boundary and type checks for the factorial contract."""

import math

import pytest

from factorial import factorial


@pytest.mark.parametrize("number", [0, 1, 2, 5, 10, 100])
def test_valid(number):
    assert factorial(number) == math.factorial(number)


def test_negative():
    with pytest.raises(ValueError):
        factorial(-1)


@pytest.mark.parametrize("number", [1.5, "5", True, None])
def test_invalid_type(number):
    with pytest.raises(TypeError):
        factorial(number)
