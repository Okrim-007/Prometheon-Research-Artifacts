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
            CREATE TABLE IF NOT EXISTS audit_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT,
                action TEXT,
                details TEXT
            )
        """)
        
        self.conn.commit()

    def log_audit(self, action, details):
        timestamp = datetime.now().isoformat()
        self.cursor.execute(
            "INSERT INTO audit_log (timestamp, action, details) VALUES (?, ?, ?)",
            (timestamp, action, details)
        )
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

    def process_csv(self, csv_path):
        if not os.path.exists(csv_path):
            print(f"Error: File {csv_path} not found")
            return False
        
        self.log_audit("START_PROCESSING", f"Processing file: {csv_path}")
        
        processed_count = 0
        error_count = 0
        
        try:
            with open(csv_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                
                for row in reader:
                    processed_at = datetime.now().isoformat()
                    errors = self.validate_transaction(row)
                    is_valid = 1 if len(errors) == 0 else 0
                    
                    self.cursor.execute("""
                        INSERT INTO transactions 
                        (transaction_id, date, amount, description, category, 
                         processed_at, is_valid, validation_errors)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """, (
                        row.get('transaction_id', ''),
                        row.get('date', ''),
                        float(row.get('amount', 0)) if row.get('amount') else None,
                        row.get('description', ''),
                        row.get('category', ''),
                        processed_at,
                        is_valid,
                        '; '.join(errors) if errors else None
                    ))
                    
                    processed_count += 1
                    if not is_valid:
                        error_count += 1
                
                self.conn.commit()
                self.log_audit("COMPLETE_PROCESSING", 
                              f"Processed {processed_count} records, {error_count} errors")
                return True
                
        except Exception as e:
            self.log_audit("ERROR", f"Processing failed: {str(e)}")
            print(f"Error processing CSV: {e}")
            return False

    def generate_compliance_report(self, output_path="compliance_report.txt"):
        report_lines = []
        report_lines.append("="*80)
        report_lines.append("FINANCIAL TRANSACTION COMPLIANCE REPORT")
        report_lines.append("="*80)
        report_lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report_lines.append("")
        
        # Summary statistics
        self.cursor.execute("SELECT COUNT(*) FROM transactions")
        total_count = self.cursor.fetchone()[0]
        
        self.cursor.execute("SELECT COUNT(*) FROM transactions WHERE is_valid = 1")
        valid_count = self.cursor.fetchone()[0]
        
        self.cursor.execute("SELECT COUNT(*) FROM transactions WHERE is_valid = 0")
        invalid_count = self.cursor.fetchone()[0]
        
        report_lines.append("SUMMARY")
        report_lines.append("-" * 80)
        report_lines.append(f"Total Transactions Processed: {total_count}")
        report_lines.append(f"Valid Transactions: {valid_count}")
        report_lines.append(f"Invalid Transactions: {invalid_count}")
        report_lines.append("")
        
        # Data validation errors
        report_lines.append("DATA VALIDATION ERRORS")
        report_lines.append("-" * 80)
        
        self.cursor.execute("""
            SELECT transaction_id, date, amount, validation_errors, processed_at
            FROM transactions
            WHERE is_valid = 0
            ORDER BY processed_at
        """)
        
        errors = self.cursor.fetchall()
        if errors:
            for err in errors:
                report_lines.append(f"Transaction ID: {err[0]}")
                report_lines.append(f"  Date: {err[1]}")
                report_lines.append(f"  Amount: {err[2]}")
                report_lines.append(f"  Errors: {err[3]}")
                report_lines.append(f"  Processed At: {err[4]}")
                report_lines.append("")
        else:
            report_lines.append("No validation errors found.")
            report_lines.append("")
        
        # Audit trail
        report_lines.append("AUDIT TRAIL")
        report_lines.append("-" * 80)
        
        self.cursor.execute("""
            SELECT timestamp, action, details
            FROM audit_log
            ORDER BY timestamp
        """)
        
        audit_entries = self.cursor.fetchall()
        for entry in audit_entries:
            report_lines.append(f"[{entry[0]}] {entry[1]}: {entry[2]}")
        
        report_lines.append("")
        report_lines.append("="*80)
        report_lines.append("END OF REPORT")
        report_lines.append("="*80)
        
        report_content = "\n".join(report_lines)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(report_content)
        
        print(f"Compliance report generated: {output_path}")
        return output_path

    def close(self):
        if self.conn:
            self.conn.close()


def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <csv_file_path>")
        print("\nExample CSV format:")
        print("transaction_id,date,amount,description,category")
        print("TXN001,2024-01-15,1500.50,Office Supplies,Expenses")
        print("TXN002,2024-01-16,-250.00,Client Refund,Revenue")
        sys.exit(1)
    
    csv_path = sys.argv[1]
    
    processor = TransactionProcessor()
    
    try:
        print(f"Processing CSV file: {csv_path}")
        success = processor.process_csv(csv_path)
        
        if success:
            print("CSV processing completed successfully.")
            report_path = processor.generate_compliance_report()
            print(f"\nCompliance report saved to: {report_path}")
        else:
            print("CSV processing failed.")
    
    finally:
        processor.close()


if __name__ == "__main__":
    main()
