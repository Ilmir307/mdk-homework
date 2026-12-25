"""Check form model and persistence without opening a user window."""

import json
import tkinter as tk

import pytest

from profile_app import ProfileApp, save_profile, validate_profile


@pytest.mark.parametrize("name, age", [
    ("", "1"), ("A", "-1"), ("A", "131"), ("A", "abc"),
])
def test_invalid(name, age):
    with pytest.raises(ValueError):
        validate_profile(name, age)


def test_roundtrip(tmp_path):
    path = tmp_path / "profile.json"
    profile = validate_profile(" Ильмир ", "18")
    save_profile(profile, path)
    assert json.loads(path.read_text(encoding="utf-8")) == profile


def test_widgets():
    root = tk.Tk()
    root.withdraw()
    try:
        app = ProfileApp(root)
        app.name.set("Ильмир")
        app.age.set("18")
        app.show()
        assert app.output.get() == "Привет, Ильмир! Возраст: 18"
    finally:
        root.destroy()
