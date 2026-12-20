import json
from datetime import datetime
from typing import List
from src.entities import TransactionRecord, ComplianceReport, AuditTrailEntry

def generate_compliance_report(
    transactions: List[TransactionRecord],
    audit_trail: List[AuditTrailEntry]
) -> ComplianceReport:
    total_amount = 0.0
    currency = None
    invalid_count = 0
    for tr in transactions:
        if tr.validation_errors:
            invalid_count += 1
        else:
            total_amount += tr.amount
            if currency is None:
                currency = tr.currency
            elif currency != tr.currency:
                # If multiple currencies, we could handle differently, but here just keep first
                pass
    report = ComplianceReport(
        total_transactions=len(transactions),
        total_amount=total_amount,
        currency=currency if currency else '',
        invalid_transactions=invalid_count,
        generated_at=datetime.utcnow()
    )
    return report


def write_report_to_file(report: ComplianceReport, audit_trail: List[AuditTrailEntry], file_path: str) -> None:
    output = {
        'total_transactions': report.total_transactions,
        'total_amount': report.total_amount,
        'currency': report.currency,
        'invalid_transactions': report.invalid_transactions,
        'generated_at': report.generated_at.isoformat(),
        'audit_trail': [
            {
                'action': entry.action,
                'timestamp': entry.timestamp.isoformat(),
                'details': entry.details
            } for entry in audit_trail
        ]
    }
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(output, f, indent=2)
