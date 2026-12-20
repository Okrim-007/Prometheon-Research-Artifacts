from datetime import datetime
from typing import List
from src.entities import TransactionRecord, AuditTrailEntry, ComplianceReport

def generate_compliance_report(
    transactions: List[TransactionRecord],
    audit_entries: List[AuditTrailEntry],
    report_id: str
) -> ComplianceReport:
    total = len(transactions)
    invalid = sum(1 for t in transactions if t.validation_errors)
    valid = total - invalid
    summary = (
        f'Total transactions: {total}, Valid: {valid}, Invalid: {invalid}'
    )
    return ComplianceReport(
        report_id=report_id,
        generated_timestamp=datetime.utcnow(),
        total_transactions=total,
        valid_transactions=valid,
        invalid_transactions=invalid,
        audit_entries=audit_entries,
        summary=summary
    )
