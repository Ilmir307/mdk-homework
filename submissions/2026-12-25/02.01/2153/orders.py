"""A small transactional order store used by the user guide and tests."""

import sqlite3
from decimal import Decimal, InvalidOperation


def to_cents(text: str) -> int:
    """Accept positive prices with at most two decimal places."""
    try:
        price = Decimal(text)
    except InvalidOperation as error:
        raise ValueError("Некорректная цена") from error
    if (not price.is_finite() or price <= 0
            or price > Decimal("10000000000")):
        raise ValueError("Цена должна быть положительной и не превышать лимит")
    if price * 100 != int(price * 100):
        raise ValueError("Цена должна иметь не более двух десятичных знаков")
    cents = int(price * 100)
    if cents > 10**12:
        raise ValueError("Цена превышает допустимый предел")
    return cents


class OrderStore:
    """SQLite persistence with explicit transitions and idempotent creation."""

    def __init__(self, path="orders.sqlite3"):
        self.db = sqlite3.connect(path)
        self.db.execute("PRAGMA foreign_keys=ON")
        self.db.executescript("""
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY,
                request_key TEXT NOT NULL UNIQUE,
                customer TEXT NOT NULL,
                quantity INTEGER NOT NULL CHECK(quantity > 0),
                price_cents INTEGER NOT NULL CHECK(price_cents > 0),
                status TEXT NOT NULL DEFAULT 'NEW'
                    CHECK(status IN ('NEW','CONFIRMED','CANCELLED'))
            );
        """)

    def close(self):
        self.db.close()

    def create(
        self, key: str, customer: str, quantity: int, price: str,
    ) -> int:
        """Store one order; idempotent repeats must match the old payload."""
        if not isinstance(key, str) or not key.strip():
            raise ValueError("Нужен ключ запроса")
        if not isinstance(customer, str) or not customer.strip():
            raise ValueError("Укажите клиента")
        if isinstance(quantity, bool) or not isinstance(quantity, int):
            raise TypeError("Количество должно быть целым")
        if not 1 <= quantity <= 1000000:
            raise ValueError("Количество вне диапазона 1..1000000")
        cents = to_cents(price)
        payload = (customer.strip(), quantity, cents)
        with self.db:
            existing = self.db.execute(
                "SELECT id,customer,quantity,price_cents FROM orders "
                "WHERE request_key=?", (key,),
            ).fetchone()
            if existing:
                if existing[1:] != payload:
                    raise ValueError("Ключ уже связан с другими данными")
                return existing[0]
            cursor = self.db.execute(
                "INSERT INTO orders "
                "(request_key,customer,quantity,price_cents) "
                "VALUES(?,?,?,?)", (key, *payload),
            )
            return cursor.lastrowid

    def transition(self, order_id: int, status: str) -> None:
        """Only NEW -> CONFIRMED/CANCELLED and CONFIRMED -> CANCELLED."""
        allowed = {"NEW": {"CONFIRMED", "CANCELLED"},
                   "CONFIRMED": {"CANCELLED"}, "CANCELLED": set()}
        with self.db:
            row = self.db.execute(
                "SELECT status FROM orders WHERE id=?", (order_id,),
            ).fetchone()
            if row is None:
                raise KeyError(order_id)
            if status not in allowed[row[0]]:
                raise ValueError("Недопустимый переход статуса")
            self.db.execute(
                "UPDATE orders SET status=? WHERE id=?", (status, order_id),
            )

    def list_orders(self) -> list:
        """Return deterministic rows: id, customer, quantity, price, status."""
        return self.db.execute(
            "SELECT id,customer,quantity,price_cents,status "
            "FROM orders ORDER BY id"
        ).fetchall()

    def confirmed_total(self) -> int:
        """Return the confirmed sales total in integer cents."""
        rows = self.db.execute(
            "SELECT quantity,price_cents FROM orders "
            "WHERE status='CONFIRMED'"
        )
        return sum(quantity * cents for quantity, cents in rows)
