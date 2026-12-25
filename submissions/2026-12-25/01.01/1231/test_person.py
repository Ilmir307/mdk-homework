"""Verify exact printed messages and reject invalid data."""

import pytest

from person import Person


def test_output(capsys):
    person = Person("Ильмир", 18)
    person.greet()
    person.get_info()
    assert capsys.readouterr().out == (
        "Привет, Ильмир!\nИмя: Ильмир, Возраст: 18\n"
    )


@pytest.mark.parametrize("name, age", [
    ("", 18), ("A", -1), ("A", True), ("A", 1.5),
])
def test_invalid(name, age):
    with pytest.raises(ValueError):
        Person(name, age)
