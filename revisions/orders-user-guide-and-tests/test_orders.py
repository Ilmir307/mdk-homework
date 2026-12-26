"""Acceptance checks for the delivered demonstration product."""

import pytest

from orders import OrderStore, to_cents


@pytest.fixture
def store(tmp_path):
    instance = OrderStore(tmp_path / "orders.sqlite3")
    yield instance
    instance.close()


def test_create_and_total(store):
    order_id = store.create("r1", "Иван", 2, "125.50")
    assert len(store.list_orders()) == 1
    assert store.confirmed_total() == 0
    store.transition(order_id, "CONFIRMED")
    assert store.confirmed_total() == 25100
    store.transition(order_id, "CANCELLED")
    assert store.confirmed_total() == 0


def test_idempotent_repeat(store):
    first = store.create("r1", "Иван", 2, "125.50")
    assert store.create("r1", "Иван", 2, "125.50") == first
    assert len(store.list_orders()) == 1
    with pytest.raises(ValueError):
        store.create("r1", "Иван", 3, "125.50")


@pytest.mark.parametrize("price", [
    "-1", "0", "nan", "inf", "1.001", "abc", "10000000001", "1E10000",
])
def test_bad_price(price):
    with pytest.raises(ValueError):
        to_cents(price)


@pytest.mark.parametrize("quantity", [0, -1, 1000001])
def test_bad_quantity(store, quantity):
    with pytest.raises(ValueError):
        store.create("r1", "Иван", quantity, "10")
    assert store.list_orders() == []


def test_empty_customer(store):
    with pytest.raises(ValueError):
        store.create("r1", " ", 1, "10")


def test_status_and_missing(store):
    with pytest.raises(KeyError):
        store.transition(999, "CONFIRMED")
    order_id = store.create("r1", "Иван", 1, "10")
    store.transition(order_id, "CANCELLED")
    with pytest.raises(ValueError):
        store.transition(order_id, "CONFIRMED")


def test_persistence(tmp_path):
    path = tmp_path / "persist.sqlite3"
    first = OrderStore(path)
    first.create("r1", "Клиент", 1, "10.10")
    first.close()
    second = OrderStore(path)
    try:
        assert second.list_orders()[0][3] == 1010
    finally:
        second.close()


def test_parameterized_storage(store):
    text = "Robert'); DROP TABLE orders;--"
    store.create("safe", text, 1, "10")
    assert store.list_orders()[0][1] == text


def test_large_exact_total(store):
    for index in range(10):
        order_id = store.create(str(index), "Клиент", 1000000, "10000000000")
        store.transition(order_id, "CONFIRMED")
    assert store.confirmed_total() == 10**19
