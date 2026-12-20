import sqlite3
from typing import List, Optional
from src.models import Transaction, ValidationError, AuditEntry


class Database:
    def __init__(self, db_path: str = "compliance.db"):
        self.db_path = db_path
        self.conn: Optional[sqlite3.Connection] = None

    def connect(self):
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row

    def close(self):
        if self.conn:
            self.conn.close()
            self.conn = None

    def __enter__(self):
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()


def init_database(db_path: str = "compliance.db"):
    conn = sqlite3.connect(db_path)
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
            field_name TEXT NOT NULL,
            error_message TEXT NOT NULL,
            timestamp TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS audit_entries (
            entry_id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            operation TEXT NOT NULL,
            details TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def store_transaction(db: Database, transaction: Transaction):
    cursor = db.conn.cursor()
    cursor.execute("""
        INSERT OR REPLACE INTO transactions 
        (transaction_id, timestamp, amount, currency, account_id, transaction_type, description)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        transaction.transaction_id,
        transaction.timestamp,
        transaction.amount,
        transaction.currency,
        transaction.account_id,
        transaction.transaction_type,
        transaction.description
    ))
    db.conn.commit()


def store_validation_error(db: Database, error: ValidationError):
    cursor = db.conn.cursor()
    cursor.execute("""
        INSERT INTO validation_errors (transaction_id, field_name, error_message, timestamp)
        VALUES (?, ?, ?, ?)
    """, (error.transaction_id, error.field_name, error.error_message, error.timestamp))
    db.conn.commit()


def store_audit_entry(db: Database, entry: AuditEntry):
    cursor = db.conn.cursor()
    cursor.execute("""
        INSERT INTO audit_entries (timestamp, operation, details)
        VALUES (?, ?, ?)
    """, (entry.timestamp, entry.operation, entry.details))
    db.conn.commit()


def get_all_transactions(db: Database) -> List[Transaction]:
    cursor = db.conn.cursor()
    cursor.execute("SELECT * FROM transactions")
    rows = cursor.fetchall()
    return [
        Transaction(
            transaction_id=row["transaction_id"],
            timestamp=row["timestamp"],
            amount=row["amount"],
            currency=row["currency"],
            account_id=row["account_id"],
            transaction_type=row["transaction_type"],
            description=row["description"]
        )
        for row in rows
    ]


def get_all_validation_errors(db: Database) -> List[ValidationError]:
    cursor = db.conn.cursor()
    cursor.execute("SELECT * FROM validation_errors")
    rows = cursor.fetchall()
    return [
        ValidationError(
            transaction_id=row["transaction_id"],
            field_name=row["field_name"],
            error_message=row["error_message"],
            timestamp=row["timestamp"]
        )
        for row in rows
    ]


def get_all_audit_entries(db: Database) -> List[AuditEntry]:
    cursor = db.conn.cursor()
    cursor.execute("SELECT * FROM audit_entries")
    rows = cursor.fetchall()
    return [
        AuditEntry(
            entry_id=row["entry_id"],
            timestamp=row["timestamp"],
            operation=row["operation"],
            details=row["details"]
        )
        for row in rows
    ]
