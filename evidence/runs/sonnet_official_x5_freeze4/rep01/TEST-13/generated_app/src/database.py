import sqlite3
from datetime import datetime
from typing import List, Optional
from src.models import Transaction, ValidationError, AuditEntry


class Database:
    def __init__(self, db_path: str = 'transactions.db'):
        self.db_path = db_path
        self._initialize_schema()
    
    def _initialize_schema(self):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS transactions (
                    transaction_id TEXT PRIMARY KEY,
                    timestamp TEXT NOT NULL,
                    amount REAL NOT NULL,
                    currency TEXT NOT NULL,
                    account_from TEXT NOT NULL,
                    account_to TEXT NOT NULL,
                    description TEXT NOT NULL,
                    is_valid INTEGER NOT NULL DEFAULT 1
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS validation_errors (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    transaction_id TEXT NOT NULL,
                    error_type TEXT NOT NULL,
                    error_message TEXT NOT NULL,
                    field_name TEXT,
                    FOREIGN KEY (transaction_id) REFERENCES transactions(transaction_id)
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS audit_log (
                    entry_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT NOT NULL,
                    operation TEXT NOT NULL,
                    details TEXT NOT NULL,
                    transaction_id TEXT
                )
            ''')
            
            conn.commit()
    
    def insert_transaction(self, transaction: Transaction, is_valid: bool = True):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT OR REPLACE INTO transactions 
                (transaction_id, timestamp, amount, currency, account_from, account_to, description, is_valid)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                transaction.transaction_id,
                transaction.timestamp.isoformat(),
                transaction.amount,
                transaction.currency,
                transaction.account_from,
                transaction.account_to,
                transaction.description,
                1 if is_valid else 0
            ))
            conn.commit()
    
    def insert_validation_error(self, error: ValidationError):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO validation_errors (transaction_id, error_type, error_message, field_name)
                VALUES (?, ?, ?, ?)
            ''', (error.transaction_id, error.error_type, error.error_message, error.field_name))
            conn.commit()
    
    def insert_audit_entry(self, entry: AuditEntry) -> int:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO audit_log (timestamp, operation, details, transaction_id)
                VALUES (?, ?, ?, ?)
            ''', (entry.timestamp.isoformat(), entry.operation, entry.details, entry.transaction_id))
            conn.commit()
            return cursor.lastrowid
    
    def get_all_transactions(self) -> List[Transaction]:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT transaction_id, timestamp, amount, currency, account_from, account_to, description FROM transactions')
            rows = cursor.fetchall()
            return [
                Transaction(
                    transaction_id=row[0],
                    timestamp=datetime.fromisoformat(row[1]),
                    amount=row[2],
                    currency=row[3],
                    account_from=row[4],
                    account_to=row[5],
                    description=row[6]
                )
                for row in rows
            ]
    
    def get_validation_errors(self) -> List[ValidationError]:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT transaction_id, error_type, error_message, field_name FROM validation_errors')
            rows = cursor.fetchall()
            return [
                ValidationError(
                    transaction_id=row[0],
                    error_type=row[1],
                    error_message=row[2],
                    field_name=row[3]
                )
                for row in rows
            ]
    
    def get_audit_entries(self) -> List[AuditEntry]:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT entry_id, timestamp, operation, details, transaction_id FROM audit_log ORDER BY entry_id')
            rows = cursor.fetchall()
            return [
                AuditEntry(
                    entry_id=row[0],
                    timestamp=datetime.fromisoformat(row[1]),
                    operation=row[2],
                    details=row[3],
                    transaction_id=row[4]
                )
                for row in rows
            ]
    
    def get_transaction_count(self) -> int:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT COUNT(*) FROM transactions')
            return cursor.fetchone()[0]
    
    def get_valid_transaction_count(self) -> int:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT COUNT(*) FROM transactions WHERE is_valid = 1')
            return cursor.fetchone()[0]
    
    def get_total_amount(self) -> float:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT SUM(amount) FROM transactions WHERE is_valid = 1')
            result = cursor.fetchone()[0]
            return result if result else 0.0
