import sqlite3
from typing import List, Optional
from src.models import Transaction, ValidationError, AuditEntry
from src.utils import get_iso_timestamp


class Database:
    def __init__(self, db_path: str = 'compliance.db'):
        self.db_path = db_path
        self.conn = None

    def connect(self):
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row
        return self.conn

    def close(self):
        if self.conn:
            self.conn.close()
            self.conn = None

    def __enter__(self):
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()


def initialize_database(db_path: str = 'compliance.db') -> None:
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            transaction_id TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            amount REAL NOT NULL,
            currency TEXT NOT NULL,
            sender TEXT NOT NULL,
            receiver TEXT NOT NULL,
            transaction_type TEXT NOT NULL,
            status TEXT NOT NULL,
            row_number INTEGER
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS validation_errors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            transaction_id TEXT NOT NULL,
            row_number INTEGER NOT NULL,
            field_name TEXT NOT NULL,
            error_message TEXT NOT NULL,
            timestamp TEXT NOT NULL
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS audit_entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            action TEXT NOT NULL,
            details TEXT NOT NULL,
            record_count INTEGER
        )
    ''')

    conn.commit()
    conn.close()


def store_transaction(db: Database, transaction: Transaction) -> None:
    cursor = db.conn.cursor()
    cursor.execute('''
        INSERT INTO transactions 
        (transaction_id, timestamp, amount, currency, sender, receiver, transaction_type, status, row_number)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        transaction.transaction_id,
        transaction.timestamp,
        transaction.amount,
        transaction.currency,
        transaction.sender,
        transaction.receiver,
        transaction.transaction_type,
        transaction.status,
        transaction.row_number
    ))
    db.conn.commit()


def store_validation_error(db: Database, error: ValidationError) -> None:
    cursor = db.conn.cursor()
    cursor.execute('''
        INSERT INTO validation_errors 
        (transaction_id, row_number, field_name, error_message, timestamp)
        VALUES (?, ?, ?, ?, ?)
    ''', (
        error.transaction_id,
        error.row_number,
        error.field_name,
        error.error_message,
        error.timestamp
    ))
    db.conn.commit()


def store_audit_entry(db: Database, entry: AuditEntry) -> None:
    cursor = db.conn.cursor()
    cursor.execute('''
        INSERT INTO audit_entries 
        (timestamp, action, details, record_count)
        VALUES (?, ?, ?, ?)
    ''', (
        entry.timestamp,
        entry.action,
        entry.details,
        entry.record_count
    ))
    db.conn.commit()


def query_transactions(db: Database) -> List[Transaction]:
    cursor = db.conn.cursor()
    cursor.execute('SELECT * FROM transactions')
    rows = cursor.fetchall()
    return [
        Transaction(
            transaction_id=row['transaction_id'],
            timestamp=row['timestamp'],
            amount=row['amount'],
            currency=row['currency'],
            sender=row['sender'],
            receiver=row['receiver'],
            transaction_type=row['transaction_type'],
            status=row['status'],
            row_number=row['row_number']
        )
        for row in rows
    ]


def query_validation_errors(db: Database) -> List[ValidationError]:
    cursor = db.conn.cursor()
    cursor.execute('SELECT * FROM validation_errors')
    rows = cursor.fetchall()
    return [
        ValidationError(
            transaction_id=row['transaction_id'],
            row_number=row['row_number'],
            field_name=row['field_name'],
            error_message=row['error_message'],
            timestamp=row['timestamp']
        )
        for row in rows
    ]


def query_audit_entries(db: Database) -> List[AuditEntry]:
    cursor = db.conn.cursor()
    cursor.execute('SELECT * FROM audit_entries ORDER BY timestamp DESC')
    rows = cursor.fetchall()
    return [
        AuditEntry(
            timestamp=row['timestamp'],
            action=row['action'],
            details=row['details'],
            record_count=row['record_count']
        )
        for row in rows
    ]
