from datetime import datetime
from typing import List
from src.csv_loader import load_transactions_from_csv
from src.validator import validate_transaction
from src.audit import log_audit_entry
from src.report_generator import generate_compliance_report, write_report_to_file
from src.entities import TransactionRecord, AuditTrailEntry


def process_csv_file(input_csv_path: str, output_report_path: str) -> None:
    processing_start = datetime.utcnow()
    transactions: List[TransactionRecord] = load_transactions_from_csv(input_csv_path)

    audit_trail: List[AuditTrailEntry] = []

    for transaction in transactions:
        validate_transaction(transaction)
        if transaction.validation_errors:
            audit_entry = log_audit_entry(transaction, status='FAILED', message='; '.join(transaction.validation_errors))
        else:
            audit_entry = log_audit_entry(transaction, status='SUCCESS')
        audit_trail.append(audit_entry)

    processing_end = datetime.utcnow()

    report = generate_compliance_report(
        transactions=transactions,
        audit_trail=audit_trail,
        processing_start=processing_start,
        processing_end=processing_end
    )

    write_report_to_file(report, output_report_path)
