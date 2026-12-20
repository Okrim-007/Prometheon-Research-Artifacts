import csv
import sqlite3
import json
from datetime import datetime
from pathlib import Path
from dataclasses import dataclass, asdict
from typing import List, Tuple
import sys

@dataclass
class Transaction:
    id: str
    date: str
    amount: str
    account: str
    description: str

@dataclass
class ValidationError:
    record_num: int
    field: str
    value: str
    error: str
    timestamp: str

@dataclass
class AuditEntry:
    record_num: int
    transaction_id: str
    status: str
    timestamp: str
    details: str

class ComplianceProcessor:
    def __init__(self, db_path: str = "compliance.db"):
        self.db_path = db_path
        self.init_database()
        self.validation_errors: List[ValidationError] = []
        self.audit_trail: List[AuditEntry] = []
        self.processed_count = 0
        self.error_count = 0

    def init_database(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS transactions (
                id TEXT PRIMARY KEY,
                date TEXT NOT NULL,
                amount REAL NOT NULL,
                account TEXT NOT NULL,
                description TEXT,
                processed_timestamp TEXT NOT NULL,
                status TEXT NOT NULL
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS validation_errors (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                record_num INTEGER NOT NULL,
                field TEXT NOT NULL,
                value TEXT,
                error TEXT NOT NULL,
                timestamp TEXT NOT NULL
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS audit_trail (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                record_num INTEGER NOT NULL,
                transaction_id TEXT,
                status TEXT NOT NULL,
                timestamp TEXT NOT NULL,
                details TEXT
            )
        ''')
        
        conn.commit()
        conn.close()

    def validate_transaction(self, record_num: int, transaction: Transaction) -> bool:
        is_valid = True
        current_time = datetime.now().isoformat()
        
        if not transaction.id or not transaction.id.strip():
            self.validation_errors.append(ValidationError(
                record_num=record_num,
                field="id",
                value=transaction.id,
                error="Transaction ID is empty",
                timestamp=current_time
            ))
            is_valid = False
        
        try:
            datetime.strptime(transaction.date, "%Y-%m-%d")
        except ValueError:
            self.validation_errors.append(ValidationError(
                record_num=record_num,
                field="date",
                value=transaction.date,
                error="Invalid date format (expected YYYY-MM-DD)",
                timestamp=current_time
            ))
            is_valid = False
        
        try:
            amount = float(transaction.amount)
            if amount <= 0:
                raise ValueError("Amount must be positive")
        except (ValueError, TypeError):
            self.validation_errors.append(ValidationError(
                record_num=record_num,
                field="amount",
                value=transaction.amount,
                error="Invalid amount (must be positive number)",
                timestamp=current_time
            ))
            is_valid = False
        
        if not transaction.account or not transaction.account.strip():
            self.validation_errors.append(ValidationError(
                record_num=record_num,
                field="account",
                value=transaction.account,
                error="Account number is empty",
                timestamp=current_time
            ))
            is_valid = False
        
        return is_valid

    def process_csv(self, csv_path: str) -> Tuple[int, int]:
        if not Path(csv_path).exists():
            print(f"Error: File {csv_path} not found")
            return 0, 0
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            with open(csv_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                if not reader.fieldnames:
                    print("Error: CSV file is empty")
                    return 0, 0
                
                for record_num, row in enumerate(reader, start=1):
                    current_time = datetime.now().isoformat()
                    
                    try:
                        transaction = Transaction(
                            id=row.get('id', '').strip(),
                            date=row.get('date', '').strip(),
                            amount=row.get('amount', '').strip(),
                            account=row.get('account', '').strip(),
                            description=row.get('description', '').strip()
                        )
                        
                        if self.validate_transaction(record_num, transaction):
                            cursor.execute('''
                                INSERT INTO transactions 
                                (id, date, amount, account, description, processed_timestamp, status)
                                VALUES (?, ?, ?, ?, ?, ?, ?)
                            ''', (
                                transaction.id,
                                transaction.date,
                                float(transaction.amount),
                                transaction.account,
                                transaction.description,
                                current_time,
                                'VALID'
                            ))
                            
                            self.audit_trail.append(AuditEntry(
                                record_num=record_num,
                                transaction_id=transaction.id,
                                status='PROCESSED',
                                timestamp=current_time,
                                details='Transaction validated and stored'
                            ))
                            self.processed_count += 1
                        else:
                            self.audit_trail.append(AuditEntry(
                                record_num=record_num,
                                transaction_id=transaction.id,
                                status='REJECTED',
                                timestamp=current_time,
                                details='Validation errors detected'
                            ))
                            self.error_count += 1
                    
                    except Exception as e:
                        self.audit_trail.append(AuditEntry(
                            record_num=record_num,
                            transaction_id='UNKNOWN',
                            status='ERROR',
                            timestamp=current_time,
                            details=f'Processing error: {str(e)}'
                        ))
                        self.error_count += 1
            
            for audit in self.audit_trail:
                cursor.execute('''
                    INSERT INTO audit_trail (record_num, transaction_id, status, timestamp, details)
                    VALUES (?, ?, ?, ?, ?)
                ''', (audit.record_num, audit.transaction_id, audit.status, audit.timestamp, audit.details))
            
            for error in self.validation_errors:
                cursor.execute('''
                    INSERT INTO validation_errors (record_num, field, value, error, timestamp)
                    VALUES (?, ?, ?, ?, ?)
                ''', (error.record_num, error.field, error.value, error.error, error.timestamp))
            
            conn.commit()
        
        finally:
            conn.close()
        
        return self.processed_count, self.error_count

    def generate_report(self, output_path: str = "compliance_report.json"):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT COUNT(*) FROM transactions WHERE status = "VALID"')
        valid_count = cursor.fetchone()[0]
        
        cursor.execute('SELECT * FROM validation_errors ORDER BY timestamp DESC')
        errors = cursor.fetchall()
        
        cursor.execute('SELECT * FROM audit_trail ORDER BY timestamp DESC')
        audit = cursor.fetchall()
        
        report = {
            "report_generated": datetime.now().isoformat(),
            "summary": {
                "total_processed": self.processed_count,
                "total_errors": self.error_count,
                "valid_transactions": valid_count
            },
            "validation_errors": [
                {
                    "record_num": e[1],
                    "field": e[2],
                    "value": e[3],
                    "error": e[4],
                    "timestamp": e[5]
                } for e in errors
            ],
            "audit_trail": [
                {
                    "record_num": a[1],
                    "transaction_id": a[2],
                    "status": a[3],
                    "timestamp": a[4],
                    "details": a[5]
                } for a in audit
            ]
        }
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2)
        
        conn.close()
        return output_path

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <csv_file> [output_report.json]")
        sys.exit(1)
    
    csv_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else "compliance_report.json"
    
    processor = ComplianceProcessor()
    print(f"Processing {csv_file}...")
    processed, errors = processor.process_csv(csv_file)
    
    print(f"Processed: {processed} records")
    print(f"Errors: {errors} records")
    
    report_path = processor.generate_report(output_file)
    print(f"Report generated: {report_path}")

if __name__ == "__main__":
    main()
