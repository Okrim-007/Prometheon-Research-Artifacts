import json
from datetime import datetime
from typing import List
from src.entities import ComplianceReport, TransactionRecord
from src.audit import AuditTrailLogger

def generate_compliance_report(
    transactions: List[TransactionRecord],
    audit_logger: AuditTrailLogger
) -> ComplianceReport:
    total = len(transactions)
    valid = 0
    invalid = 0
    errors = []

    from src.validation import validate_transaction

    for tx in transactions:
        is_valid, error = validate_transaction(tx)
        if is_valid:
            valid += 1
        else:
            invalid += 1
            errors.append(f'Transaction {tx.transaction_id}: {error}')

    audit_logger.log('generate_compliance_report', f'Total: {total}, Valid: {valid}, Invalid: {invalid}')

    report = ComplianceReport(
        total_transactions=total,
        valid_transactions=valid,
        invalid_transactions=invalid,
        validation_errors=errors,
        generated_at=datetime.utcnow()
    )
    return report

def save_report(report: ComplianceReport, output_path: str) -> None:
    data = {
        'total_transactions': report.total_transactions,
        'valid_transactions': report.valid_transactions,
        'invalid_transactions': report.invalid_transactions,
        'validation_errors': report.validation_errors,
        'generated_at': report.generated_at.isoformat() + 'Z'
    }
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)
