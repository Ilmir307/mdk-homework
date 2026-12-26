"""Медиана пяти прогонов: построение хранилища и получение списка."""

import json
from datetime import date
from statistics import median
from time import perf_counter

from task_manager import TaskManager


def measure(size):
    inserts, listings = [], []
    for _ in range(5):
        manager = TaskManager()
        start = perf_counter()
        for index in range(size):
            manager.add(str(index), "", date(2027, 1, 1))
        inserts.append((perf_counter() - start) * 1000)
        start = perf_counter()
        assert len(manager.list_tasks()) == size
        listings.append((perf_counter() - start) * 1000)
    return [size, median(inserts), median(listings)]


if __name__ == "__main__":
    print(json.dumps([measure(n) for n in [100, 1000, 10000]]))
