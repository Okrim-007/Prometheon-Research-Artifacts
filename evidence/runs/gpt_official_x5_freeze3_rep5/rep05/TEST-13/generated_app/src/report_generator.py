from collections import Counter
from typing import List
from src.entities import TransactionRecord, ComplianceReport, AuditTrailEntry

def generate_compliance_report(
    transactions: List[TransactionRecord],
    audit_trail: List[AuditTrailEntry]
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
        validation_errors_summary=dict(error_counter),
        audit_trail=audit_trail
    )