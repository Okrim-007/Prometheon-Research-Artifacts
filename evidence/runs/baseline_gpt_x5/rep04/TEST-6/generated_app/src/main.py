import sqlite3
import sys

DB_PATH = 'expenses.db'

CREATE_TABLE_SQL = '''
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    description TEXT NOT NULL,
    amount REAL NOT NULL CHECK(amount >= 0),
    category TEXT NOT NULL,
    date TEXT NOT NULL
);
'''


def init_db(conn: sqlite3.Connection) -> None:
    conn.execute(CREATE_TABLE_SQL)
    conn.commit()


def add_expense(conn: sqlite3.Connection, description: str, amount: float, category: str, date: str) -> None:
    conn.execute(
        'INSERT INTO expenses (description, amount, category, date) VALUES (?, ?, ?, ?)',
        (description, amount, category, date)
    )
    conn.commit()


def list_expenses(conn: sqlite3.Connection) -> None:
    cursor = conn.execute('SELECT id, description, amount, category, date FROM expenses ORDER BY date DESC')
    print(f"{'ID':<4} {'Date':<10} {'Category':<15} {'Amount':>10}  Description")
    print('-' * 60)
    for row in cursor:
        print(f"{row[0]:<4} {row[4]:<10} {row[3]:<15} {row[2]:>10.2f}  {row[1]}")


def summary_total(conn: sqlite3.Connection) -> None:
    cursor = conn.execute('SELECT SUM(amount) FROM expenses')
    total = cursor.fetchone()[0]
    total = total if total is not None else 0.0
    print(f"Total expenses: ${total:.2f}")


def summary_by_category(conn: sqlite3.Connection) -> None:
    cursor = conn.execute('SELECT category, SUM(amount) FROM expenses GROUP BY category ORDER BY SUM(amount) DESC')
    print(f"{'Category':<15} {'Total Amount':>12}")
    print('-' * 30)
    for category, total in cursor:
        print(f"{category:<15} ${total:>11.2f}")


def print_help() -> None:
    print("""
Expense Tracker Commands:
  add <description> <amount> <category> <date YYYY-MM-DD>  - Add a new expense
  list                                                  - List all expenses
  total                                                 - Show total expenses
  summary                                               - Show expenses summary by category
  help                                                  - Show this help message
  exit                                                  - Exit the application
""")


def main() -> None:
    conn = sqlite3.connect(DB_PATH)
    init_db(conn)

    print("Welcome to Expense Tracker!")
    print_help()

    while True:
        try:
            command = input('> ').strip()
        except EOFError:
            print()
            break

        if not command:
            continue

        parts = command.split(maxsplit=1)
        cmd = parts[0].lower()

        if cmd == 'add':
            if len(parts) < 2:
                print("Error: 'add' command requires arguments.")
                continue
            args = parts[1].split(maxsplit=3)
            if len(args) != 4:
                print("Error: 'add' requires 4 arguments: description amount category date")
                continue
            description, amount_str, category, date = args
            try:
                amount = float(amount_str)
                if amount < 0:
                    raise ValueError
            except ValueError:
                print("Error: amount must be a non-negative number.")
                continue
            # Basic date format check YYYY-MM-DD
            if len(date) != 10 or date[4] != '-' or date[7] != '-':
                print("Error: date must be in YYYY-MM-DD format.")
                continue
            try:
                add_expense(conn, description, amount, category, date)
                print("Expense added.")
            except Exception as e:
                print(f"Error adding expense: {e}")

        elif cmd == 'list':
            list_expenses(conn)

        elif cmd == 'total':
            summary_total(conn)

        elif cmd == 'summary':
            summary_by_category(conn)

        elif cmd == 'help':
            print_help()

        elif cmd == 'exit':
            break

        else:
            print(f"Unknown command: {cmd}. Type 'help' for commands.")

    conn.close()
    print("Goodbye!")


if __name__ == '__main__':
    main()
