from typing import List
from datetime import datetime
from src.entities import TransactionRecord, ComplianceReport, AuditTrailEntry
from src.audit import log_audit_entry


def generate_compliance_report(
    transactions: List[TransactionRecord],
    audit_trail: List[AuditTrailEntry],
    processing_start: datetime,
    processing_end: datetime
) -> ComplianceReport:
    failed_count = sum(1 for t in transactions if t.validation_errors)
    validation_errors = []
    for t in transactions:
        for err in t.validation_errors:
            validation_errors.append(f'Transaction {t.transaction_id}: {err}')
    return ComplianceReport(
        processed_count=len(transactions),
        failed_count=failed_count,
        audit_trail=audit_trail,
        validation_errors=validation_errors,
        processing_start=processing_start,
        processing_end=processing_end
    )


def write_report_to_file(report: ComplianceReport, file_path: str) -> None:
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(f'Compliance Report\n')
        f.write(f'Processed Transactions: {report.processed_count}\n')
        f.write(f'Failed Transactions: {report.failed_count}\n')
        f.write(f'Processing Start: {report.processing_start.isoformat()}\n')
        f.write(f'Processing End: {report.processing_end.isoformat()}\n')
        f.write('\nValidation Errors:\n')
        if report.validation_errors:
            for err in report.validation_errors:
                f.write(f'- {err}\n')
        else:
            f.write('None\n')
        f.write('\nAudit Trail:\n')
        for entry in report.audit_trail:
            f.write(f'- Transaction ID: {entry.transaction_id}, Status: {entry.status}, Processed: {entry.processed_timestamp.isoformat()}')
            if entry.message:
                f.write(f', Message: {entry.message}')
            f.write('\n')
