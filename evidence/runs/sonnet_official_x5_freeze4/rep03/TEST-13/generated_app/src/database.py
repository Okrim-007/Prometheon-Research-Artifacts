import sqlite3
from typing import List, Optional
from src.models import Transaction, ValidationError, AuditEntry


class Database:
    def __init__(self, db_path: str = "compliance.db"):
        self.db_path = db_path
        self.conn: Optional[sqlite3.Connection] = None
        
    def connect(self):
        """Establish database connection."""
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row
        
    def close(self):
        """Close database connection."""
        if self.conn:
            self.conn.close()
            self.conn = None
            
    def __enter__(self):
        self.connect()
        return self
        
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()


def init_database(db_path: str = "compliance.db"):
    """Initialize database schema."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Transactions table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            transaction_id TEXT PRIMARY KEY,
            timestamp TEXT NOT NULL,
            amount REAL NOT NULL,
            currency TEXT NOT NULL,
            sender TEXT NOT NULL,
            receiver TEXT NOT NULL,
            transaction_type TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)
    
    # Validation errors table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS validation_errors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            transaction_id TEXT NOT NULL,
            field_name TEXT NOT NULL,
            error_message TEXT NOT NULL,
            timestamp TEXT NOT NULL
        )
    """)
    
    # Audit entries table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS audit_entries (
            entry_id INTEGER PRIMARY KEY AUTOINCREMENT,
            transaction_id TEXT NOT NULL,
            action TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            details TEXT NOT NULL
        )
    """)
    
    conn.commit()
    conn.close()


def store_transaction(db: Database, transaction: Transaction):
    """Store a valid transaction in the database."""
    cursor = db.conn.cursor()
    cursor.execute("""
        INSERT INTO transactions (transaction_id, timestamp, amount, currency, sender, receiver, transaction_type, status)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        transaction.transaction_id,
        transaction.timestamp,
        transaction.amount,
        transaction.currency,
        transaction.sender,
        transaction.receiver,
        transaction.transaction_type,
        transaction.status
    ))
    db.conn.commit()


def store_validation_error(db: Database, error: ValidationError):
    """Store a validation error in the database."""
    cursor = db.conn.cursor()
    cursor.execute("""
        INSERT INTO validation_errors (transaction_id, field_name, error_message, timestamp)
        VALUES (?, ?, ?, ?)
    """, (error.transaction_id, error.field_name, error.error_message, error.timestamp))
    db.conn.commit()


def query_transactions(db: Database) -> List[Transaction]:
    """Query all transactions from the database."""
    cursor = db.conn.cursor()
    cursor.execute("SELECT * FROM transactions")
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
            status=row['status']
        )
        for row in rows
    ]


def query_validation_errors(db: Database) -> List[ValidationError]:
    """Query all validation errors from the database."""
    cursor = db.conn.cursor()
    cursor.execute("SELECT * FROM validation_errors")
    rows = cursor.fetchall()
    return [
        ValidationError(
            transaction_id=row['transaction_id'],
            field_name=row['field_name'],
            error_message=row['error_message'],
            timestamp=row['timestamp']
        )
        for row in rows
    ]


def query_audit_entries(db: Database) -> List[AuditEntry]:
    """Query all audit entries from the database."""
    cursor = db.conn.cursor()
    cursor.execute("SELECT * FROM audit_entries")
    rows = cursor.fetchall()
    return [
        AuditEntry(
            entry_id=row['entry_id'],
            transaction_id=row['transaction_id'],
            action=row['action'],
            timestamp=row['timestamp'],
            details=row['details']
        )
        for row in rows
    ]
