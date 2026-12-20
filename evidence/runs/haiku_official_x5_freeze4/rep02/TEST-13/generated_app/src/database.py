import sqlite3
from datetime import datetime
from pathlib import Path

DB_PATH = Path.home() / '.prometheon' / 'compliance.db'

def init_database():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(DB_PATH))
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            account_id TEXT NOT NULL,
            amount REAL NOT NULL,
            transaction_date TEXT NOT NULL,
            description TEXT,
            created_at TEXT NOT NULL
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS validation_errors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            transaction_row INTEGER NOT NULL,
            error_type TEXT NOT NULL,
            error_message TEXT NOT NULL,
            severity TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS audit_entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            event_type TEXT NOT NULL,
            record_count INTEGER,
            error_count INTEGER,
            processing_duration_ms INTEGER,
            details TEXT
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS compliance_reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            report_path TEXT NOT NULL,
            generated_at TEXT NOT NULL,
            total_records INTEGER,
            valid_records INTEGER,
            invalid_records INTEGER,
            audit_entry_id INTEGER,
            FOREIGN KEY (audit_entry_id) REFERENCES audit_entries(id)
        )
    ''')
    
    conn.commit()
    conn.close()

def get_connection():
    return sqlite3.connect(str(DB_PATH))

def insert_transaction(account_id, amount, transaction_date, description=None):
    conn = get_connection()
    cursor = conn.cursor()
    created_at = datetime.utcnow().isoformat() + 'Z'
    cursor.execute('''
        INSERT INTO transactions (account_id, amount, transaction_date, description, created_at)
        VALUES (?, ?, ?, ?, ?)
    ''', (account_id, amount, transaction_date, description, created_at))
    conn.commit()
    conn.close()

def insert_validation_error(transaction_row, error_type, error_message, severity):
    conn = get_connection()
    cursor = conn.cursor()
    created_at = datetime.utcnow().isoformat() + 'Z'
    cursor.execute('''
        INSERT INTO validation_errors (transaction_row, error_type, error_message, severity, created_at)
        VALUES (?, ?, ?, ?, ?)
    ''', (transaction_row, error_type, error_message, severity, created_at))
    conn.commit()
    conn.close()

def insert_audit_entry(event_type, record_count, error_count, processing_duration_ms, details=None):
    conn = get_connection()
    cursor = conn.cursor()
    timestamp = datetime.utcnow().isoformat() + 'Z'
    cursor.execute('''
        INSERT INTO audit_entries (timestamp, event_type, record_count, error_count, processing_duration_ms, details)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (timestamp, event_type, record_count, error_count, processing_duration_ms, details))
    conn.commit()
    audit_id = cursor.lastrowid
    conn.close()
    return audit_id

def insert_compliance_report(report_path, total_records, valid_records, invalid_records, audit_entry_id):
    conn = get_connection()
    cursor = conn.cursor()
    generated_at = datetime.utcnow().isoformat() + 'Z'
    cursor.execute('''
        INSERT INTO compliance_reports (report_path, generated_at, total_records, valid_records, invalid_records, audit_entry_id)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (report_path, generated_at, total_records, valid_records, invalid_records, audit_entry_id))
    conn.commit()
    conn.close()

def get_audit_entries():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM audit_entries ORDER BY timestamp DESC')
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_validation_errors():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM validation_errors ORDER BY created_at DESC')
    rows = cursor.fetchall()
    conn.close()
    return rows
