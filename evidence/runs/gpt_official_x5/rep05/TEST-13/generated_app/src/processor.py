from datetime import datetime, timezone
from typing import Tuple
from src.csv_loader import load_transactions_from_csv
from src.validator import validate_transaction
from src.audit import AuditTrailManager
from src.report import generate_compliance_report, write_report_to_file
from src.entities import TransactionRecord


def process_csv_file(csv_file_path: str, report_file_path: str, audit_db_path: str | None = None) -> None:
    audit_manager = AuditTrailManager(db_path=audit_db_path)
    audit_manager.add_entry("PROCESS_START", f"Started processing CSV file: {csv_file_path}")

    transactions = load_transactions_from_csv(csv_file_path)
    audit_manager.add_entry("LOAD_COMPLETE", f"Loaded {len(transactions)} transactions")

    valid_count = 0
    invalid_count = 0
    validation_errors = []

    for tr in transactions:
        is_valid, errors = validate_transaction(tr)
        if is_valid:
            valid_count += 1
            audit_manager.add_entry("VALIDATION_PASS", f"Transaction {tr.transaction_id} passed validation", tr.transaction_id)
        else:
            invalid_count += 1
            for err in errors:
                validation_errors.append(f"Transaction {tr.transaction_id}: {err}")
            audit_manager.add_entry("VALIDATION_FAIL", f"Transaction {tr.transaction_id} failed validation: {errors}", tr.transaction_id)

    report = generate_compliance_report(len(transactions), valid_count, invalid_count, validation_errors)
    write_report_to_file(report, report_file_path)
    audit_manager.add_entry("REPORT_GENERATED", f"Compliance report written to {report_file_path}")

    audit_manager.add_entry("PROCESS_END", f"Finished processing CSV file: {csv_file_path}")
    audit_manager.close()
