"""Unit and integration tests of the contracts and CLI."""

import subprocess
import sys
from pathlib import Path

import pytest

from data_module import parse_numbers, read_numbers
from processing import summarize


def test_normal_case():
    values = parse_numbers("3 -1 3 7")
    assert summarize(values) == {
        "count": 4, "average": 3.0, "sorted": [-1.0, 3.0, 3.0, 7.0]
    }
    assert values == [3.0, -1.0, 3.0, 7.0]


@pytest.mark.parametrize("text", ["", "abc", "nan", "inf", "-inf"])
def test_invalid_data(text):
    with pytest.raises(ValueError):
        parse_numbers(text)


def test_file_errors(tmp_path):
    with pytest.raises(FileNotFoundError):
        read_numbers(tmp_path / "missing.txt")
    path = tmp_path / "numbers.txt"
    path.write_text("2 4", encoding="utf-8")
    assert read_numbers(path) == [2.0, 4.0]


def test_cli():
    path = Path(__file__).parent
    result = subprocess.run(
        [sys.executable, "main.py"], input="3 -1 3 7\n",
        capture_output=True, text=True, encoding="utf-8", cwd=path,
    )
    assert result.returncode == 0
    assert "Среднее: 3" in result.stdout


def test_empty_processing():
    with pytest.raises(ValueError):
        summarize([])
