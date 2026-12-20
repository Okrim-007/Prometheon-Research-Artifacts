from typing import List, Tuple
from datetime import datetime
from src.csv_loader import load_transactions_from_csv
from src.validator import validate_transaction
from src.audit import AuditTrailManager
from src.report import generate_compliance_report
from src.entities import TransactionRecord, ComplianceReport


def process_transactions(
    csv_file_path: str,
    audit_db_path: str | None = None
) -> ComplianceReport:
    audit_manager = AuditTrailManager(db_path=audit_db_path)

    transactions: List[TransactionRecord] = load_transactions_from_csv(csv_file_path)
    processed_count = len(transactions)
    valid_count = 0
    invalid_count = 0
    validation_errors: List[str] = []

    for tr in transactions:
        # Add audit entry for load
        audit_manager.add_entry(
            transaction_id=tr.transaction_id,
            event_type='LOAD',
            event_timestamp=datetime.utcnow().isoformat() + 'Z',
            details=None
        )

        is_valid, errors = validate_transaction(tr)
        if is_valid:
            valid_count += 1
            audit_manager.add_entry(
                transaction_id=tr.transaction_id,
                event_type='VALIDATION_PASS',
                event_timestamp=datetime.utcnow().isoformat() + 'Z',
                details=None
            )
        else:
            invalid_count += 1
            for err in errors:
                validation_errors.append(err)
            audit_manager.add_entry(
                transaction_id=tr.transaction_id,
                event_type='VALIDATION_FAIL',
                event_timestamp=datetime.utcnow().isoformat() + 'Z',
                details='; '.join(errors)
            )

    report = generate_compliance_report(
        processed_count=processed_count,
        valid_count=valid_count,
        invalid_count=invalid_count,
        validation_errors=validation_errors,
        audit_trail_manager=audit_manager
    )

    audit_manager.close()
    return report
