from typing import List
from src.entities import ComplianceReport, AuditTrailEntry
from src.audit import AuditTrailManager

def generate_compliance_report(
    processed_count: int,
    valid_count: int,
    invalid_count: int,
    validation_errors: List[str],
    audit_trail_manager: AuditTrailManager
) -> ComplianceReport:
    audit_entries: List[AuditTrailEntry] = audit_trail_manager.get_all_entries()
    report = ComplianceReport(
        processed_count=processed_count,
        valid_count=valid_count,
        invalid_count=invalid_count,
        validation_errors=validation_errors,
        audit_trail=audit_entries
    )
    return report
