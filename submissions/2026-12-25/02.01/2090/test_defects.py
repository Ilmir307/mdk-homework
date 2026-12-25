"""Confirm the original discrepancy and the corrected integer contract."""

from pathlib import Path

import pytest

from fixed import example_function
from original import example_function as original


@pytest.mark.parametrize("value, expected", [
    (0, 0), (5, 2), (10, 5), (11, 22), (-3, -2),
])
def test_fixed(value, expected):
    assert example_function(value) == expected


def test_reproduction():
    assert original(5) == 2.5
    assert example_function(5) == 2


def test_type():
    with pytest.raises(TypeError):
        example_function("5")


def test_syntax_classification():
    text = Path(__file__).with_name("syntax_example.txt").read_text()
    with pytest.raises(SyntaxError):
        compile(text, "syntax_example", "exec")
