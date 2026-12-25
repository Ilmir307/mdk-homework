"""CRUD, validation, stable IDs and transactional update tests."""

from datetime import date

import pytest

from task_manager import TaskManager


def test_crud():
    manager = TaskManager()
    first = manager.add("A", "Описание", date(2027, 1, 1))
    second = manager.add("B", "", date(2027, 1, 2))
    assert manager.edit(first.id, title="C", done=True).done
    manager.delete(first.id)
    assert manager.list_tasks() == [second]
    third = manager.add("D", "", date(2027, 1, 3))
    assert third.id > second.id


def test_invalid_changes_are_atomic():
    manager = TaskManager()
    task = manager.add("A", "", date(2027, 1, 1))
    with pytest.raises(ValueError):
        manager.edit(task.id, title="")
    assert manager.list_tasks()[0] == task
    with pytest.raises(ValueError):
        manager.edit(task.id, id=999)


def test_missing_and_invalid():
    manager = TaskManager()
    with pytest.raises(KeyError):
        manager.delete(100)
    with pytest.raises(ValueError):
        manager.add(" ", "", date.today())
    with pytest.raises(TypeError):
        manager.add("A", "", "2027-01-01")
