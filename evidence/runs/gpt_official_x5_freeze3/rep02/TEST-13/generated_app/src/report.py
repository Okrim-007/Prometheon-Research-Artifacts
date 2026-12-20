import datetime
import json
from src.entities import ComplianceReport, AuditTrailEntry

def generate_compliance_report(validation_errors: list[str], audit_entries: list[AuditTrailEntry]) -> ComplianceReport:
    return ComplianceReport(
        generated_at=datetime.datetime.utcnow(),
        validation_errors=validation_errors,
        audit_entries=audit_entries
    )

def write_report_to_file(report: ComplianceReport, file_path: str) -> None:
    def audit_entry_to_dict(entry: AuditTrailEntry) -> dict:
        return {
            'timestamp': entry.timestamp.isoformat(),
            'action': entry.action,
            'details': entry.details
        }

    report_dict = {
        'generated_at': report.generated_at.isoformat(),
        'validation_errors': report.validation_errors,
        'audit_entries': [audit_entry_to_dict(e) for e in report.audit_entries]
    }

    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(report_dict, f, indent=2)
