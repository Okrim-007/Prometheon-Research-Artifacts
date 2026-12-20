from datetime import datetime
from typing import List
from src.entities import TransactionRecord

VALID_CURRENCIES = {'USD', 'EUR', 'GBP', 'JPY', 'CHF'}


def validate_transaction(tr: TransactionRecord) -> TransactionRecord:
    errors: List[str] = []
    if not tr.transaction_id:
        errors.append('Missing transaction_id')
    if not tr.account_id:
        errors.append('Missing account_id')
    if tr.amount == 0:
        errors.append('Amount cannot be zero')
    if tr.currency not in VALID_CURRENCIES:
        errors.append(f'Unsupported currency: {tr.currency}')
    if tr.timestamp > datetime.utcnow():
        errors.append('Timestamp is in the future')

    return TransactionRecord(
        transaction_id=tr.transaction_id,
        account_id=tr.account_id,
        amount=tr.amount,
        currency=tr.currency,
        timestamp=tr.timestamp,
        description=tr.description,
        validation_errors=errors,
        processed_timestamp=datetime.utcnow()
    )
