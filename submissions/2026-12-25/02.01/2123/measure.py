"""Measure the supplied module on fresh data sets; output real medians."""

import json
from datetime import date
from statistics import median
from time import perf_counter

from task_manager import TaskManager


def benchmark(size):
    additions, listings = [], []
    for _ in range(5):
        manager = TaskManager()
        start = perf_counter()
        for index in range(size):
            manager.add(str(index), "", date(2027, 1, 1))
        additions.append(perf_counter() - start)
        start = perf_counter()
        result = manager.list_tasks()
        listings.append(perf_counter() - start)
        assert len(result) == size
    return {"n": size, "add_ms": median(additions) * 1000,
            "list_ms": median(listings) * 1000}


if __name__ == "__main__":
    print(json.dumps([benchmark(n) for n in [100, 1000, 10000]], indent=2))
