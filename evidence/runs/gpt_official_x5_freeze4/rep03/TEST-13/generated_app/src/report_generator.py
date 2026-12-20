from datetime import datetime
from typing import List
from src.entities import TransactionRecord, ComplianceReport, AuditTrailEntry
from src.audit_trail import AuditTrailManager
import json
import os

def generate_compliance_report(
    report_id: str,
    transactions: List[TransactionRecord],
    validation_results: List[tuple[bool, List[str]]],
    audit_trail_manager: AuditTrailManager,
    output_dir: str
) -> ComplianceReport:
    total = len(transactions)
    valid = sum(1 for valid, _ in validation_results if valid)
    invalid = total - valid
    validation_errors = []
    for (valid, errors), transaction in zip(validation_results, transactions):
        if not valid:
            for err in errors:
                validation_errors.append(f"Transaction {transaction.transaction_id}: {err}")

    audit_entries = audit_trail_manager.get_all_entries()

    report = ComplianceReport(
        report_id=report_id,
        generated_at=datetime.utcnow(),
        total_transactions=total,
        valid_transactions=valid,
        invalid_transactions=invalid,
        validation_errors=validation_errors,
        audit_trail_entries=audit_entries
    )

    # Serialize report to JSON file
    os.makedirs(output_dir, exist_ok=True)
    report_path = os.path.join(output_dir, f"compliance_report_{report_id}.json")

    def serialize(obj):
        if isinstance(obj, datetime):
            return obj.isoformat()
        if hasattr(obj, '__dict__'):
            return obj.__dict__
        if isinstance(obj, list):
            return [serialize(i) for i in obj]
        return str(obj)

    with open(report_path, 'w', encoding='utf-8') as f:
        json.dump(report, f, default=serialize, indent=2)

    return report
