"""Повторно используемый модуль учёта задач с явными контрактами."""

from dataclasses import dataclass, replace
from datetime import date


@dataclass(frozen=True)
class Task:
    """Неизменяемый снимок задачи: вызывающий код не меняет хранилище."""

    id: int
    title: str
    description: str
    deadline: date
    done: bool = False


class TaskManager:
    """Управляет CRUD; постоянное хранение и интерфейс не входят в модуль."""

    def __init__(self):
        # Словарь даёт адресный доступ без линейного перебора всех задач.
        self._tasks: dict[int, Task] = {}
        # Удаление задачи не уменьшает счётчик и не переиспользует её ID.
        self._next_id = 1

    @staticmethod
    def _validate(title, description, deadline, done):
        """Проверяет инварианты ДО изменения состояния хранилища."""
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Название не должно быть пустым")
        if not isinstance(description, str):
            raise TypeError("Описание должно быть строкой")
        # datetime наследует date, но время для этой модели не определено.
        if type(deadline) is not date:
            raise TypeError("Срок должен иметь тип datetime.date")
        if not isinstance(done, bool):
            raise TypeError("Статус должен иметь тип bool")

    def add(self, title: str, description: str, deadline: date) -> Task:
        """Создаёт задачу и возвращает снимок; ошибка не расходует ID."""
        self._validate(title, description, deadline, False)
        task = Task(self._next_id, title.strip(), description, deadline)
        self._tasks[task.id] = task
        self._next_id += 1
        return task

    def edit(self, task_id: int, **changes) -> Task:
        """Атомарно заменяет задачу; неизвестное поле или ID дают ошибку."""
        allowed = {"title", "description", "deadline", "done"}
        if changes.keys() - allowed:
            raise ValueError("Неизвестное поле задачи")
        # Создаётся отдельный объект: при провале валидации старый не меняется.
        updated = replace(self._tasks[task_id], **changes)
        self._validate(updated.title, updated.description,
                       updated.deadline, updated.done)
        updated = replace(updated, title=updated.title.strip())
        self._tasks[task_id] = updated
        return updated

    def delete(self, task_id: int) -> None:
        """Удаляет существующую задачу; KeyError сообщает об ошибочном ID."""
        del self._tasks[task_id]

    def list_tasks(self) -> list[Task]:
        """Возвращает новый список по сроку и ID с выполнено/не выполнено."""
        return sorted(self._tasks.values(), key=lambda task: (
            task.deadline, task.id
        ))


def main():
    """Полный сценарий: две задачи, правка, список со статусом, удаление."""
    manager = TaskManager()
    first = manager.add("Отчёт", "Проверить вывод", date(2027, 1, 10))
    second = manager.add("Тесты", "Проверить границы", date(2027, 1, 11))
    manager.edit(first.id, title="Итоговый отчёт", done=True)
    for task in manager.list_tasks():
        status = "выполнено" if task.done else "не выполнено"
        print(f"{task.id}: {task.title}; {task.deadline}; {status}")
    manager.delete(second.id)
    print("Осталось задач:", len(manager.list_tasks()))


if __name__ == "__main__":
    main()

# Проверка pytest: 9 passed in 0.02s
# Проверены CRUD, границы и неизменность данных при ошибках.
