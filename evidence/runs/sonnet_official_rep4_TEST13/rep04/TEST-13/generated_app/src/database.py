import sqlite3
from datetime import datetime
from pathlib import Path
from typing import List, Tuple


def init_database(db_path: str = "compliance.db") -> None:
    """Initialize SQLite database with required schema."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS audit_entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            transaction_id TEXT NOT NULL,
            action TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            details TEXT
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
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            transaction_id TEXT NOT NULL UNIQUE,
            timestamp TEXT NOT NULL,
            amount REAL NOT NULL,
            currency TEXT NOT NULL,
            account_id TEXT NOT NULL,
            transaction_type TEXT NOT NULL,
            description TEXT
        )
    """)
    
    conn.commit()
    conn.close()


def store_audit_entry(transaction_id: str, action: str, details: str = None, db_path: str = "compliance.db") -> None:
    """Store an audit entry in the database."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    timestamp = datetime.now().isoformat()
    cursor.execute(
        "INSERT INTO audit_entries (transaction_id, action, timestamp, details) VALUES (?, ?, ?, ?)",
        (transaction_id, action, timestamp, details)
    )
    
    conn.commit()
    conn.close()


def store_validation_error(transaction_id: str, field_name: str, error_message: str, db_path: str = "compliance.db") -> None:
    """Store a validation error in the database."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    timestamp = datetime.now().isoformat()
    cursor.execute(
        "INSERT INTO validation_errors (transaction_id, field_name, error_message, timestamp) VALUES (?, ?, ?, ?)",
        (transaction_id, field_name, error_message, timestamp)
    )
    
    conn.commit()
    conn.close()


def store_transaction(transaction_id: str, timestamp: str, amount: float, currency: str, 
                     account_id: str, transaction_type: str, description: str = None, 
                     db_path: str = "compliance.db") -> None:
    """Store a valid transaction in the database."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute(
        """INSERT OR REPLACE INTO transactions 
           (transaction_id, timestamp, amount, currency, account_id, transaction_type, description) 
           VALUES (?, ?, ?, ?, ?, ?, ?)""",
        (transaction_id, timestamp, amount, currency, account_id, transaction_type, description)
    )
    
    conn.commit()
    conn.close()


def query_audit_entries(db_path: str = "compliance.db") -> List[Tuple]:
    """Query all audit entries ordered by timestamp."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute("SELECT transaction_id, action, timestamp, details FROM audit_entries ORDER BY timestamp")
    results = cursor.fetchall()
    
    conn.close()
    return results


def query_validation_errors(db_path: str = "compliance.db") -> List[Tuple]:
    """Query all validation errors ordered by timestamp."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute("SELECT transaction_id, field_name, error_message, timestamp FROM validation_errors ORDER BY timestamp")
    results = cursor.fetchall()
    
    conn.close()
    return results
