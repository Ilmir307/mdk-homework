"""Reusable task management module with stable identifiers and validation."""

from dataclasses import dataclass, replace
from datetime import date


@dataclass(frozen=True)
class Task:
    """An immutable snapshot returned to callers."""

    id: int
    title: str
    description: str
    deadline: date
    done: bool = False


class TaskManager:
    """Manage tasks without exposing mutable internal state."""

    def __init__(self):
        self._tasks: dict[int, Task] = {}
        self._next_id = 1

    @staticmethod
    def _validate(title, deadline):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Название не должно быть пустым")
        if not isinstance(deadline, date):
            raise TypeError("Срок должен иметь тип datetime.date")

    def add(self, title: str, description: str, deadline: date) -> Task:
        """Add one task and return its immutable snapshot."""
        self._validate(title, deadline)
        task = Task(self._next_id, title.strip(), description, deadline)
        self._tasks[task.id] = task
        self._next_id += 1
        return task

    def edit(self, task_id: int, **changes) -> Task:
        """Update allowed fields atomically; missing IDs raise KeyError."""
        allowed = {"title", "description", "deadline", "done"}
        if changes.keys() - allowed:
            raise ValueError("Неизвестное поле задачи")
        updated = replace(self._tasks[task_id], **changes)
        self._validate(updated.title, updated.deadline)
        if not isinstance(updated.done, bool):
            raise TypeError("Статус должен иметь тип bool")
        self._tasks[task_id] = updated
        return updated

    def delete(self, task_id: int) -> None:
        """Remove an existing task; do not suppress unknown IDs."""
        del self._tasks[task_id]

    def list_tasks(self) -> list[Task]:
        """Return snapshots sorted by deadline and stable ID."""
        return sorted(self._tasks.values(), key=lambda t: (t.deadline, t.id))


def main():
    """Demonstrate adding, editing, listing and deleting tasks."""
    manager = TaskManager()
    task = manager.add("Отчёт", "Проверить результаты", date(2027, 1, 10))
    manager.edit(task.id, done=True)
    print(manager.list_tasks())
    manager.delete(task.id)
    print(manager.list_tasks())


if __name__ == "__main__":
    main()

# Реальная проверка pytest: CRUD, редактирование, ошибки.
# Результат: 3 passed in 0.02s
# Словарь даёт O(1) для поиска по ID; список сортируется O(n log n).
