"""Prove behavioral equivalence over the supported addition examples."""

import pytest

from fixed import calculate_sum
from original import calculate_sum as original


@pytest.mark.parametrize("a, b", [
    (1, 2), (-3, 3), (1.5, 2.25), ("a", "b"), ([1], [2]),
])
def test_equivalence(a, b):
    assert calculate_sum(a, b) == original(a, b)


def test_unsupported():
    with pytest.raises(TypeError):
        calculate_sum(1, "2")
