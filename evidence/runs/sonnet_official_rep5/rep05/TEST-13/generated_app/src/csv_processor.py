import csv
from typing import Tuple
from src.models import Transaction, ValidationError
from src.validator import validate_transaction
from src.database import Database, store_transaction, store_validation_error, store_audit_entry
from src.models import AuditEntry
from src.utils import get_iso_timestamp


def process_csv_file(csv_path: str, db: Database) -> Tuple[int, int]:
    valid_count = 0
    invalid_count = 0

    try:
        with open(csv_path, 'r', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            
            for row_number, row in enumerate(reader, start=2):  # Start at 2 (header is row 1)
                try:
                    # Parse transaction from CSV row
                    transaction = Transaction(
                        transaction_id=row.get('transaction_id', '').strip(),
                        timestamp=row.get('timestamp', '').strip(),
                        amount=float(row.get('amount', 0)),
                        currency=row.get('currency', '').strip(),
                        sender=row.get('sender', '').strip(),
                        receiver=row.get('receiver', '').strip(),
                        transaction_type=row.get('transaction_type', '').strip(),
                        status=row.get('status', '').strip(),
                        row_number=row_number
                    )

                    # Validate transaction
                    validation_result = validate_transaction(transaction, row_number)

                    if validation_result.is_valid:
                        store_transaction(db, transaction)
                        valid_count += 1
                    else:
                        invalid_count += 1
                        # Store each validation error
                        for field_name, error_message in validation_result.errors:
                            error = ValidationError(
                                transaction_id=transaction.transaction_id or f'row_{row_number}',
                                row_number=row_number,
                                field_name=field_name,
                                error_message=error_message,
                                timestamp=get_iso_timestamp()
                            )
                            store_validation_error(db, error)

                except (ValueError, KeyError) as e:
                    invalid_count += 1
                    error = ValidationError(
                        transaction_id=f'row_{row_number}',
                        row_number=row_number,
                        field_name='general',
                        error_message=f'Failed to parse row: {str(e)}',
                        timestamp=get_iso_timestamp()
                    )
                    store_validation_error(db, error)

        # Store audit entry for processing
        audit_entry = AuditEntry(
            timestamp=get_iso_timestamp(),
            action='process_csv',
            details=f'Processed {csv_path}',
            record_count=valid_count + invalid_count
        )
        store_audit_entry(db, audit_entry)

    except FileNotFoundError:
        raise FileNotFoundError(f'CSV file not found: {csv_path}')
    except Exception as e:
        raise Exception(f'Error processing CSV file: {str(e)}')

    return valid_count, invalid_count
