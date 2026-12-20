from collections import Counter
from typing import List
from src.entities import TransactionRecord, ComplianceReport, AuditTrailEntry
from src.audit import AuditTrailManager


def generate_compliance_report(
    transactions: List[TransactionRecord],
    audit_entries: List[AuditTrailEntry]
) -> ComplianceReport:
    total = len(transactions)
    invalid = sum(1 for t in transactions if t.validation_errors)
    valid = total - invalid

    error_counter = Counter()
    for t in transactions:
        for err in t.validation_errors:
            error_counter[err] += 1

    return ComplianceReport(
        total_transactions=total,
        valid_transactions=valid,
        invalid_transactions=invalid,
        validation_error_summary=dict(error_counter),
        audit_entries=audit_entries
    )


def write_report_to_file(report: ComplianceReport, file_path: str) -> None:
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(f'Total Transactions: {report.total_transactions}\n')
        f.write(f'Valid Transactions: {report.valid_transactions}\n')
        f.write(f'Invalid Transactions: {report.invalid_transactions}\n')
        f.write('Validation Errors Summary:\n')
        for error, count in sorted(report.validation_error_summary.items()):
            f.write(f'  {error}: {count}\n')
        f.write('\nAudit Trail Entries:\n')
        for entry in report.audit_entries:
            f.write(f'  [{entry.timestamp.isoformat()}] Action: {entry.action}, Transaction ID: {entry.transaction_id}, Details: {entry.details}\n')
