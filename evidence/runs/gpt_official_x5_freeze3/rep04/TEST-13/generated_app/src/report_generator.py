from typing import List
from src.entities import TransactionRecord, AuditTrailEntry, ComplianceReport
from src.audit import log_audit_entry


def generate_compliance_report(transactions: List[TransactionRecord], audit_entries: List[AuditTrailEntry]) -> ComplianceReport:
    total = len(transactions)
    valid = sum(1 for t in transactions if not t.validation_errors)
    invalid = total - valid
    report = ComplianceReport(
        total_transactions=total,
        valid_transactions=valid,
        invalid_transactions=invalid,
        audit_entries=audit_entries
    )
    return report


def write_report_to_file(report: ComplianceReport, file_path: str) -> None:
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(f'Total Transactions: {report.total_transactions}\n')
        f.write(f'Valid Transactions: {report.valid_transactions}\n')
        f.write(f'Invalid Transactions: {report.invalid_transactions}\n')
        f.write('\nAudit Trail Entries:\n')
        for entry in report.audit_entries:
            line = f'{entry.timestamp.isoformat()} - Transaction {entry.transaction_id} - {entry.event}'
            if entry.details:
                line += f' - Details: {entry.details}'
            f.write(line + '\n')
