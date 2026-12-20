import sqlite3
from datetime import datetime
from pathlib import Path


def init_database(db_path: str = "transactions.db"):
    """Initialize SQLite database with required schema."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            transaction_id TEXT NOT NULL,
            date TEXT NOT NULL,
            amount REAL NOT NULL,
            account TEXT NOT NULL,
            description TEXT,
            processed_at TEXT NOT NULL
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS validation_errors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            row_number INTEGER NOT NULL,
            field_name TEXT NOT NULL,
            error_message TEXT NOT NULL,
            raw_value TEXT,
            detected_at TEXT NOT NULL
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS audit_entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            transaction_id TEXT NOT NULL,
            action TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            details TEXT
        )
    """)
    
    conn.commit()
    conn.close()
    return db_path


def store_transaction(db_path: str, transaction: dict):
    """Store a validated transaction record."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    processed_at = datetime.now().isoformat()
    
    cursor.execute("""
        INSERT INTO transactions (transaction_id, date, amount, account, description, processed_at)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        transaction['transaction_id'],
        transaction['date'],
        transaction['amount'],
        transaction['account'],
        transaction.get('description', ''),
        processed_at
    ))
    
    conn.commit()
    conn.close()


def store_validation_error(db_path: str, row_number: int, field_name: str, error_message: str, raw_value: str = None):
    """Store a validation error."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    detected_at = datetime.now().isoformat()
    
    cursor.execute("""
        INSERT INTO validation_errors (row_number, field_name, error_message, raw_value, detected_at)
        VALUES (?, ?, ?, ?, ?)
    """, (row_number, field_name, error_message, raw_value, detected_at))
    
    conn.commit()
    conn.close()


def store_audit_entry(db_path: str, transaction_id: str, action: str, details: str = None):
    """Store an audit trail entry."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    timestamp = datetime.now().isoformat()
    
    cursor.execute("""
        INSERT INTO audit_entries (transaction_id, action, timestamp, details)
        VALUES (?, ?, ?, ?)
    """, (transaction_id, action, timestamp, details))
    
    conn.commit()
    conn.close()


def get_all_audit_entries(db_path: str):
    """Retrieve all audit entries."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT transaction_id, action, timestamp, details
        FROM audit_entries
        ORDER BY timestamp
    """)
    
    entries = cursor.fetchall()
    conn.close()
    
    return [{
        'transaction_id': row[0],
        'action': row[1],
        'timestamp': row[2],
        'details': row[3]
    } for row in entries]


def get_all_validation_errors(db_path: str):
    """Retrieve all validation errors."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT row_number, field_name, error_message, raw_value, detected_at
        FROM validation_errors
        ORDER BY row_number
    """)
    
    errors = cursor.fetchall()
    conn.close()
    
    return [{
        'row_number': row[0],
        'field_name': row[1],
        'error_message': row[2],
        'raw_value': row[3],
        'detected_at': row[4]
    } for row in errors]
