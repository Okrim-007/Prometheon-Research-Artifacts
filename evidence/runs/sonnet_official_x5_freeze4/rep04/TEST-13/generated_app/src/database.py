import sqlite3
from contextlib import contextmanager
from datetime import datetime
from typing import Optional
from src.models import Transaction, ValidationError, AuditEntry


class Database:
    def __init__(self, db_path: str = "compliance.db"):
        self.db_path = db_path
        self._initialize_schema()

    @contextmanager
    def _get_connection(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def _initialize_schema(self):
        with self._get_connection() as conn:
            cursor = conn.cursor()
            
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS transactions (
                    transaction_id TEXT PRIMARY KEY,
                    timestamp TEXT NOT NULL,
                    amount REAL NOT NULL,
                    currency TEXT NOT NULL,
                    account_id TEXT NOT NULL,
                    transaction_type TEXT NOT NULL,
                    description TEXT
                )
            """)
            
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS validation_errors (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    transaction_id TEXT NOT NULL,
                    error_type TEXT NOT NULL,
                    error_message TEXT NOT NULL,
                    timestamp TEXT NOT NULL
                )
            """)
            
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS audit_entries (
                    entry_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT NOT NULL,
                    operation TEXT NOT NULL,
                    details TEXT NOT NULL,
                    user TEXT NOT NULL
                )
            """)

    def insert_transaction(self, transaction: Transaction):
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO transactions (transaction_id, timestamp, amount, currency, account_id, transaction_type, description)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                transaction.transaction_id,
                transaction.timestamp.isoformat(),
                transaction.amount,
                transaction.currency,
                transaction.account_id,
                transaction.transaction_type,
                transaction.description
            ))

    def insert_validation_error(self, error: ValidationError):
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO validation_errors (transaction_id, error_type, error_message, timestamp)
                VALUES (?, ?, ?, ?)
            """, (
                error.transaction_id,
                error.error_type,
                error.error_message,
                error.timestamp.isoformat()
            ))

    def insert_audit_entry(self, entry: AuditEntry):
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO audit_entries (timestamp, operation, details, user)
                VALUES (?, ?, ?, ?)
            """, (
                entry.timestamp.isoformat(),
                entry.operation,
                entry.details,
                entry.user
            ))

    def get_all_transactions(self) -> list[Transaction]:
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM transactions")
            rows = cursor.fetchall()
            return [
                Transaction(
                    transaction_id=row["transaction_id"],
                    timestamp=datetime.fromisoformat(row["timestamp"]),
                    amount=row["amount"],
                    currency=row["currency"],
                    account_id=row["account_id"],
                    transaction_type=row["transaction_type"],
                    description=row["description"]
                )
                for row in rows
            ]

    def get_all_validation_errors(self) -> list[ValidationError]:
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM validation_errors")
            rows = cursor.fetchall()
            return [
                ValidationError(
                    transaction_id=row["transaction_id"],
                    error_type=row["error_type"],
                    error_message=row["error_message"],
                    timestamp=datetime.fromisoformat(row["timestamp"])
                )
                for row in rows
            ]

    def get_transaction_count(self) -> int:
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) as count FROM transactions")
            return cursor.fetchone()["count"]

    def get_validation_error_count(self) -> int:
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) as count FROM validation_errors")
            return cursor.fetchone()["count"]

    def get_total_amount(self) -> float:
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COALESCE(SUM(amount), 0) as total FROM transactions")
            return cursor.fetchone()["total"]
