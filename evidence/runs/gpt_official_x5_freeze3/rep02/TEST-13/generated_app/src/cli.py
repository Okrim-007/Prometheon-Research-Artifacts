import argparse
from src.csv_loader import load_transactions
from src.validation import validate_transaction
from src.audit import log_audit_entry, AuditTrailStorage
from src.report import generate_compliance_report, write_report_to_file

def main():
    parser = argparse.ArgumentParser(description='Process financial transactions CSV and generate compliance report.')
    parser.add_argument('csv_file', help='Path to the transactions CSV file')
    parser.add_argument('--audit-db', help='Path to audit trail SQLite DB file', default=None)
    parser.add_argument('--report-file', help='Output file path for compliance report JSON', default='compliance_report.json')
    args = parser.parse_args()

    transactions = load_transactions(args.csv_file)

    validation_errors = []
    audit_entries = []

    audit_storage = None
    if args.audit_db:
        audit_storage = AuditTrailStorage(args.audit_db)

    for tx in transactions:
        errors = validate_transaction(tx)
        if errors:
            validation_errors.extend(errors)
        audit_entry = log_audit_entry('validate_transaction', f'Transaction {tx.transaction_id} validated with {len(errors)} errors')
        audit_entries.append(audit_entry)
        if audit_storage:
            audit_storage.save_entry(audit_entry)

    if audit_storage:
        audit_entries.extend(audit_storage.load_all_entries())

    report = generate_compliance_report(validation_errors, audit_entries)
    write_report_to_file(report, args.report_file)

    print(f'Compliance report generated and saved to {args.report_file}')
