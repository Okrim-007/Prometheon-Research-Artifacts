import json
from datetime import datetime
from typing import List
from src.entities import ComplianceReport, AuditTrailEntry, TransactionRecord
from src.audit import AuditTrailManager

def generate_compliance_report(
    transactions: List[TransactionRecord],
    validation_results: List[tuple],
    audit_manager: AuditTrailManager
) -> ComplianceReport:
    total = len(transactions)
    valid_count = 0
    invalid_count = 0
    validation_errors = []

    for (transaction, (is_valid, errors)) in zip(transactions, validation_results):
        if is_valid:
            valid_count += 1
        else:
            invalid_count += 1
            for err in errors:
                validation_errors.append(f'Transaction {transaction.transaction_id}: {err}')

    audit_trail = audit_manager.get_all_entries()

    report = ComplianceReport(
        processed_at=datetime.utcnow(),
        total_transactions=total,
        valid_transactions=valid_count,
        invalid_transactions=invalid_count,
        validation_errors=validation_errors,
        audit_trail=audit_trail
    )
    return report

def write_report_to_file(report: ComplianceReport, output_path: str) -> None:
    def audit_entry_to_dict(entry: AuditTrailEntry):
        return {
            'timestamp': entry.timestamp.isoformat(),
            'action': entry.action,
            'details': entry.details
        }

    report_dict = {
        'processed_at': report.processed_at.isoformat(),
        'total_transactions': report.total_transactions,
        'valid_transactions': report.valid_transactions,
        'invalid_transactions': report.invalid_transactions,
        'validation_errors': report.validation_errors,
        'audit_trail': [audit_entry_to_dict(e) for e in report.audit_trail]
    }

    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(report_dict, f, indent=2)
