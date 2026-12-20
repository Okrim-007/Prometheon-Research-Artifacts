from dataclasses import dataclass
from typing import List
from src.audit import AuditTrailEntry
from src.validation import ValidationError

@dataclass(frozen=True)
class ComplianceReport:
    total_transactions: int
    total_valid: int
    total_invalid: int
    validation_errors: List[ValidationError]
    audit_trail: List[AuditTrailEntry]


def generate_compliance_report(
    total_transactions: int,
    validation_errors: List[ValidationError],
    audit_trail: List[AuditTrailEntry]
) -> ComplianceReport:
    total_invalid = len(validation_errors)
    total_valid = total_transactions - total_invalid
    return ComplianceReport(
        total_transactions=total_transactions,
        total_valid=total_valid,
        total_invalid=total_invalid,
        validation_errors=validation_errors,
        audit_trail=audit_trail
    )
