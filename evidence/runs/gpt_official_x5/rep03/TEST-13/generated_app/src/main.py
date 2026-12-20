import sys
import os
from src.csv_loader import load_transactions, TransactionRecord
from src.validation import validate_transaction, ValidationError
from src.audit import log_audit_entry, AuditTrailEntry
from src.report import generate_compliance_report, ComplianceReport
from src.timestamp import add_processing_timestamp
from typing import List


def main():
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <transactions_csv_file>")
        sys.exit(1)

    csv_path = sys.argv[1]
    if not os.path.isfile(csv_path):
        print(f"Error: File not found: {csv_path}")
        sys.exit(1)

    audit_trail: List[AuditTrailEntry] = []
    audit_trail.append(log_audit_entry('start_processing', f'Start processing file {csv_path}'))

    transactions = load_transactions(csv_path)
    audit_trail.append(log_audit_entry('load_transactions', f'Loaded {len(transactions)} transactions'))

    all_validation_errors: List[ValidationError] = []
    processed_transactions: List[TransactionRecord] = []

    for tr in transactions:
        errors = validate_transaction(tr)
        all_validation_errors.extend(errors)
        processed_transactions.append(tr)

    audit_trail.append(log_audit_entry('validation_complete', f'Validation completed with {len(all_validation_errors)} errors'))

    # Add processing timestamps (for demonstration, we just note the timestamp separately)
    # Since TransactionRecord is frozen and no processing_timestamp field, we skip mutation
    # but we log the timestamp for each transaction
    for tr in processed_transactions:
        _, timestamp = add_processing_timestamp(tr)
        audit_trail.append(log_audit_entry('processing_timestamp_added', f'Transaction {tr.transaction_id} processed at {timestamp}'))

    report = generate_compliance_report(
        total_transactions=len(transactions),
        validation_errors=all_validation_errors,
        audit_trail=audit_trail
    )

    # Output report summary
    print(f"Compliance Report Summary:")
    print(f"  Total transactions: {report.total_transactions}")
    print(f"  Valid transactions: {report.total_valid}")
    print(f"  Invalid transactions: {report.total_invalid}")

    if report.validation_errors:
        print(f"\nValidation Errors:")
        for err in report.validation_errors:
            print(f"  Transaction ID: {err.transaction_id}, Field: {err.field}, Message: {err.message}")

    print(f"\nAudit Trail:")
    for entry in report.audit_trail:
        print(f"  [{entry.timestamp}] {entry.action}: {entry.details}")

    audit_trail.append(log_audit_entry('end_processing', f'Processing completed for file {csv_path}'))


if __name__ == '__main__':
    main()
