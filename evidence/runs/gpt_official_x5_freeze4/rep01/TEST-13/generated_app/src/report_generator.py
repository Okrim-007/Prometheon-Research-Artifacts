import json
from datetime import datetime
from typing import List
from src.entities import TransactionRecord, AuditTrailEntry, ComplianceReport

def generate_compliance_report(
    transactions: List[TransactionRecord],
    audit_trail: List[AuditTrailEntry]
) -> ComplianceReport:
    return ComplianceReport(
        transactions=transactions,
        audit_trail=audit_trail,
        generated_at=datetime.utcnow()
    )

def write_report_to_file(report: ComplianceReport, file_path: str) -> None:
    def serialize(obj):
        if isinstance(obj, datetime):
            return obj.isoformat()
        if hasattr(obj, '__dict__'):
            return obj.__dict__
        return str(obj)

    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(report, f, default=serialize, indent=2)