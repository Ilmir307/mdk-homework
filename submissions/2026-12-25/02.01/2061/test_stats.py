"""Check the feature introduced on the development branch."""

import pytest

from stats import average, spread


def test_statistics():
    assert average([2, 4, 6]) == 4
    assert spread([2, 4, 6]) == 4


def test_empty():
    with pytest.raises(ValueError):
        spread([])
