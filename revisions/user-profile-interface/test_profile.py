"""Check form model and persistence without opening a user window."""

import json
import tkinter as tk

import pytest

from profile_app import ProfileApp, save_profile, validate_profile


@pytest.fixture(scope="module")
def gui_root():
    root = tk.Tk()
    root.withdraw()
    yield root
    root.destroy()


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


def test_widgets(gui_root):
    root = gui_root
    try:
        app = ProfileApp(root)
        app.name.set("Ильмир")
        app.age.set("18")
        app.show()
        assert app.output.get() == "Привет, Ильмир! Возраст: 18"
    finally:
        for child in root.winfo_children():
            child.destroy()


@pytest.mark.parametrize("age", ["0", "130"])
def test_age_boundaries(age):
    assert validate_profile("Анна", age)["age"] == int(age)


def test_input_types():
    with pytest.raises(ValueError):
        validate_profile(None, "18")
    with pytest.raises(ValueError):
        validate_profile("Анна", None)


def test_ui_save_load(tmp_path, monkeypatch, gui_root):
    import profile_app
    monkeypatch.setattr(profile_app, "DATA_FILE", tmp_path / "profile.json")
    root = gui_root
    try:
        app = ProfileApp(root)
        app.name.set("Анна")
        app.age.set("18")
        app.save()
        assert app.output.get() == "Данные сохранены"
        app.name.set("")
        app.age.set("")
        app.load()
        assert app.output.get() == "Привет, Анна! Возраст: 18"
    finally:
        for child in root.winfo_children():
            child.destroy()


@pytest.mark.parametrize("content", [
    "broken", "[]", "null", '{"name":"A","age":true}',
    '{"name":"A","age":"18"}', '{"age":18}',
])
def test_bad_load_preserves_form(
    content, tmp_path, monkeypatch, gui_root,
):
    import profile_app
    path = tmp_path / "profile.json"
    path.write_text(content, encoding="utf-8")
    monkeypatch.setattr(profile_app, "DATA_FILE", path)
    errors = []
    monkeypatch.setattr(profile_app.messagebox, "showerror",
                        lambda title, message: errors.append(message))
    root = gui_root
    try:
        app = ProfileApp(root)
        app.name.set("Прежнее имя")
        app.age.set("30")
        app.load()
        assert errors
        assert app.name.get() == "Прежнее имя" and app.age.get() == "30"
    finally:
        for child in root.winfo_children():
            child.destroy()
