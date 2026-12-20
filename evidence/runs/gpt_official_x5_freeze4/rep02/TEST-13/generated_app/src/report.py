import json
from datetime import datetime
from typing import List
from src.entities import TransactionRecord, AuditTrailEntry, ComplianceReport
from src.audit import log_audit_entry

def generate_compliance_report(
    transactions: List[TransactionRecord],
    validation_errors: List[str],
    audit_trail: List[AuditTrailEntry]
) -> ComplianceReport:
    total_amount = 0.0
    currency = None
    for t in transactions:
        total_amount += t.amount
        if currency is None:
            currency = t.currency
    report = ComplianceReport(
        generated_at=datetime.utcnow(),
        total_transactions=len(transactions),
        total_amount=total_amount,
        currency=currency if currency else '',
        validation_errors=validation_errors,
        audit_trail=audit_trail
    )
    return report

def save_report(report: ComplianceReport, output_path: str) -> None:
    def audit_entry_to_dict(entry: AuditTrailEntry) -> dict:
        return {
            'timestamp': entry.timestamp.isoformat(),
            'action': entry.action,
            'details': entry.details
        }

    report_dict = {
        'generated_at': report.generated_at.isoformat(),
        'total_transactions': report.total_transactions,
        'total_amount': report.total_amount,
        'currency': report.currency,
        'validation_errors': report.validation_errors,
        'audit_trail': [audit_entry_to_dict(e) for e in report.audit_trail]
    }

    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(report_dict, f, indent=2)
