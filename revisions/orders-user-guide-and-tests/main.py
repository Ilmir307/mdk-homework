"""A CLI for the documented single-line order application."""

import argparse
from decimal import Decimal

from orders import OrderStore


def main():
    parser = argparse.ArgumentParser(description="Учёт заказов")
    parser.add_argument("--database", default="orders.sqlite3")
    commands = parser.add_subparsers(dest="command", required=True)
    create = commands.add_parser("create")
    create.add_argument("key")
    create.add_argument("customer")
    create.add_argument("quantity", type=int)
    create.add_argument("price")
    status = commands.add_parser("status")
    status.add_argument("order_id", type=int)
    status.add_argument("value", choices=["CONFIRMED", "CANCELLED"])
    commands.add_parser("list")
    commands.add_parser("total")
    args = parser.parse_args()
    store = OrderStore(args.database)
    try:
        if args.command == "create":
            print("ID:", store.create(
                args.key, args.customer, args.quantity, args.price
            ))
        elif args.command == "status":
            store.transition(args.order_id, args.value)
            print("Статус изменён")
        elif args.command == "list":
            for row in store.list_orders():
                print(*row, sep=" | ")
        else:
            total = Decimal(store.confirmed_total()) / Decimal(100)
            print(f"Сумма: {total:.2f} RUB")
    except (ValueError, TypeError, KeyError) as error:
        parser.exit(1, f"Ошибка: {error}\n")
    finally:
        store.close()


if __name__ == "__main__":
    main()
