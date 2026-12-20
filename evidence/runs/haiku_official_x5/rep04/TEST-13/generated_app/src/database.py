import sqlite3
from datetime import datetime
from pathlib import Path

DB_PATH = Path.home() / 'prometheon_compliance.db'

def init_database():
    conn = sqlite3.connect(str(DB_PATH))
    create_tables(conn)
    conn.close()

def get_connection():
    return sqlite3.connect(str(DB_PATH))

def create_tables(conn):
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            account_number TEXT NOT NULL,
            amount REAL NOT NULL,
            transaction_date TEXT NOT NULL,
            description TEXT,
            processing_timestamp TEXT NOT NULL
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS validation_errors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            transaction_id INTEGER,
            error_type TEXT NOT NULL,
            field_name TEXT NOT NULL,
            error_message TEXT,
            timestamp TEXT NOT NULL
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS audit_trail (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            action TEXT NOT NULL,
            details TEXT,
            timestamp TEXT NOT NULL,
            transaction_id INTEGER
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS compliance_reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            generated_at TEXT NOT NULL,
            total_transactions INTEGER,
            total_errors INTEGER,
            error_summary TEXT,
            audit_summary TEXT
        )
    ''')
    conn.commit()

def insert_transaction(conn, account_number, amount, transaction_date, description, processing_timestamp):
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO transactions (account_number, amount, transaction_date, description, processing_timestamp)
        VALUES (?, ?, ?, ?, ?)
    ''', (account_number, amount, transaction_date, description, processing_timestamp.isoformat()))
    conn.commit()
    return cursor.lastrowid

def insert_validation_error(conn, transaction_id, error_type, field_name, error_message, timestamp):
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO validation_errors (transaction_id, error_type, field_name, error_message, timestamp)
        VALUES (?, ?, ?, ?, ?)
    ''', (transaction_id, error_type, field_name, error_message, timestamp.isoformat()))
    conn.commit()

def insert_audit_entry(conn, action, details, timestamp, transaction_id=None):
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO audit_trail (action, details, timestamp, transaction_id)
        VALUES (?, ?, ?, ?)
    ''', (action, details, timestamp.isoformat(), transaction_id))
    conn.commit()

def insert_compliance_report(conn, generated_at, total_transactions, total_errors, error_summary, audit_summary):
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO compliance_reports (generated_at, total_transactions, total_errors, error_summary, audit_summary)
        VALUES (?, ?, ?, ?, ?)
    ''', (generated_at.isoformat(), total_transactions, total_errors, error_summary, audit_summary))
    conn.commit()
    return cursor.lastrowid

def query_all_transactions(conn):
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM transactions')
    return cursor.fetchall()

def query_validation_errors(conn):
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM validation_errors')
    return cursor.fetchall()

def query_audit_trail(conn):
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM audit_trail ORDER BY timestamp DESC')
    return cursor.fetchall()

def query_compliance_reports(conn):
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM compliance_reports ORDER BY generated_at DESC')
    return cursor.fetchall()
