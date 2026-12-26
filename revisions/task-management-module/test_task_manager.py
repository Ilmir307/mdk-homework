"""Проверки всех операций, границ и сохранения состояния при ошибке."""

from dataclasses import FrozenInstanceError
from datetime import date, datetime

import pytest

from task_manager import TaskManager


def test_crud():
    manager = TaskManager()
    first = manager.add("A", "Описание", date(2027, 1, 2))
    second = manager.add("B", "", date(2027, 1, 1))
    assert manager.list_tasks() == [second, first]
    changed = manager.edit(first.id, title=" C ", done=True)
    assert changed.title == "C" and changed.done
    assert first.title == "A" and not first.done
    manager.delete(first.id)
    assert manager.list_tasks() == [second]
    third = manager.add("D", "", date(2027, 1, 3))
    assert third.id > second.id


@pytest.mark.parametrize("changes", [
    {"title": ""}, {"description": None}, {"done": 1},
    {"deadline": "2027-01-01"}, {"deadline": datetime(2027, 1, 1)},
    {"id": 999},
])
def test_failed_edit_keeps_original(changes):
    manager = TaskManager()
    task = manager.add("A", "", date(2027, 1, 1))
    with pytest.raises((ValueError, TypeError)):
        manager.edit(task.id, **changes)
    assert manager.list_tasks() == [task]


def test_snapshots_and_missing_ids():
    manager = TaskManager()
    task = manager.add("A", "", date(2027, 1, 1))
    with pytest.raises(FrozenInstanceError):
        task.title = "Broken"
    result = manager.list_tasks()
    result.clear()
    assert len(manager.list_tasks()) == 1
    with pytest.raises(KeyError):
        manager.edit(999, title="X")
    with pytest.raises(KeyError):
        manager.delete(999)


def test_failed_add_does_not_consume_id():
    manager = TaskManager()
    with pytest.raises(ValueError):
        manager.add(" ", "", date.today())
    assert manager.add("A", "", date.today()).id == 1
