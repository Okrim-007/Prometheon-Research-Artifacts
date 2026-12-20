from dataclasses import dataclass
from typing import Optional
from src.csv_loader import TransactionRecord

@dataclass(frozen=True)
class ValidationError:
    transaction_id: str
    field: str
    message: str


def validate_transaction(transaction: TransactionRecord) -> list[ValidationError]:
    errors = []
    if not transaction.transaction_id:
        errors.append(ValidationError(transaction.transaction_id, 'transaction_id', 'Missing transaction ID'))
    if not transaction.date:
        errors.append(ValidationError(transaction.transaction_id, 'date', 'Missing date'))
    else:
        # Basic date format check YYYY-MM-DD
        parts = transaction.date.split('-')
        if len(parts) != 3 or not all(p.isdigit() for p in parts):
            errors.append(ValidationError(transaction.transaction_id, 'date', 'Invalid date format'))
    if transaction.amount == 0.0:
        errors.append(ValidationError(transaction.transaction_id, 'amount', 'Amount is zero or invalid'))
    if not transaction.currency:
        errors.append(ValidationError(transaction.transaction_id, 'currency', 'Missing currency'))
    return errors
