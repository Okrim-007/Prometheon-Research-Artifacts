import csv
import sqlite3
import os
import sys
from datetime import datetime
from pathlib import Path


class TransactionProcessor:
    def __init__(self, db_path="transactions.db"):
        self.db_path = db_path
        self.conn = None
        self.cursor = None
        self.init_database()

    def init_database(self):
        self.conn = sqlite3.connect(self.db_path)
        self.cursor = self.conn.cursor()
        
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                transaction_id TEXT,
                date TEXT,
                amount REAL,
                description TEXT,
                category TEXT,
                processed_at TEXT,
                is_valid INTEGER,
                validation_errors TEXT
            )
        """)
        
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS audit_trail (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                transaction_id TEXT,
                action TEXT,
                timestamp TEXT,
                details TEXT
            )
        """)
        
        self.conn.commit()

    def validate_transaction(self, row):
        errors = []
        
        if not row.get('transaction_id'):
            errors.append("Missing transaction_id")
        
        if not row.get('date'):
            errors.append("Missing date")
        else:
            try:
                datetime.strptime(row['date'], '%Y-%m-%d')
            except ValueError:
                errors.append("Invalid date format (expected YYYY-MM-DD)")
        
        if not row.get('amount'):
            errors.append("Missing amount")
        else:
            try:
                amount = float(row['amount'])
                if amount == 0:
                    errors.append("Amount cannot be zero")
            except ValueError:
                errors.append("Invalid amount format")
        
        if not row.get('description'):
            errors.append("Missing description")
        
        return errors

    def log_audit(self, transaction_id, action, details=""):
        timestamp = datetime.now().isoformat()
        self.cursor.execute(
            "INSERT INTO audit_trail (transaction_id, action, timestamp, details) VALUES (?, ?, ?, ?)",
            (transaction_id, action, timestamp, details)
        )
        self.conn.commit()

    def process_csv(self, csv_path):
        if not os.path.exists(csv_path):
            print(f"Error: File {csv_path} not found")
            return
        
        processed_count = 0
        error_count = 0
        
        with open(csv_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            
            for row in reader:
                processed_at = datetime.now().isoformat()
                transaction_id = row.get('transaction_id', '')
                
                errors = self.validate_transaction(row)
                is_valid = 1 if len(errors) == 0 else 0
                validation_errors = "; ".join(errors) if errors else ""
                
                self.cursor.execute("""
                    INSERT INTO transactions 
                    (transaction_id, date, amount, description, category, processed_at, is_valid, validation_errors)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    transaction_id,
                    row.get('date', ''),
                    float(row.get('amount', 0)) if row.get('amount') else 0,
                    row.get('description', ''),
                    row.get('category', ''),
                    processed_at,
                    is_valid,
                    validation_errors
                ))
                
                if is_valid:
                    self.log_audit(transaction_id, "PROCESSED", "Transaction validated and stored")
                    processed_count += 1
                else:
                    self.log_audit(transaction_id, "VALIDATION_ERROR", validation_errors)
                    error_count += 1
        
        self.conn.commit()
        print(f"Processing complete: {processed_count} valid, {error_count} errors")

    def generate_compliance_report(self, output_path="compliance_report.txt"):
        report_lines = []
        report_lines.append("="*80)
        report_lines.append("FINANCIAL TRANSACTION COMPLIANCE REPORT")
        report_lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report_lines.append("="*80)
        report_lines.append("")
        
        self.cursor.execute("SELECT COUNT(*) FROM transactions")
        total = self.cursor.fetchone()[0]
        
        self.cursor.execute("SELECT COUNT(*) FROM transactions WHERE is_valid = 1")
        valid = self.cursor.fetchone()[0]
        
        self.cursor.execute("SELECT COUNT(*) FROM transactions WHERE is_valid = 0")
        invalid = self.cursor.fetchone()[0]
        
        report_lines.append("SUMMARY")
        report_lines.append("-" * 80)
        report_lines.append(f"Total Transactions Processed: {total}")
        report_lines.append(f"Valid Transactions: {valid}")
        report_lines.append(f"Invalid Transactions: {invalid}")
        report_lines.append("")
        
        if invalid > 0:
            report_lines.append("DATA VALIDATION ERRORS")
            report_lines.append("-" * 80)
            
            self.cursor.execute("""
                SELECT transaction_id, date, amount, description, validation_errors, processed_at
                FROM transactions
                WHERE is_valid = 0
                ORDER BY processed_at
            """)
            
            for row in self.cursor.fetchall():
                report_lines.append(f"Transaction ID: {row[0]}")
                report_lines.append(f"  Date: {row[1]}")
                report_lines.append(f"  Amount: {row[2]}")
                report_lines.append(f"  Description: {row[3]}")
                report_lines.append(f"  Errors: {row[4]}")
                report_lines.append(f"  Processed At: {row[5]}")
                report_lines.append("")
        
        report_lines.append("AUDIT TRAIL")
        report_lines.append("-" * 80)
        
        self.cursor.execute("""
            SELECT transaction_id, action, timestamp, details
            FROM audit_trail
            ORDER BY timestamp
        """)
        
        for row in self.cursor.fetchall():
            report_lines.append(f"[{row[2]}] Transaction {row[0]}: {row[1]}")
            if row[3]:
                report_lines.append(f"  Details: {row[3]}")
        
        report_lines.append("")
        report_lines.append("PROCESSING TIMESTAMPS")
        report_lines.append("-" * 80)
        
        self.cursor.execute("""
            SELECT transaction_id, date, amount, processed_at, is_valid
            FROM transactions
            ORDER BY processed_at
        """)
        
        for row in self.cursor.fetchall():
            status = "VALID" if row[4] == 1 else "INVALID"
            report_lines.append(f"{row[0]} | {row[1]} | ${row[2]:.2f} | Processed: {row[3]} | Status: {status}")
        
        report_lines.append("")
        report_lines.append("="*80)
        report_lines.append("END OF REPORT")
        report_lines.append("="*80)
        
        report_content = "\n".join(report_lines)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(report_content)
        
        print(f"Compliance report generated: {output_path}")
        return report_content

    def close(self):
        if self.conn:
            self.conn.close()


def create_sample_csv(filename="sample_transactions.csv"):
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['transaction_id', 'date', 'amount', 'description', 'category'])
        writer.writerow(['TXN001', '2024-01-15', '1500.00', 'Office Supplies', 'Expenses'])
        writer.writerow(['TXN002', '2024-01-16', '2500.50', 'Client Payment', 'Revenue'])
        writer.writerow(['TXN003', '2024-01-17', '', 'Missing Amount', 'Expenses'])
        writer.writerow(['TXN004', 'invalid-date', '500.00', 'Bad Date Format', 'Expenses'])
        writer.writerow(['', '2024-01-18', '750.00', 'Missing Transaction ID', 'Revenue'])
        writer.writerow(['TXN006', '2024-01-19', '0', 'Zero Amount', 'Expenses'])
        writer.writerow(['TXN007', '2024-01-20', '3200.00', 'Consulting Fee', 'Revenue'])
    print(f"Sample CSV created: {filename}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        csv_file = sys.argv[1]
    else:
        csv_file = "sample_transactions.csv"
        if not os.path.exists(csv_file):
            create_sample_csv(csv_file)
    
    processor = TransactionProcessor()
    
    try:
        processor.process_csv(csv_file)
        processor.generate_compliance_report()
        print("\nCompliance report has been generated successfully.")
    finally:
        processor.close()
